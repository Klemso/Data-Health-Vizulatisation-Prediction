"""
Script de test pour débugger le chargement des données
"""
import sys
from pathlib import Path

# Ajouter le dossier parent au path
sys.path.append(str(Path(__file__).parent))

print("=" * 60)
print("TEST 1: Chargement Sentinelles")
print("=" * 60)
try:
    from data_processing.data_loader import load_sentinelle_data
    df = load_sentinelle_data()
    print(f"✓ Sentinelles chargées: {len(df)} lignes")
    print(f"  Colonnes: {list(df.columns)}")
    print(f"  Années: {sorted(df['year'].unique())}")
except Exception as e:
    print(f"✗ Erreur: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("TEST 2: Chargement Urgences Département")
print("=" * 60)
try:
    from data_processing.data_loader import load_urgences_departement
    df = load_urgences_departement()
    print(f"✓ Urgences chargées: {len(df)} lignes")
    print(f"  Départements: {df['Département Code'].nunique()}")
    print(f"  Années: {sorted(df['year'].unique())}")
except Exception as e:
    print(f"✗ Erreur: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("TEST 3: Préparation dataset ML")
print("=" * 60)
try:
    from data_processing.data_loader import prepare_ml_dataset
    df = prepare_ml_dataset()
    print(f"✓ Dataset ML préparé: {len(df)} lignes")
    print(f"  Colonnes: {list(df.columns)}")
    print(f"  Départements: {df['dept_code'].nunique()}")
except Exception as e:
    print(f"✗ Erreur: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("Tous les tests terminés!")
print("=" * 60)
