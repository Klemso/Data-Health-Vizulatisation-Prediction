from flask import Flask, jsonify, request
from flask_cors import CORS
from routes.data_routes import data_bp
from routes.prediction_routes import prediction_bp
from routes.persona_routes import persona_bp
import os

app = Flask(__name__)
CORS(app)

# Enregistrer les blueprints
app.register_blueprint(data_bp, url_prefix='/api/data')
app.register_blueprint(prediction_bp, url_prefix='/api/predictions')
app.register_blueprint(persona_bp, url_prefix='/api/analysis')

@app.route('/')
def home():
    return jsonify({
        "message": "API de prédiction grippe - Dashboard vaccinale",
        "status": "running"
    })

@app.route('/api/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/api/debug/test-data')
def test_data():
    """Endpoint de debug pour tester le chargement des données"""
    results = {}
    
    try:
        from data_processing.data_loader import load_sentinelle_data
        df = load_sentinelle_data()
        results['sentinelle'] = {
            'status': 'success',
            'rows': len(df),
            'columns': list(df.columns)
        }
    except Exception as e:
        import traceback
        results['sentinelle'] = {
            'status': 'error',
            'error': str(e),
            'traceback': traceback.format_exc()
        }
    
    try:
        from data_processing.data_loader import load_urgences_departement
        df = load_urgences_departement()
        results['urgences'] = {
            'status': 'success',
            'rows': len(df),
            'depts': int(df['Département Code'].nunique())
        }
    except Exception as e:
        import traceback
        results['urgences'] = {
            'status': 'error',
            'error': str(e),
            'traceback': traceback.format_exc()
        }
    
    try:
        from data_processing.data_loader import prepare_ml_dataset
        df = prepare_ml_dataset()
        results['ml_dataset'] = {
            'status': 'success',
            'rows': len(df)
        }
    except Exception as e:
        import traceback
        results['ml_dataset'] = {
            'status': 'error',
            'error': str(e),
            'traceback': traceback.format_exc()
        }
    
    return jsonify(results), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
