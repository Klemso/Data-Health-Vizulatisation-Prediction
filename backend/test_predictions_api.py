"""
Test de l'API de prédictions pour diagnostiquer l'erreur 500
"""
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent))

from models.flu_predictor import FluPredictionModel
from data_processing.data_loader import prepare_ml_dataset

print("="*80)
print("TEST API PRÉDICTIONS")
print("="*80)

try:
    print("\n1. Chargement des données...")
    current_data = prepare_ml_dataset()
    print(f"   ✓ {len(current_data)} lignes chargées")
    print(f"   Colonnes: {list(current_data.columns)}")
    
    print("\n2. Chargement du modèle...")
    predictor = FluPredictionModel(model_type='random_forest')
    predictor.load_model()
    print(f"   ✓ Modèle chargé")
    print(f"   Features attendues: {predictor.feature_columns}")
    
    print("\n3. Test de prédiction...")
    predictions = predictor.predict_next_weeks(current_data, n_weeks=4)
    print(f"   ✓ {len(predictions)} prédictions générées")
    print(f"\n   Aperçu:")
    print(predictions.head(10))
    
    print("\n4. Identification départements à risque...")
    risk_depts = predictor.get_risk_departments(predictions, threshold_percentile=75)
    print(f"   ✓ {len(risk_depts)} départements à risque")
    print(f"   Départements: {risk_depts[:10]}")
    
    print("\n" + "="*80)
    print("✅ TEST RÉUSSI")
    print("="*80)
    
except Exception as e:
    print("\n" + "="*80)
    print("❌ ERREUR DÉTECTÉE")
    print("="*80)
    print(f"\nType: {type(e).__name__}")
    print(f"Message: {str(e)}")
    
    import traceback
    print("\nStack trace complète:")
    traceback.print_exc()
