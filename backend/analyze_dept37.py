"""
Script pour analyser le département 37 et comprendre les prédictions élevées.
"""
from data_processing.data_loader import prepare_ml_dataset
import pandas as pd

# Charger les données
df = prepare_ml_dataset()

# Filtrer département 37
dept37 = df[df['dept_code'] == '37'].sort_values(['year', 'week'])

print("=== DÉPARTEMENT 37 (Indre-et-Loire) - ANALYSE ===\n")
print(f"Nombre de lignes: {len(dept37)}")
print(f"\nTaux urgences:")
print(f"  - Min: {dept37['taux_urgences'].min():.2f}")
print(f"  - Max: {dept37['taux_urgences'].max():.2f}")
print(f"  - Moyenne: {dept37['taux_urgences'].mean():.2f}")
print(f"  - Médiane: {dept37['taux_urgences'].median():.2f}")

print(f"\nTaux hospit:")
print(f"  - Min: {dept37['taux_hospit'].min():.2f}")
print(f"  - Max: {dept37['taux_hospit'].max():.2f}")
print(f"  - Moyenne: {dept37['taux_hospit'].mean():.2f}")

print("\n=== 10 DERNIÈRES SEMAINES ===")
print(dept37[['year', 'week', 'taux_urgences', 'taux_hospit', 'taux_urgences_lag1', 'is_winter']].tail(10).to_string())

# Comparer avec d'autres départements
print("\n\n=== COMPARAISON AVEC AUTRES DÉPARTEMENTS ===")
comparison = df.groupby('dept_code').agg({
    'taux_urgences': ['mean', 'max', 'min']
}).reset_index()
comparison.columns = ['dept_code', 'mean', 'max', 'min']
comparison = comparison.sort_values('mean', ascending=False)

print("\nTop 10 départements (taux urgences moyen):")
print(comparison.head(10).to_string())

dept37_rank = (comparison['mean'] > dept37['taux_urgences'].mean()).sum() + 1
print(f"\nRang du département 37: {dept37_rank}/{len(comparison)}")
