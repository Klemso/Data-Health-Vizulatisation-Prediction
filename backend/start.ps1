# Script PowerShell pour demarrer le backend Flask
Write-Host "Demarrage du backend Flask..." -ForegroundColor Cyan

$ErrorActionPreference = "Stop"

# Verifier si on est dans le bon dossier
if (-not (Test-Path "app.py")) {
    Write-Host "Erreur: Ce script doit etre execute depuis le dossier backend" -ForegroundColor Red
    exit 1
}

# Creer l'environnement virtuel s'il n'existe pas
if (-not (Test-Path "venv")) {
    Write-Host "Creation de l'environnement virtuel..." -ForegroundColor Yellow
    python -m venv venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Erreur lors de la creation de l'environnement virtuel" -ForegroundColor Red
        exit 1
    }
    Write-Host "Environnement virtuel cree" -ForegroundColor Green
}

# Activer l'environnement virtuel
Write-Host "Activation de l'environnement virtuel..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"

# Installer les dependances
Write-Host "Installation des dependances..." -ForegroundColor Yellow
pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "Erreur lors de l'installation des dependances" -ForegroundColor Red
    exit 1
}
Write-Host "Dependances installees" -ForegroundColor Green

# Verifier si le modele existe
if (-not (Test-Path "models\saved_models\random_forest_model.pkl")) {
    Write-Host "Entrainement du modele ML (premiere fois)..." -ForegroundColor Yellow
    Write-Host "Cela peut prendre quelques minutes..." -ForegroundColor Yellow
    python models/flu_predictor.py
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Erreur lors de l'entrainement du modele" -ForegroundColor Yellow
        Write-Host "Le serveur demarrera sans modele pre-entraine" -ForegroundColor Yellow
    } else {
        Write-Host "Modele entraine et sauvegarde" -ForegroundColor Green
    }
}

# Demarrer le serveur Flask
Write-Host ""
Write-Host "Demarrage du serveur Flask..." -ForegroundColor Cyan
Write-Host "API disponible sur http://localhost:5000" -ForegroundColor Green
Write-Host ""
Write-Host "Appuyez sur Ctrl+C pour arreter le serveur" -ForegroundColor Yellow
Write-Host ""

python app.py
