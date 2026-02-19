"""
Module d'analyse démographique pour déterminer le persona majoritaire d'un département
et générer des recommandations personnalisées pour la campagne de vaccination.
"""

import pandas as pd
import os
from typing import Dict, Optional, List


class PersonaAnalyzer:
    """Analyse les données démographiques et génère des personas avec recommandations."""
    
    def __init__(self, data_path: str = None, channels_path: str = None):
        """
        Initialise l'analyseur avec le fichier de données démographiques.
        
        Args:
            data_path: Chemin vers le fichier Excel des estimations de population
            channels_path: Chemin vers le CSV des canaux de communication
        """
        if data_path is None:
            # Chemin par défaut
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            data_path = os.path.join(base_dir, '..', 'raw_data', 'estim-pop-dep-sexe-gca-1975-2025.xlsx')
        
        if channels_path is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            channels_path = os.path.join(base_dir, '..', 'raw_data', 'communication_channels_by_age.csv')
        
        self.data_path = data_path
        self.channels_path = channels_path
        self.df = None
        self.channels_df = None
        self._load_data()
        self._load_channels()
    
    def _load_data(self):
        """Charge et nettoie les données démographiques."""
        try:
            # Charger la feuille 2025 (données les plus récentes)
            df = pd.read_excel(self.data_path, sheet_name='2025', header=None, skiprows=5)
            
            # Définir les noms de colonnes
            # Ordre: dept_code, dept_name, ENSEMBLE (5 tranches + total), HOMMES (5 tranches + total), FEMMES (5 tranches + total)
            df.columns = [
                'dept_code', 'dept_name',
                'e_0_19', 'e_20_39', 'e_40_59', 'e_60_74', 'e_75plus', 'e_total',
                'h_0_19', 'h_20_39', 'h_40_59', 'h_60_74', 'h_75plus', 'h_total',
                'f_0_19', 'f_20_39', 'f_40_59', 'f_60_74', 'f_75plus', 'f_total'
            ]
            
            # Nettoyer les données
            df = df.dropna(subset=['dept_code'])
            df = df[df['dept_code'].astype(str).str.isnumeric()]
            
            # Convertir les colonnes numériques
            numeric_cols = [col for col in df.columns if col not in ['dept_code', 'dept_name']]
            for col in numeric_cols:
                df[col] = pd.to_numeric(df[col], errors='coerce')
            
            self.df = df
            print(f"✅ Données démographiques chargées: {len(self.df)} départements")
            
        except Exception as e:
            print(f"❌ Erreur lors du chargement des données démographiques: {e}")
            self.df = pd.DataFrame()
    
    def _load_channels(self):
        """Charge les données des canaux de communication depuis le CSV."""
        try:
            self.channels_df = pd.read_csv(self.channels_path, encoding='utf-8')
            print(f"✅ Canaux de communication chargés: {len(self.channels_df)} recommandations")
        except Exception as e:
            print(f"❌ Erreur lors du chargement des canaux: {e}")
            self.channels_df = pd.DataFrame()
    
    def find_department(self, search_term: str) -> Optional[pd.Series]:
        """
        Recherche un département par code ou nom.
        
        Args:
            search_term: Code département (ex: "37") ou nom (ex: "Indre-et-Loire", "Paris")
        
        Returns:
            Données du département si trouvé, None sinon
        """
        if self.df is None or self.df.empty:
            return None
        
        search_term = str(search_term).strip()
        
        # Recherche par code exact
        dept_by_code = self.df[self.df['dept_code'] == search_term]
        if not dept_by_code.empty:
            return dept_by_code.iloc[0]
        
        # Recherche par nom (insensible à la casse, recherche partielle)
        dept_by_name = self.df[
            self.df['dept_name'].str.contains(search_term, case=False, na=False)
        ]
        if not dept_by_name.empty:
            return dept_by_name.iloc[0]
        
        return None
    
    def get_age_distribution(self, dept_data: pd.Series) -> Dict[str, Dict]:
        """
        Calcule la distribution par âge pour un département.
        
        Args:
            dept_data: Série pandas contenant les données du département
        
        Returns:
            Dictionnaire avec les tranches d'âge et leurs statistiques
        """
        total = dept_data['e_total']
        
        if pd.isna(total) or total == 0:
            return {}
        
        age_groups = {
            '0-19 ans': {
                'population': int(dept_data['e_0_19']),
                'percentage': round((dept_data['e_0_19'] / total) * 100, 1),
                'hommes': int(dept_data['h_0_19']),
                'femmes': int(dept_data['f_0_19'])
            },
            '20-39 ans': {
                'population': int(dept_data['e_20_39']),
                'percentage': round((dept_data['e_20_39'] / total) * 100, 1),
                'hommes': int(dept_data['h_20_39']),
                'femmes': int(dept_data['f_20_39'])
            },
            '40-59 ans': {
                'population': int(dept_data['e_40_59']),
                'percentage': round((dept_data['e_40_59'] / total) * 100, 1),
                'hommes': int(dept_data['h_40_59']),
                'femmes': int(dept_data['f_40_59'])
            },
            '60-74 ans': {
                'population': int(dept_data['e_60_74']),
                'percentage': round((dept_data['e_60_74'] / total) * 100, 1),
                'hommes': int(dept_data['h_60_74']),
                'femmes': int(dept_data['f_60_74'])
            },
            '75+ ans': {
                'population': int(dept_data['e_75plus']),
                'percentage': round((dept_data['e_75plus'] / total) * 100, 1),
                'hommes': int(dept_data['h_75plus']),
                'femmes': int(dept_data['f_75plus'])
            }
        }
        
        return age_groups
    
    def get_dominant_persona(self, age_distribution: Dict[str, Dict]) -> Dict:
        """
        Identifie les 2 tranches d'âge les plus importantes et génère les personas correspondants.
        
        Args:
            age_distribution: Distribution par âge du département
        
        Returns:
            Dictionnaire avec le persona dominant, le secondaire et leurs caractéristiques
        """
        if not age_distribution:
            return {}
        
        # Trier les tranches d'âge par pourcentage décroissant
        sorted_ages = sorted(age_distribution.items(), key=lambda x: x[1]['percentage'], reverse=True)
        
        # Persona principal (le plus important)
        primary_age = sorted_ages[0]
        primary_group = primary_age[0]
        primary_stats = primary_age[1]
        
        primary_recommendations = self._get_recommendations_for_age_group(primary_group)
        
        primary_persona = {
            'age_group': primary_group,
            'percentage': primary_stats['percentage'],
            'population': primary_stats['population'],
            'description': self._get_persona_description(primary_group),
            'recommendations': primary_recommendations,
            'priority_level': self._get_priority_level(primary_group)
        }
        
        # Persona secondaire (2ème plus important)
        secondary_persona = None
        if len(sorted_ages) > 1:
            secondary_age = sorted_ages[1]
            secondary_group = secondary_age[0]
            secondary_stats = secondary_age[1]
            
            secondary_recommendations = self._get_recommendations_for_age_group(secondary_group)
            
            secondary_persona = {
                'age_group': secondary_group,
                'percentage': secondary_stats['percentage'],
                'population': secondary_stats['population'],
                'description': self._get_persona_description(secondary_group),
                'recommendations': secondary_recommendations,
                'priority_level': self._get_priority_level(secondary_group)
            }
        
        return {
            'primary': primary_persona,
            'secondary': secondary_persona
        }
    
    def _get_persona_description(self, age_group: str) -> str:
        """Retourne une description du persona selon la tranche d'âge."""
        descriptions = {
            '0-19 ans': 'Population jeune (enfants et adolescents)',
            '20-39 ans': 'Jeunes adultes actifs',
            '40-59 ans': 'Adultes en activité professionnelle',
            '60-74 ans': 'Seniors actifs',
            '75+ ans': 'Personnes âgées'
        }
        return descriptions.get(age_group, 'Population générale')
    
    def _get_priority_level(self, age_group: str) -> str:
        """Détermine le niveau de priorité vaccinale selon la tranche d'âge."""
        if age_group in ['60-74 ans', '75+ ans']:
            return 'Très élevée'
        elif age_group == '40-59 ans':
            return 'Élevée'
        elif age_group == '20-39 ans':
            return 'Modérée'
        else:  # 0-19 ans
            return 'Modérée à élevée (selon comorbidités)'
    
    def _get_ai_optimized_recommendations(self, age_group: str, top_n: int = 8) -> List[Dict[str, str]]:
        """
        Génère des recommandations optimisées par IA (simulée) depuis le CSV.
        Utilise un scoring basé sur l'efficacité et la priorité.
        
        Args:
            age_group: Tranche d'âge dominante
            top_n: Nombre de recommandations à retourner
        
        Returns:
            Liste de recommandations scorées et triées
        """
        if self.channels_df is None or self.channels_df.empty:
            return self._get_fallback_recommendations(age_group)
        
        # Filtrer les canaux pour la tranche d'âge
        age_channels = self.channels_df[self.channels_df['age_group'] == age_group].copy()
        
        if age_channels.empty:
            return self._get_fallback_recommendations(age_group)
        
        # Calcul du score IA (pondération efficacité + priorité)
        # Score = (efficacité * 0.7) + ((5 - priorité) * 10 * 0.3)
        # Plus la priorité est basse (1 = haute priorité), plus le score est élevé
        age_channels['ai_score'] = (
            age_channels['efficacite'] * 0.7 + 
            ((5 - age_channels['priorite']) * 10 * 0.3)
        )
        
        # Trier par score décroissant
        age_channels = age_channels.sort_values('ai_score', ascending=False)
        
        # Prendre les top_n recommandations
        top_channels = age_channels.head(top_n)
        
        # Formater les recommandations
        recommendations = []
        for _, row in top_channels.iterrows():
            recommendations.append({
                'canal': row['canal'],
                'type': row['type_canal'],
                'efficacite': f"{int(row['efficacite'])}%",
                'ai_score': f"{row['ai_score']:.1f}/100",
                'description': row['description'],
                'justification': row['justification'],
                'source': row['source']
            })
        
        return recommendations
    
    def _get_fallback_recommendations(self, age_group: str) -> List[Dict[str, str]]:
        """
        Recommandations de secours si le CSV n'est pas disponible.
        
        Args:
            age_group: Tranche d'âge dominante
        
        Returns:
            Liste de recommandations basiques
        """
        recommendations_map = {
            '0-19 ans': [
                {
                    'type': 'Communication',
                    'action': 'Campagnes ciblées dans les écoles et collèges',
                    'details': 'Informer les parents sur les bénéfices de la vaccination pédiatrique'
                },
                {
                    'type': 'Accessibilité',
                    'action': 'Vaccination en milieu scolaire',
                    'details': 'Organiser des séances de vaccination dans les établissements scolaires'
                },
                {
                    'type': 'Public cible',
                    'action': 'Enfants avec comorbidités en priorité',
                    'details': 'Focus sur asthme, diabète, obésité et autres facteurs de risque'
                },
                {
                    'type': 'Canaux',
                    'action': 'Médecins généralistes et pédiatres',
                    'details': 'Prescription et sensibilisation lors des consultations de routine'
                }
            ],
            '20-39 ans': [
                {
                    'type': 'Communication',
                    'action': 'Campagnes digitales et réseaux sociaux',
                    'details': 'Utiliser Instagram, TikTok, Facebook pour toucher cette population connectée'
                },
                {
                    'type': 'Accessibilité',
                    'action': 'Vaccination en entreprise et pharmacies',
                    'details': 'Faciliter l\'accès pendant les heures de travail'
                },
                {
                    'type': 'Public cible',
                    'action': 'Femmes enceintes et jeunes parents',
                    'details': 'Protection personnelle et de l\'entourage familial'
                },
                {
                    'type': 'Motivation',
                    'action': 'Éviter les arrêts de travail',
                    'details': 'Insister sur la prévention de l\'absentéisme professionnel'
                }
            ],
            '40-59 ans': [
                {
                    'type': 'Communication',
                    'action': 'Sensibilisation par les médecins traitants',
                    'details': 'Rappels lors des bilans de santé et consultations'
                },
                {
                    'type': 'Accessibilité',
                    'action': 'Vaccination en entreprise et médecine du travail',
                    'details': 'Intégration dans les programmes de santé au travail'
                },
                {
                    'type': 'Public cible',
                    'action': 'Personnes avec facteurs de risque',
                    'details': 'Diabète, maladies cardiovasculaires, obésité, immunodépression'
                },
                {
                    'type': 'Motivation',
                    'action': 'Protection familiale et professionnelle',
                    'details': 'Éviter la transmission aux proches et maintien de l\'activité'
                }
            ],
            '60-74 ans': [
                {
                    'type': 'Priorité',
                    'action': '🔴 PRIORITÉ MAXIMALE - Population à haut risque',
                    'details': 'Augmentation significative des complications et hospitalisations'
                },
                {
                    'type': 'Communication',
                    'action': 'Courriers personnalisés et relances téléphoniques',
                    'details': 'Contact direct par l\'Assurance Maladie et médecins traitants'
                },
                {
                    'type': 'Accessibilité',
                    'action': 'Vaccination à domicile si besoin',
                    'details': 'Services d\'infirmiers à domicile pour les personnes à mobilité réduite'
                },
                {
                    'type': 'Lieux',
                    'action': 'Pharmacies, cabinets médicaux, EHPAD',
                    'details': 'Multiplier les points d\'accès proche du domicile'
                },
                {
                    'type': 'Motivation',
                    'action': 'Prévention des hospitalisations',
                    'details': 'Insister sur les risques de complications graves et de décès'
                }
            ],
            '75+ ans': [
                {
                    'type': 'Priorité',
                    'action': '🔴 PRIORITÉ CRITIQUE - Population la plus vulnérable',
                    'details': 'Taux de mortalité et complications très élevés'
                },
                {
                    'type': 'Communication',
                    'action': 'Accompagnement personnalisé',
                    'details': 'Contact par les aidants, familles et professionnels de santé'
                },
                {
                    'type': 'Accessibilité',
                    'action': 'Vaccination systématique en EHPAD et à domicile',
                    'details': 'Campagnes organisées dans les établissements médico-sociaux'
                },
                {
                    'type': 'Lieux',
                    'action': 'Établissements de soins et domicile',
                    'details': 'Aller vers les personnes plutôt que l\'inverse'
                },
                {
                    'type': 'Coordination',
                    'action': 'Suivi rapproché avec les services gériatriques',
                    'details': 'Intégration dans le parcours de soins des personnes âgées'
                },
                {
                    'type': 'Motivation',
                    'action': 'Protection vitale',
                    'details': 'La vaccination peut sauver des vies dans cette tranche d\'âge'
                }
            ]
        }
        
        # Convertir l'ancien format au nouveau format
        old_format = recommendations_map.get(age_group, [])
        new_format = []
        for rec in old_format:
            new_format.append({
                'canal': rec['action'],
                'type': rec['type'],
                'efficacite': 'N/A',
                'ai_score': 'N/A',
                'description': rec['action'],
                'justification': rec['details'],
                'source': 'Santé Publique France'
            })
        return new_format
    
    def _get_recommendations_for_age_group(self, age_group: str) -> List[Dict[str, str]]:
        """
        Point d'entrée pour obtenir les recommandations.
        Utilise le CSV avec IA simulée si disponible, sinon fallback.
        
        Args:
            age_group: Tranche d'âge dominante
        
        Returns:
            Liste de recommandations optimisées
        """
        return self._get_ai_optimized_recommendations(age_group)
    
    def analyze_department(self, search_term: str) -> Optional[Dict]:
        """
        Analyse complète d'un département: recherche, distribution et persona.
        
        Args:
            search_term: Code ou nom du département
        
        Returns:
            Dictionnaire complet avec toutes les analyses ou None si non trouvé
        """
        dept_data = self.find_department(search_term)
        
        if dept_data is None:
            return None
        
        age_distribution = self.get_age_distribution(dept_data)
        dominant_persona = self.get_dominant_persona(age_distribution)
        
        return {
            'department': {
                'code': str(dept_data['dept_code']),
                'name': dept_data['dept_name'],
                'total_population': int(dept_data['e_total'])
            },
            'age_distribution': age_distribution,
            'dominant_persona': dominant_persona
        }
    
    def get_all_departments(self) -> List[Dict[str, str]]:
        """
        Retourne la liste de tous les départements disponibles.
        
        Returns:
            Liste de dictionnaires {code, name}
        """
        if self.df is None or self.df.empty:
            return []
        
        return [
            {'code': str(row['dept_code']), 'name': row['dept_name']}
            for _, row in self.df.iterrows()
        ]


# Instance singleton pour éviter de recharger les données à chaque requête
_analyzer_instance = None

def get_analyzer() -> PersonaAnalyzer:
    """Retourne l'instance unique de PersonaAnalyzer."""
    global _analyzer_instance
    if _analyzer_instance is None:
        _analyzer_instance = PersonaAnalyzer()
    return _analyzer_instance
