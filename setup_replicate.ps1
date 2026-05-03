param(
    [switch]$CompileLatex
)

$ErrorActionPreference = "Stop"

Write-Host "Création de l'environnement virtuel..." -ForegroundColor Cyan
python -m venv .venv

Write-Host "Activation de l'environnement virtuel..." -ForegroundColor Cyan
. .\.venv\Scripts\Activate.ps1

Write-Host "Mise à jour de pip..." -ForegroundColor Cyan
python -m pip install --upgrade pip

Write-Host "Installation des dépendances..." -ForegroundColor Cyan
pip install -r requirements.txt

Write-Host "Lancement du script de réplication..." -ForegroundColor Cyan
python .\src\replicate_merhy5.py

if ($CompileLatex) {
    if (Get-Command pdflatex -ErrorAction SilentlyContinue) {
        Write-Host "Compilation du mémoire LaTeX..." -ForegroundColor Cyan
        Push-Location .\reports
        pdflatex -interaction=nonstopmode -halt-on-error memoire_merhy5_final.tex
        pdflatex -interaction=nonstopmode -halt-on-error memoire_merhy5_final.tex
        Pop-Location
    } else {
        Write-Warning "pdflatex est introuvable. La réplication a bien tourné, mais le PDF du mémoire n'a pas été compilé."
    }
}

Write-Host "Réplication terminée." -ForegroundColor Green
