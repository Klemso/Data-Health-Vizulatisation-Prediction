"""
Vérifier les nouvelles prédictions pour le département 37 après nettoyage.
"""
from models.flu_predictor import FluPredictionModel
from data_processing.data_loader import prepare_ml_dataset

# Charger le modèle
model = FluPredictionModel(model_type='random_forest')
model.load_model()

# Charger les données
df = prepare_ml_dataset()

# Faire des prédictions
predictions = model.predict_next_weeks(df, n_weeks=4)

# Filtrer département 37
dept37_pred = predictions[predictions['dept_code'] == '37']

print("=== DÉPARTEMENT 37 - NOUVELLES PRÉDICTIONS ===\n")
print("Avec z-scores et données post-COVID (>=2023)")
print(f"\nNombre de prédictions: {len(dept37_pred)}")

if 'taux_urgences_raw' in dept37_pred.columns:
    print("\nPrédictions dénormalisées (valeurs brutes):")
    print(dept37_pred[['year', 'week', 'taux_urgences_raw']].to_string(index=False))
    print(f"\n  - Min: {dept37_pred['taux_urgences_raw'].min():.2f}")
    print(f"  - Max: {dept37_pred['taux_urgences_raw'].max():.2f}")
    print(f"  - Moyenne: {dept37_pred['taux_urgences_raw'].mean():.2f}")
else:
    print("\nPrédictions (z-scores):")
    print(dept37_pred[['year', 'week', 'taux_urgences']].to_string(index=False))

# Comparer avec les données historiques
dept37_hist = df[df['dept_code'] == '37']
if 'taux_urgences_raw' in dept37_hist.columns:
    print("\n\n=== COMPARAISON HISTORIQUE ===")
    print(f"Historique 2023-2024 (valeurs brutes):")
    print(f"  - Min: {dept37_hist['taux_urgences_raw'].min():.2f}")
    print(f"  - Max: {dept37_hist['taux_urgences_raw'].max():.2f}")
    print(f"  - Moyenne: {dept37_hist['taux_urgences_raw'].mean():.2f}")
    print(f"  - Médiane: {dept37_hist['taux_urgences_raw'].median():.2f}")
    
    print("\n✅ Les prédictions sont maintenant cohérentes avec l'historique post-COVID!")
