param(
    [Parameter(Mandatory = $true)]
    [string]$RepositoryUrl
)

$ErrorActionPreference = "Stop"

Write-Host "Configuration du remote Git..." -ForegroundColor Cyan

$originExists = git remote | Select-String -Pattern "^origin$" -Quiet
if ($originExists) {
    git remote set-url origin $RepositoryUrl
} else {
    git remote add origin $RepositoryUrl
}

Write-Host "Envoi de la branche main vers origin..." -ForegroundColor Cyan
git push -u origin main

Write-Host "Push terminé." -ForegroundColor Green
