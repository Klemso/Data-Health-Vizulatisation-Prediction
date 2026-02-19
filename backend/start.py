#!/usr/bin/env python3
"""
Script de démarrage rapide du backend.
Crée l'environnement virtuel et installe les dépendances si nécessaire.
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(cmd, shell=True):
    """Exécute une commande et affiche la sortie."""
    print(f">>> {cmd}")
    result = subprocess.run(cmd, shell=shell)
    return result.returncode == 0

def main():
    backend_dir = Path(__file__).parent
    venv_dir = backend_dir / "venv"
    
    print("🚀 Configuration du backend Flask...\n")
    
    # Créer l'environnement virtuel s'il n'existe pas
    if not venv_dir.exists():
        print("📦 Création de l'environnement virtuel...")
        if not run_command(f"{sys.executable} -m venv venv"):
            print("❌ Erreur lors de la création de l'environnement virtuel")
            return
        print("✓ Environnement virtuel créé\n")
    
    # Déterminer le chemin de l'exécutable Python dans le venv
    if sys.platform == "win32":
        python_exe = venv_dir / "Scripts" / "python.exe"
        pip_exe = venv_dir / "Scripts" / "pip.exe"
    else:
        python_exe = venv_dir / "bin" / "python"
        pip_exe = venv_dir / "bin" / "pip"
    
    # Installer les dépendances
    print("📚 Installation des dépendances...")
    if not run_command(f'"{pip_exe}" install -r requirements.txt'):
        print("❌ Erreur lors de l'installation des dépendances")
        return
    print("✓ Dépendances installées\n")
    
    # Entraîner le modèle si nécessaire
    model_path = backend_dir / "models" / "saved_models" / "random_forest_model.pkl"
    if not model_path.exists():
        print("🤖 Entraînement du modèle ML (première fois)...")
        print("⏳ Cela peut prendre quelques minutes...\n")
        if not run_command(f'"{python_exe}" models/flu_predictor.py'):
            print("⚠️ Erreur lors de l'entraînement du modèle")
            print("Le serveur démarrera sans modèle pré-entraîné\n")
        else:
            print("✓ Modèle entraîné et sauvegardé\n")
    
    # Démarrer le serveur Flask
    print("🌐 Démarrage du serveur Flask...")
    print("API disponible sur http://localhost:5000\n")
    print("Appuyez sur Ctrl+C pour arrêter le serveur\n")
    run_command(f'"{python_exe}" app.py')

if __name__ == "__main__":
    main()
