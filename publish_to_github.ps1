param(
    [Parameter(Mandatory = $true)]
    [string]$RepositoryUrl
)

$ErrorActionPreference = "Stop"

Write-Host "Configuring Git remote..." -ForegroundColor Cyan

$originExists = git remote | Select-String -Pattern "^origin$" -Quiet
if ($originExists) {
    git remote set-url origin $RepositoryUrl
} else {
    git remote add origin $RepositoryUrl
}

Write-Host "Pushing branch main to origin..." -ForegroundColor Cyan
git push -u origin main

Write-Host "Push completed." -ForegroundColor Green
