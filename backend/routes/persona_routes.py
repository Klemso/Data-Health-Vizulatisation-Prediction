"""
Routes API pour l'analyse de persona démographique.
"""

from flask import Blueprint, jsonify, request
from models.persona_analyzer import get_analyzer

# Créer le blueprint
persona_bp = Blueprint('persona', __name__)


@persona_bp.route('/persona/<dept_search>', methods=['GET'])
def get_department_persona(dept_search):
    """
    Analyse le persona d'un département par code ou nom.
    
    Args:
        dept_search: Code département (ex: "37") ou nom (ex: "Indre-et-Loire")
    
    Returns:
        JSON avec l'analyse complète ou erreur 404
    
    Exemple:
        GET /api/analysis/persona/37
        GET /api/analysis/persona/Paris
    """
    try:
        analyzer = get_analyzer()
        result = analyzer.analyze_department(dept_search)
        
        if result is None:
            return jsonify({
                'error': 'Département non trouvé',
                'search_term': dept_search,
                'message': 'Veuillez vérifier le code ou le nom du département'
            }), 404
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({
            'error': 'Erreur lors de l\'analyse',
            'message': str(e)
        }), 500


@persona_bp.route('/departments', methods=['GET'])
def get_all_departments():
    """
    Retourne la liste de tous les départements disponibles.
    
    Returns:
        JSON avec la liste des départements {code, name}
    
    Exemple:
        GET /api/analysis/departments
    """
    try:
        analyzer = get_analyzer()
        departments = analyzer.get_all_departments()
        
        return jsonify({
            'count': len(departments),
            'departments': departments
        }), 200
        
    except Exception as e:
        return jsonify({
            'error': 'Erreur lors de la récupération des départements',
            'message': str(e)
        }), 500


@persona_bp.route('/persona/<dept_search>/age-distribution', methods=['GET'])
def get_age_distribution(dept_search):
    """
    Retourne uniquement la distribution par âge d'un département.
    
    Args:
        dept_search: Code département ou nom
    
    Returns:
        JSON avec la distribution par âge
    
    Exemple:
        GET /api/analysis/persona/37/age-distribution
    """
    try:
        analyzer = get_analyzer()
        dept_data = analyzer.find_department(dept_search)
        
        if dept_data is None:
            return jsonify({
                'error': 'Département non trouvé',
                'search_term': dept_search
            }), 404
        
        age_distribution = analyzer.get_age_distribution(dept_data)
        
        return jsonify({
            'department': {
                'code': str(dept_data['dept_code']),
                'name': dept_data['dept_name'],
                'total_population': int(dept_data['e_total'])
            },
            'age_distribution': age_distribution
        }), 200
        
    except Exception as e:
        return jsonify({
            'error': 'Erreur lors de l\'analyse',
            'message': str(e)
        }), 500


@persona_bp.route('/search', methods=['GET'])
def search_departments():
    """
    Recherche de départements par mot-clé.
    
    Query params:
        q: Terme de recherche
    
    Returns:
        JSON avec les départements correspondants
    
    Exemple:
        GET /api/analysis/search?q=Paris
    """
    try:
        query = request.args.get('q', '').strip()
        
        if not query:
            return jsonify({
                'error': 'Paramètre de recherche manquant',
                'message': 'Utilisez ?q=terme_recherche'
            }), 400
        
        analyzer = get_analyzer()
        all_depts = analyzer.get_all_departments()
        
        # Recherche insensible à la casse
        query_lower = query.lower()
        matches = [
            dept for dept in all_depts
            if query_lower in dept['code'].lower() or query_lower in dept['name'].lower()
        ]
        
        return jsonify({
            'query': query,
            'count': len(matches),
            'results': matches
        }), 200
        
    except Exception as e:
        return jsonify({
            'error': 'Erreur lors de la recherche',
            'message': str(e)
        }), 500


@persona_bp.route('/demo/<age_group>', methods=['GET'])
def get_demo_recommendations(age_group):
    """
    Endpoint de démonstration pour montrer les recommandations par tranche d'âge.
    Utile pour les présentations et tests.
    
    Args:
        age_group: Tranche d'âge (format: "0-19", "20-39", "40-59", "60-74", "75plus")
    
    Returns:
        JSON avec recommandations pour cette tranche d'âge
    
    Exemple:
        GET /api/analysis/demo/75plus
    """
    try:
        # Mapper les formats d'URL aux formats internes
        age_mapping = {
            '0-19': '0-19 ans',
            '20-39': '20-39 ans',
            '40-59': '40-59 ans',
            '60-74': '60-74 ans',
            '75plus': '75+ ans',
            '75+': '75+ ans'
        }
        
        internal_age = age_mapping.get(age_group, age_group)
        
        analyzer = get_analyzer()
        
        # Utiliser la méthode pour obtenir les recommandations
        recommendations = analyzer._get_ai_optimized_recommendations(internal_age, top_n=8)
        
        if not recommendations:
            return jsonify({
                'error': 'Tranche d\'âge invalide',
                'message': f'Valeurs acceptées: {", ".join(age_mapping.keys())}',
                'age_group_received': age_group
            }), 400
        
        return jsonify({
            'age_group': internal_age,
            'recommendations_count': len(recommendations),
            'recommendations': recommendations,
            'demo_mode': True
        }), 200
        
    except Exception as e:
        return jsonify({
            'error': 'Erreur lors de la génération des recommandations',
            'message': str(e)
        }), 500
