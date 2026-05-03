from __future__ import annotations

import io
import json
import re
import sys
import warnings
import zipfile
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / ".vendor"
if VENDOR.exists():
    sys.path.insert(0, str(VENDOR))

import numpy as np
import pandas as pd
import requests
from matplotlib import pyplot as plt
from scipy.signal import find_peaks, welch
from statsmodels.tsa.filters.hp_filter import hpfilter
from statsmodels.tsa.regime_switching.markov_regression import MarkovRegression


warnings.filterwarnings("ignore")

BASE_URL = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/"
DATASETS = {
    "ff3": "ftp/F-F_Research_Data_Factors_CSV.zip",
    "size": "ftp/Portfolios_Formed_on_ME_CSV.zip",
    "value": "ftp/Portfolios_Formed_on_BE-ME_CSV.zip",
    "quality": "ftp/Portfolios_Formed_on_OP_CSV.zip",
    "momentum": "ftp/10_Portfolios_Prior_12_2_CSV.zip",
    "resvar": "ftp/Portfolios_Formed_on_RESVAR_CSV.zip",
}


@dataclass(frozen=True)
class FactorSpec:
    name: str
    low_cols: tuple[str, ...]
    high_cols: tuple[str, ...]
    sign: int


FACTOR_SPECS = (
    FactorSpec("size", ("Lo 10", "2-Dec"), ("9-Dec", "Hi 10"), +1),
    FactorSpec("value", ("Lo 10", "2-Dec"), ("9-Dec", "Hi 10"), -1),
    FactorSpec("quality", ("Lo 10", "2-Dec"), ("9-Dec", "Hi 10"), -1),
    FactorSpec("momentum", ("Lo PRIOR", "PRIOR 2"), ("PRIOR 9", "Hi PRIOR"), -1),
    FactorSpec("low_volatility", ("Lo 10", "Dec 2"), ("Dec 9", "Hi 10"), +1),
)


def ensure_dirs() -> dict[str, Path]:
    paths = {
        "raw": ROOT / "data" / "raw",
        "processed": ROOT / "data" / "processed",
        "figures": ROOT / "figures",
        "tables": ROOT / "tables",
        "reports": ROOT / "reports",
    }
    for path in paths.values():
        path.mkdir(parents=True, exist_ok=True)
    return paths


def download_zip(rel_path: str, target: Path) -> None:
    if target.exists():
        return
    response = requests.get(BASE_URL + rel_path, timeout=120)
    response.raise_for_status()
    target.write_bytes(response.content)


def read_zip_text(path: Path) -> str:
    with zipfile.ZipFile(path) as zf:
        name = zf.namelist()[0]
        return zf.read(name).decode("latin1")


def parse_monthly_table(text: str) -> pd.DataFrame:
    lines = text.splitlines()
    start_idx = None
    for i, line in enumerate(lines):
        if re.match(r"^\s*\d{6},", line):
            start_idx = i
            break
    if start_idx is None:
        raise ValueError("Could not find monthly data section.")

    header = lines[start_idx - 1]
    rows = [header]
    for line in lines[start_idx:]:
        if re.match(r"^\s*\d{6},", line):
            rows.append(line)
        else:
            break

    df = pd.read_csv(io.StringIO("\n".join(rows)))
    first_col = df.columns[0]
    df = df.rename(columns={first_col: "date"})
    df["date"] = pd.PeriodIndex(df["date"].astype(str), freq="M").to_timestamp("M")
    for col in df.columns[1:]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def clean_column_name(name: str) -> str:
    return re.sub(r"\s+", " ", str(name)).strip()


def normalized_df(df: pd.DataFrame) -> pd.DataFrame:
    renamed = {col: clean_column_name(col) for col in df.columns}
    return df.rename(columns=renamed)


