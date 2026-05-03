param(
    [switch]$CompileLatex
)

$ErrorActionPreference = "Stop"

Write-Host "Creating virtual environment..." -ForegroundColor Cyan
python -m venv .venv

Write-Host "Activating virtual environment..." -ForegroundColor Cyan
. .\.venv\Scripts\Activate.ps1

Write-Host "Upgrading pip..." -ForegroundColor Cyan
python -m pip install --upgrade pip

Write-Host "Installing requirements..." -ForegroundColor Cyan
pip install -r requirements.txt

Write-Host "Running replication script..." -ForegroundColor Cyan
python .\src\replicate_merhy5.py

if ($CompileLatex) {
    if (Get-Command pdflatex -ErrorAction SilentlyContinue) {
        Write-Host "Compiling LaTeX report..." -ForegroundColor Cyan
        Push-Location .\reports
        pdflatex -interaction=nonstopmode -halt-on-error memoire_merhy5_final.tex
        pdflatex -interaction=nonstopmode -halt-on-error memoire_merhy5_final.tex
        Pop-Location
    } else {
        Write-Warning "pdflatex was not found. The replication ran, but the PDF report was not compiled."
    }
}

Write-Host "Replication completed." -ForegroundColor Green
