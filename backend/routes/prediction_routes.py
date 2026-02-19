"""
Routes API pour les prédictions ML.
"""

from flask import Blueprint, jsonify, request
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from models.flu_predictor import FluPredictionModel
from data_processing.data_loader import prepare_ml_dataset

prediction_bp = Blueprint('predictions', __name__)

# Charger le modèle au démarrage (ou le créer si nécessaire)
model = None

def get_model():
    """Charge ou crée le modèle."""
    global model
    if model is None:
        model = FluPredictionModel(model_type='random_forest')
        try:
            model.load_model()
            print("✓ Modèle chargé depuis le disque")
        except FileNotFoundError:
            print("⚠ Modèle non trouvé. Entraînement en cours...")
            print("⏳ Cela peut prendre 1-2 minutes...")
            df = prepare_ml_dataset()
            metrics = model.train(df)
            model.save_model()
            print(f"✓ Modèle entraîné - R²: {metrics['test']['r2']:.4f}")
    return model

@prediction_bp.route('/next-weeks', methods=['GET'])
def predict_next_weeks():
    """
    Prédit les prochaines semaines pour tous les départements.
    Query params:
        - n_weeks: nombre de semaines à prédire (défaut: 4)
    """
    try:
        n_weeks = request.args.get('n_weeks', type=int, default=4)
        
        if n_weeks < 1 or n_weeks > 12:
            return jsonify({
                'success': False,
                'error': 'n_weeks doit être entre 1 et 12'
            }), 400
        
        # Charger le modèle et les données
        predictor = get_model()
        current_data = prepare_ml_dataset()
        
        # Faire les prédictions
        predictions = predictor.predict_next_weeks(current_data, n_weeks=n_weeks)
        
        data = predictions.to_dict(orient='records')
        
        return jsonify({
            'success': True,
            'n_weeks': n_weeks,
            'count': len(data),
            'predictions': data
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@prediction_bp.route('/risk-departments', methods=['GET'])
def get_risk_departments():
    """
    Identifie les départements à risque.
    Query params:
        - n_weeks: nombre de semaines à prédire (défaut: 4)
        - threshold: percentile de risque (défaut: 75)
    """
    try:
        n_weeks = request.args.get('n_weeks', type=int, default=4)
        threshold = request.args.get('threshold', type=int, default=75)
        
        # Charger le modèle et faire les prédictions
        predictor = get_model()
        current_data = prepare_ml_dataset()
        predictions = predictor.predict_next_weeks(current_data, n_weeks=n_weeks)
        
        # Utiliser les valeurs brutes dénormalisées
        value_col = 'taux_urgences_raw' if 'taux_urgences_raw' in predictions.columns else 'taux_urgences'
        
        # Identifier les départements à risque
        risk_depts = predictor.get_risk_departments(predictions, threshold_percentile=threshold)
        
        # Détails par département à risque
        risk_details = []
        for dept in risk_depts:
            dept_pred = predictions[predictions['dept_code'] == dept]
            if not dept_pred.empty:
                avg_taux = dept_pred[value_col].mean()
                max_taux = dept_pred[value_col].max()
                risk_details.append({
                    'dept_code': dept,
                    'avg_predicted_rate': float(avg_taux),
                    'max_predicted_rate': float(max_taux)
                })
        
        # Trier par taux moyen décroissant
        risk_details.sort(key=lambda x: x['avg_predicted_rate'], reverse=True)
        
        return jsonify({
            'success': True,
            'threshold_percentile': threshold,
            'n_weeks': n_weeks,
            'risk_departments_count': len(risk_details),
            'risk_departments': risk_details
        }), 200
        
    except Exception as e:
        import traceback
        return jsonify({
            'success': False,
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 500

@prediction_bp.route('/department/<dept_code>', methods=['GET'])
def predict_department(dept_code):
    """
    Prédit les prochaines semaines pour un département spécifique.
    Args:
        dept_code: code département (ex: 75)
    Query params:
        - n_weeks: nombre de semaines (défaut: 4)
    """
    try:
        n_weeks = request.args.get('n_weeks', type=int, default=4)
        
        # Charger le modèle et données
        predictor = get_model()
        current_data = prepare_ml_dataset()
        
        # Filtrer pour le département
        dept_data = current_data[current_data['dept_code'] == dept_code]
        
        if dept_data.empty:
            return jsonify({
                'success': False,
                'error': f'Département {dept_code} non trouvé'
            }), 404
        
        # Prédictions
        predictions = predictor.predict_next_weeks(dept_data, n_weeks=n_weeks)
        
        data = predictions.to_dict(orient='records')
        
        return jsonify({
            'success': True,
            'dept_code': dept_code,
            'n_weeks': n_weeks,
            'count': len(data),
            'predictions': data
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@prediction_bp.route('/age-risk', methods=['GET'])
def get_age_risk():
    """
    Analyse des risques par tranche d'âge.
    """
    try:
        from data_processing.data_loader import load_urgences_departement
        
        df = load_urgences_departement()
        
        # Calculer statistiques par âge
        age_stats = df.groupby('Classe d\'âge').agg({
            'Taux de passages aux urgences pour grippe': ['mean', 'max', 'std'],
            'Taux d\'hospitalisations après passages aux urgences pour grippe': ['mean', 'max']
        }).reset_index()
        
        age_stats.columns = [
            'age_group', 
            'avg_urgences', 'max_urgences', 'std_urgences',
            'avg_hospit', 'max_hospit'
        ]
        
        # Calculer un score de risque (normalisé)
        age_stats['risk_score'] = (
            age_stats['avg_urgences'] / age_stats['avg_urgences'].max() * 0.5 +
            age_stats['avg_hospit'] / age_stats['avg_hospit'].max() * 0.5
        ) * 100
        
        # Trier par score de risque
        age_stats = age_stats.sort_values('risk_score', ascending=False)
        
        data = age_stats.to_dict(orient='records')
        
        return jsonify({
            'success': True,
            'count': len(data),
            'age_risk_analysis': data
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@prediction_bp.route('/model-info', methods=['GET'])
def get_model_info():
    """
    Informations sur le modèle actuel.
    """
    try:
        predictor = get_model()
        
        return jsonify({
            'success': True,
            'model_type': predictor.model_type,
            'features': predictor.feature_columns,
            'target': predictor.target_column,
            'trained': predictor.model is not None
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