def build_factor_series(dataset_frames: dict[str, pd.DataFrame]) -> pd.DataFrame:
    out = None

    for spec in FACTOR_SPECS:
        frame_key = spec.name if spec.name != "low_volatility" else "resvar"
        df = dataset_frames[frame_key].copy()
        low = df.loc[:, list(spec.low_cols)].mean(axis=1)
        high = df.loc[:, list(spec.high_cols)].mean(axis=1)
        factor_pct = spec.sign * (low - high)
        factor_df = pd.DataFrame({"date": df["date"], spec.name: factor_pct / 100.0})
        if out is None:
            out = factor_df
        else:
            out = out.merge(factor_df, on="date", how="outer")

    ff3 = dataset_frames["ff3"][["date", "Mkt-RF", "RF"]].copy()
    ff3["market_excess"] = ff3["Mkt-RF"] / 100.0
    ff3["rf"] = ff3["RF"] / 100.0
    ff3 = ff3[["date", "market_excess", "rf"]]

    merged = out.merge(ff3, on="date", how="left")
    merged = merged.sort_values("date").reset_index(drop=True)
    return merged[merged["date"] >= pd.Timestamp("1963-07-31")].reset_index(drop=True)


def cumulative_wealth(series: pd.Series) -> pd.Series:
    return (1.0 + series.fillna(0.0)).cumprod()


def cumulative_log_return(series: pd.Series) -> pd.Series:
    return np.log1p(series.fillna(0.0)).cumsum()


def period_mask(df: pd.DataFrame, start: str | None = None, end: str | None = None) -> pd.Series:
    mask = pd.Series(True, index=df.index)
    if start is not None:
        mask &= df["date"] >= pd.Timestamp(start)
    if end is not None:
        mask &= df["date"] <= pd.Timestamp(end)
    return mask


def annualized_stats(series: pd.Series) -> dict[str, float]:
    s = series.dropna()
    if s.empty:
        return {k: np.nan for k in ["mean_ann", "vol_ann", "sharpe", "skew", "kurtosis"]}
    mean_ann = s.mean() * 12.0
    vol_ann = s.std(ddof=1) * np.sqrt(12.0)
    sharpe = mean_ann / vol_ann if vol_ann else np.nan
    return {
        "mean_ann": mean_ann,
        "vol_ann": vol_ann,
        "sharpe": sharpe,
        "skew": s.skew(),
        "kurtosis": s.kurt(),
    }


