"""
Routes API pour accéder aux données historiques.
"""

from flask import Blueprint, jsonify, request
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from data_processing.data_loader import (
    load_sentinelle_data,
    load_sentinelle_region_data,
    load_urgences_departement,
    prepare_ml_dataset,
    load_couverture_vaccinale_dep
)

data_bp = Blueprint('data', __name__)

@data_bp.route('/sentinelle/national', methods=['GET'])
def get_sentinelle_national():
    """
    Retourne les données Sentinelles au niveau national.
    Query params:
        - year: filtrer par année (optionnel)
    """
    try:
        df = load_sentinelle_data()
        
        # Filtrer par année si spécifié
        year = request.args.get('year', type=int)
        if year:
            df = df[df['year'] == year]
        
        # Convertir en JSON
        data = df.to_dict(orient='records')
        
        return jsonify({
            'success': True,
            'count': len(data),
            'data': data
        }), 200
        
    except Exception as e:
        import traceback
        return jsonify({
            'success': False,
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 500

@data_bp.route('/sentinelle/regions', methods=['GET'])
def get_sentinelle_regions():
    """
    Retourne les données Sentinelles par région.
    Query params:
        - region_code: code région (optionnel)
        - year: année (optionnel)
    """
    try:
        df = load_sentinelle_region_data()
        
        region_code = request.args.get('region_code')
        year = request.args.get('year', type=int)
        
        if region_code:
            df = df[df['region_code'] == region_code]
        if year:
            df = df[df['year'] == year]
        
        data = df.to_dict(orient='records')
        
        return jsonify({
            'success': True,
            'count': len(data),
            'data': data
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@data_bp.route('/urgences/departements', methods=['GET'])
def get_urgences_departements():
    """
    Retourne les données urgences par département.
    Query params:
        - dept_code: code département (ex: 75)
        - year: année
        - age_group: classe d'âge
    """
    try:
        df = load_urgences_departement()
        
        dept_code = request.args.get('dept_code')
        year = request.args.get('year', type=int)
        age_group = request.args.get('age_group')
        
        if dept_code:
            df = df[df['Département Code'] == dept_code]
        if year:
            df = df[df['year'] == year]
        if age_group:
            df = df[df['Classe d\'âge'] == age_group]
        
        # Limiter le nombre de résultats
        limit = request.args.get('limit', type=int, default=100)
        df = df.head(limit)
        
        data = df.to_dict(orient='records')
        
        return jsonify({
            'success': True,
            'count': len(data),
            'data': data
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@data_bp.route('/stats/departements', methods=['GET'])
def get_departement_stats():
    """
    Statistiques agrégées par département.
    """
    try:
        df = load_urgences_departement()
        
        # Grouper par département avec gestion des NaN
        stats = df.groupby(['Département Code', 'Département']).agg({
            'Taux de passages aux urgences pour grippe': lambda x: x.dropna().mean() if len(x.dropna()) > 0 else 0,
            'Taux d\'hospitalisations après passages aux urgences pour grippe': lambda x: x.dropna().mean() if len(x.dropna()) > 0 else 0
        }).reset_index()
        
        stats.columns = ['dept_code', 'dept_name', 'avg_urgences', 'avg_hospit']
        
        # Arrondir les valeurs
        stats['avg_urgences'] = stats['avg_urgences'].round(2)
        stats['avg_hospit'] = stats['avg_hospit'].round(2)
        
        # Trier par code département
        stats = stats.sort_values('dept_code')
        
        data = stats.to_dict(orient='records')
        
        return jsonify({
            'success': True,
            'count': len(data),
            'data': data
        }), 200
        
    except Exception as e:
        import traceback
        return jsonify({
            'success': False,
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 500

@data_bp.route('/stats/age-groups', methods=['GET'])
def get_age_group_stats():
    """
    Statistiques par classe d'âge.
    """
    try:
        df = load_urgences_departement()
        
        # Grouper par classe d'âge
        stats = df.groupby('Classe d\'âge').agg({
            'Taux de passages aux urgences pour grippe': 'mean',
            'Taux d\'hospitalisations après passages aux urgences pour grippe': 'mean'
        }).reset_index()
        
        stats.columns = ['age_group', 'avg_urgences', 'avg_hospit']
        
        data = stats.to_dict(orient='records')
        
        return jsonify({
            'success': True,
            'count': len(data),
            'data': data
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@data_bp.route('/ml-dataset', methods=['GET'])
def get_ml_dataset():
    """
    Retourne le dataset préparé pour le ML.
    """
    try:
        df = prepare_ml_dataset()
        
        # Limiter les résultats
        limit = request.args.get('limit', type=int, default=200)
        df = df.tail(limit)
        
        data = df.to_dict(orient='records')
        
        return jsonify({
            'success': True,
            'count': len(data),
            'data': data
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@data_bp.route('/vaccination-coverage', methods=['GET'])
def get_vaccination_coverage():
    """
    Retourne la couverture vaccinale par département, saison et groupe d'âge.
    Query params:
        - season: filtrer par saison (ex: 2023-2024)
        - age_group: filtrer par groupe d'âge
        - dept_name: filtrer par département
    """
    try:
        df = load_couverture_vaccinale_dep()
        
        if df.empty:
            return jsonify({
                'success': False,
                'error': 'Aucune donnée de couverture vaccinale disponible'
            }), 404
        
        # Filtres optionnels
        season = request.args.get('season')
        age_group = request.args.get('age_group')
        dept_name = request.args.get('dept_name')
        
        if season:
            df = df[df['season'] == season]
        if age_group:
            df = df[df['age_group'] == age_group]
        if dept_name:
            df = df[df['dept_name'].str.contains(dept_name, case=False, na=False)]
        
        # Convertir en JSON
        data = df.to_dict(orient='records')
        
        # Obtenir les valeurs uniques pour les filtres
        seasons = sorted(df['season'].unique().tolist(), reverse=True)
        age_groups = df['age_group'].unique().tolist()
        departments = sorted(df['dept_name'].unique().tolist())
        
        return jsonify({
            'success': True,
            'count': len(data),
            'data': data,
            'filters': {
                'seasons': seasons,
                'age_groups': age_groups,
                'departments': departments
            }
        }), 200
        
    except Exception as e:
        import traceback
        return jsonify({
            'success': False,
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 500