def build_stats_tables(factors: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    factor_cols = ["size", "value", "quality", "momentum", "low_volatility"]
    periods = {
        "full_sample": (None, None),
        "pre_2001": ("1963-07-31", "2000-12-31"),
        "post_2001": ("2001-01-31", None),
        "paper_sample": ("1963-07-31", "2022-08-31"),
        "extension_2022_09_to_2026_02": ("2022-09-30", None),
    }

    rows = []
    for period_name, (start, end) in periods.items():
        mask = period_mask(factors, start, end)
        for factor in factor_cols:
            stats = annualized_stats(factors.loc[mask, factor])
            stats.update({"period": period_name, "factor": factor})
            rows.append(stats)
    period_stats = pd.DataFrame(rows)

    summary_rows = []
    for factor in factor_cols:
        full = factors[factor].dropna()
        summary_rows.append(
            {
                "factor": factor,
                "start": factors.loc[full.index.min(), "date"].date().isoformat(),
                "end": factors.loc[full.index.max(), "date"].date().isoformat(),
                "n_obs": int(full.shape[0]),
                "paper_mean_post2001": period_stats.query("factor == @factor and period == 'post_2001'")["mean_ann"].iloc[0],
                "extension_mean_2022_09_2026_02": period_stats.query(
                    "factor == @factor and period == 'extension_2022_09_to_2026_02'"
                )["mean_ann"].iloc[0],
            }
        )
    sample_summary = pd.DataFrame(summary_rows)
    return period_stats, sample_summary


def hp_decompose(series: pd.Series, lamb: float = 129600.0) -> pd.DataFrame:
    cycle, trend = hpfilter(series.dropna(), lamb=lamb)
    return pd.DataFrame({"trend": trend, "cycle": cycle}, index=series.dropna().index)


def spectral_peaks(series: pd.Series, sample_label: str, factor_name: str, top_n: int = 4) -> list[dict[str, float | str]]:
    s = series.dropna().to_numpy()
    if s.size < 60:
        return []
    freqs, power = welch(s, fs=12.0, window="hann", nperseg=min(120, len(s)), noverlap=None, detrend="constant")
    valid = freqs > 0
    freqs = freqs[valid]
    power = power[valid]
    peak_idx, _ = find_peaks(power)
    if peak_idx.size == 0:
        return []
    ranked = peak_idx[np.argsort(power[peak_idx])[::-1][:top_n]]
    rows = []
    for idx in ranked:
        rows.append(
            {
                "factor": factor_name,
                "sample": sample_label,
                "frequency_per_year": float(freqs[idx]),
                "period_years": float(1.0 / freqs[idx]),
                "spectral_power": float(power[idx]),
            }
        )
    return rows


def compute_spectral_table(factors: pd.DataFrame) -> pd.DataFrame:
    factor_cols = ["size", "value", "quality", "momentum", "low_volatility"]
    samples = {
        "full_sample": (None, None),
        "pre_2001": ("1963-07-31", "2000-12-31"),
        "post_2001": ("2001-01-31", None),
    }
    rows: list[dict[str, float | str]] = []
    for factor in factor_cols:
        series = factors[factor]
        for sample_name, (start, end) in samples.items():
            mask = period_mask(factors, start, end)
            rows.extend(spectral_peaks(series.loc[mask], sample_name, factor))
    return pd.DataFrame(rows)


def fit_markov_models(factors: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    factor_cols = ["size", "value", "quality", "momentum", "low_volatility"]
    summary_rows = []
    probs_rows = []
    for factor in factor_cols:
        s = factors[["date", factor]].dropna()
        model = MarkovRegression(s[factor], k_regimes=2, trend="c", switching_variance=True)
        result = model.fit(search_reps=20, em_iter=10, disp=False)
        consts = result.params[[idx for idx in result.params.index if "const" in idx]]
        variances = result.params[[idx for idx in result.params.index if "sigma2" in idx]]
        means = consts.to_numpy()
        low_state = int(np.argmin(means))
        high_state = int(np.argmax(means))
        summary_rows.append(
            {
                "factor": factor,
                "state_low_mean": float(means[low_state]),
                "state_high_mean": float(means[high_state]),
                "state_low_sigma2": float(variances.iloc[low_state]),
                "state_high_sigma2": float(variances.iloc[high_state]),
                "aic": float(result.aic),
                "bic": float(result.bic),
                "p_low_to_low": float(result.regime_transition[:, :, 0][low_state, low_state]),
                "p_high_to_high": float(result.regime_transition[:, :, 0][high_state, high_state]),
            }
        )

        probs = result.smoothed_marginal_probabilities[low_state]
        probs_rows.append(
            pd.DataFrame(
                {
                    "date": s["date"].to_numpy(),
                    "factor": factor,
                    "prob_low_regime": probs.to_numpy(),
                }
            )
        )
    return pd.DataFrame(summary_rows), pd.concat(probs_rows, ignore_index=True)


def plot_cumulative_returns(factors: pd.DataFrame, target: Path) -> None:
    factor_cols = ["size", "value", "quality", "momentum", "low_volatility"]
    labels = {
        "size": "Size",
        "value": "Value",
        "quality": "Quality",
        "momentum": "Momentum",
        "low_volatility": "Low volatility",
    }
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(11, 6))
    for factor in factor_cols:
        ax.plot(factors["date"], cumulative_wealth(factors[factor]), label=labels[factor], linewidth=2)
    ax.axvline(pd.Timestamp("2001-01-31"), color="black", linestyle="--", linewidth=1, alpha=0.7)
    ax.set_title("Cumulative wealth of style factors (monthly, official Kenneth French data)")
    ax.set_ylabel("Wealth index (start = 1)")
    ax.legend(ncol=3, fontsize=9)
    fig.tight_layout()
    fig.savefig(target, dpi=200)
    plt.close(fig)


def plot_hp_panels(factors: pd.DataFrame, target: Path) -> None:
    selected = ["value", "momentum", "quality"]
    titles = {"value": "Value", "momentum": "Momentum", "quality": "Quality"}
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, axes = plt.subplots(len(selected), 1, figsize=(11, 10), sharex=True)
    for ax, factor in zip(axes, selected):
        cum = cumulative_log_return(factors[factor])
        dec = hp_decompose(cum)
        ax.plot(factors.loc[dec.index, "date"], cum.loc[dec.index], label="Cumulative log return", color="#4c78a8")
        ax.plot(factors.loc[dec.index, "date"], dec["trend"], label="HP trend", color="#f58518", linewidth=2)
        ax.axvline(pd.Timestamp("2001-01-31"), color="black", linestyle="--", linewidth=1, alpha=0.7)
        ax.set_title(titles[factor])
        ax.legend(loc="upper left")
    fig.suptitle("Trend extraction with HP filter (lambda = 129600)")
    fig.tight_layout()
    fig.savefig(target, dpi=200)
    plt.close(fig)


def plot_spectral_grid(factors: pd.DataFrame, target: Path) -> None:
    factor_cols = ["size", "value", "quality", "momentum", "low_volatility"]
    titles = {
        "size": "Size",
        "value": "Value",
        "quality": "Quality",
        "momentum": "Momentum",
        "low_volatility": "Low volatility",
    }
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, axes = plt.subplots(3, 2, figsize=(12, 11))
    axes = axes.flatten()
    for ax, factor in zip(axes, factor_cols):
        s = factors[factor].dropna().to_numpy()
        freqs, power = welch(s, fs=12.0, window="hann", nperseg=min(120, len(s)))
        mask = freqs > 0
        ax.plot(freqs[mask], power[mask], color="#4c78a8")
        peak_idx, _ = find_peaks(power[mask])
        if peak_idx.size:
            freqs_pos = freqs[mask]
            power_pos = power[mask]
            ranked = peak_idx[np.argsort(power_pos[peak_idx])[::-1][:4]]
            ax.scatter(freqs_pos[ranked], power_pos[ranked], color="#e45756", s=25)
        ax.set_title(titles[factor])
        ax.set_xlabel("Frequency per year")
        ax.set_ylabel("Spectral power")
    axes[-1].axis("off")
    fig.suptitle("Spectral density of monthly factor returns (Welch estimator)")
    fig.tight_layout()
    fig.savefig(target, dpi=200)
    plt.close(fig)


def plot_value_regime(factors: pd.DataFrame, regime_probs: pd.DataFrame, target: Path) -> None:
    value_probs = regime_probs.query("factor == 'value'").copy()
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, axes = plt.subplots(2, 1, figsize=(11, 8), sharex=True)
    axes[0].plot(factors["date"], factors["value"], color="#4c78a8", linewidth=1.5)
    axes[0].axhline(0.0, color="black", linewidth=0.8)
    axes[0].set_title("Monthly value factor returns")
    axes[1].plot(value_probs["date"], value_probs["prob_low_regime"], color="#e45756", linewidth=1.8)
    axes[1].set_title("Smoothed probability of low-return regime (2-state Markov switching)")
    axes[1].set_ylim(-0.02, 1.02)
    axes[1].axvline(pd.Timestamp("2001-01-31"), color="black", linestyle="--", linewidth=1, alpha=0.7)
    fig.tight_layout()
    fig.savefig(target, dpi=200)
    plt.close(fig)


def plot_value_lambda_robustness(factors: pd.DataFrame, target: Path) -> None:
    value_cum = cumulative_log_return(factors["value"])
    dec_129600 = hp_decompose(value_cum, 129600.0)
    dec_14400 = hp_decompose(value_cum, 14400.0)
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(factors.loc[dec_129600.index, "date"], value_cum.loc[dec_129600.index], color="#4c78a8", label="Cumulative log return")
    ax.plot(factors.loc[dec_129600.index, "date"], dec_129600["trend"], color="#f58518", linewidth=2, label="HP trend lambda=129600")
    ax.plot(factors.loc[dec_14400.index, "date"], dec_14400["trend"], color="#54a24b", linewidth=2, label="HP trend lambda=14400")
    ax.axvline(pd.Timestamp("2001-01-31"), color="black", linestyle="--", linewidth=1, alpha=0.7)
    ax.set_title("Value factor trend robustness to HP smoothing parameter")
    ax.legend()
    fig.tight_layout()
    fig.savefig(target, dpi=200)
    plt.close(fig)


def write_summary_report(
    factors: pd.DataFrame,
    period_stats: pd.DataFrame,
    spectral_table: pd.DataFrame,
    regime_summary: pd.DataFrame,
    target: Path,
) -> None:
    def fmt_pct(x: float) -> str:
        return f"{100 * x:.2f}%"

    key_factors = ["value", "momentum", "quality", "size", "low_volatility"]
    lines = []
    lines.append("# Replication summary for Ang (2023)")
    lines.append("")
    lines.append(f"Sample used: {factors['date'].min().date().isoformat()} to {factors['date'].max().date().isoformat()}.")
    lines.append("")
    lines.append("## Mean annualized returns by period")
    lines.append("")
    for factor in key_factors:
        pre = period_stats.query("factor == @factor and period == 'pre_2001'")["mean_ann"].iloc[0]
        post = period_stats.query("factor == @factor and period == 'post_2001'")["mean_ann"].iloc[0]
        ext = period_stats.query("factor == @factor and period == 'extension_2022_09_to_2026_02'")["mean_ann"].iloc[0]
        lines.append(f"- {factor}: pre-2001 = {fmt_pct(pre)}, post-2001 = {fmt_pct(post)}, Sep 2022-Feb 2026 = {fmt_pct(ext)}.")
    lines.append("")
    lines.append("## Main spectral peaks (full sample)")
    lines.append("")
    for factor in key_factors:
        sub = spectral_table.query("factor == @factor and sample == 'full_sample'").sort_values("spectral_power", ascending=False).head(2)
        peaks = ", ".join(f"{row.period_years:.2f} years" for row in sub.itertuples())
        lines.append(f"- {factor}: {peaks}.")
    lines.append("")
    lines.append("## Regime-switching summary")
    lines.append("")
    for row in regime_summary.itertuples():
        lines.append(
            f"- {row.factor}: low-regime mean = {fmt_pct(row.state_low_mean)}, high-regime mean = {fmt_pct(row.state_high_mean)}, "
            f"p(low->low) = {row.p_low_to_low:.3f}, p(high->high) = {row.p_high_to_high:.3f}."
        )
    target.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    paths = ensure_dirs()

    for key, rel_path in DATASETS.items():
        download_zip(rel_path, paths["raw"] / Path(rel_path).name)

    dataset_frames = {}
    for key, rel_path in DATASETS.items():
        raw_path = paths["raw"] / Path(rel_path).name
        dataset_frames[key] = normalized_df(parse_monthly_table(read_zip_text(raw_path)))

    factors = build_factor_series(dataset_frames)
    factors.to_csv(paths["processed"] / "monthly_style_factor_returns.csv", index=False)

    period_stats, sample_summary = build_stats_tables(factors)
    period_stats.to_csv(paths["tables"] / "period_stats.csv", index=False)
    sample_summary.to_csv(paths["tables"] / "sample_summary.csv", index=False)

    spectral_table = compute_spectral_table(factors)
    spectral_table.to_csv(paths["tables"] / "spectral_peaks.csv", index=False)

    regime_summary, regime_probs = fit_markov_models(factors)
    regime_summary.to_csv(paths["tables"] / "regime_summary.csv", index=False)
    regime_probs.to_csv(paths["processed"] / "regime_probabilities.csv", index=False)

    plot_cumulative_returns(factors, paths["figures"] / "factor_cumulative_returns.png")
    plot_hp_panels(factors, paths["figures"] / "hp_trend_panels.png")
    plot_spectral_grid(factors, paths["figures"] / "spectral_density_grid.png")
    plot_value_regime(factors, regime_probs, paths["figures"] / "value_regime_probabilities.png")
    plot_value_lambda_robustness(factors, paths["figures"] / "value_hp_lambda_robustness.png")

    write_summary_report(
        factors,
        period_stats,
        spectral_table,
        regime_summary,
        paths["reports"] / "replication_summary.md",
    )

    meta = {
        "data_end_date": factors["date"].max().date().isoformat(),
        "n_rows": int(factors.shape[0]),
        "figures": sorted(str(p.relative_to(ROOT)) for p in paths["figures"].glob("*.png")),
        "tables": sorted(str(p.relative_to(ROOT)) for p in paths["tables"].glob("*.csv")),
    }
    (paths["reports"] / "run_metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
