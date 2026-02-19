"""
Module de chargement et nettoyage des données brutes.
Traite les fichiers CSV et Excel décrits dans le README.
"""

import pandas as pd
import numpy as np
import os
from pathlib import Path

# Chemin vers les données brutes
RAW_DATA_PATH = Path(__file__).parent.parent.parent / "raw_data"

def load_sentinelle_data():
    """
    Charge les données Sentinelles (incidence grippe hebdomadaire).
    Returns: DataFrame avec colonnes normalisées
    """
    # Ignorer la première ligne (métadonnées JSON) et lire à partir de la ligne 2
    df = pd.read_csv(RAW_DATA_PATH / "sentinelle.csv", skiprows=1)
    
    # Convertir week en année et semaine séparées
    df['year'] = df['week'].astype(str).str[:4].astype(int)
    df['week_num'] = df['week'].astype(str).str[4:].astype(int)
    
    return df

def load_sentinelle_region_data():
    """
    Charge les données Sentinelles par région.
    Returns: DataFrame avec geo_insee comme code région
    """
    # Ignorer la première ligne (métadonnées JSON)
    df = pd.read_csv(RAW_DATA_PATH / "sentinelle-region.csv", skiprows=1)
    
    # Convertir week en année et semaine
    df['year'] = df['week'].astype(str).str[:4].astype(int)
    df['week_num'] = df['week'].astype(str).str[4:].astype(int)
    
    # Renommer geo_insee en region_code pour clarté
    df['region_code'] = df['geo_insee'].astype(str)
    
    return df

def load_urgences_departement():
    """
    Charge données passages aux urgences et SOS Médecins par département.
    Returns: DataFrame avec codes département et classes d'âge
    """
    df = pd.read_csv(RAW_DATA_PATH / "grippe-passages-aux-urgences-et-actes-sos-medecins-departement.csv")
    
    # Extraire année et numéro de semaine depuis 'Semaine' (format: YYYY-SWW)
    df['year'] = df['Semaine'].str.split('-').str[0].astype(int)
    df['week_num'] = df['Semaine'].str.split('-S').str[1].astype(int)
    
    # Nettoyer les colonnes de taux (remplacer vides par NaN)
    taux_cols = [
        'Taux de passages aux urgences pour grippe',
        'Taux d\'hospitalisations après passages aux urgences pour grippe',
        'Taux d\'actes médicaux SOS médecins pour grippe'
    ]
    
    for col in taux_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Normaliser les codes département (garder les zéros initiaux)
    df['Département Code'] = df['Département Code'].astype(str).str.zfill(2)
    
    return df

def load_couverture_vaccinale_dep():
    """
    Charge les données de couverture vaccinale par département et par groupe d'âge.
    
    Returns:
        pd.DataFrame: DataFrame avec colonnes dept_name, season, age_group, coverage_pct
    """
    file_path = os.path.join(os.path.dirname(__file__), '..', '..', 'raw_data', 
                            'SEV_2024_Tableau_20_CV_grippe_donnees_dep_par_saison_groupe_age _2024.xlsx')
    
    try:
        # Charger le fichier Excel brut
        df_raw = pd.read_excel(file_path, sheet_name=0, header=None)
        
        # Row 4 contient les saisons, Row 5 contient les groupes d'âge
        seasons_row = df_raw.iloc[4]
        age_groups_row = df_raw.iloc[5]
        
        # Construire un mapping colonne -> (saison, groupe d'âge)
        column_mapping = {}
        current_season = None
        
        for col_idx in range(3, len(seasons_row)):
            # Vérifier s'il y a une nouvelle saison
            if pd.notna(seasons_row[col_idx]) and seasons_row[col_idx] != '':
                season_str = str(seasons_row[col_idx])
                if 'Saison' in season_str or '-' in season_str:
                    current_season = season_str.replace('Saison ', '')
            
            # Récupérer le groupe d'âge
            age_group = age_groups_row[col_idx] if pd.notna(age_groups_row[col_idx]) else 'Unknown'
            
            if current_season:
                column_mapping[col_idx] = (current_season, age_group)
        
        # Parser les données à partir de la ligne 6
        result_data = []
        
        for row_idx in range(6, len(df_raw)):
            row = df_raw.iloc[row_idx]
            
            # Colonnes 1 et 2 contiennent le numéro et le nom du département
            dept_num = row[1]
            dept_name = row[2]
            
            if pd.isna(dept_name) or dept_name == '':
                continue
            
            dept_name = str(dept_name).strip()
            
            # Parcourir toutes les colonnes de données
            for col_idx, (season, age_group) in column_mapping.items():
                if col_idx < len(row):
                    coverage_value = row[col_idx]
                    
                    if pd.notna(coverage_value) and coverage_value != '':
                        try:
                            # Les valeurs sont déjà en décimales (0.45 = 45%)
                            coverage_pct = float(coverage_value) * 100
                            
                            result_data.append({
                                'dept_name': dept_name,
                                'season': season,
                                'age_group': age_group,
                                'coverage_pct': round(coverage_pct, 2)
                            })
                        except (ValueError, TypeError):
                            continue
        
        result_df = pd.DataFrame(result_data)
        
        # Nettoyer les données
        result_df = result_df[result_df['coverage_pct'] > 0]
        result_df = result_df[result_df['dept_name'] != 'nan']
        
        # Nettoyer les groupes d'âge (supprimer les espaces insécables)
        result_df['age_group'] = result_df['age_group'].str.replace('\xa0', ' ')
        
        # Supprimer les valeurs aberrantes (couverture > 100%)
        result_df = result_df[result_df['coverage_pct'] <= 100]
        
        print(f"Couverture vaccinale chargée: {len(result_df)} lignes, "
              f"{result_df['season'].nunique()} saisons, "
              f"{result_df['age_group'].nunique()} groupes d'âge, "
              f"{result_df['dept_name'].nunique()} départements")
        
        return result_df
        
    except Exception as e:
        print(f"Erreur lors du chargement de la couverture vaccinale: {e}")
        import traceback
        traceback.print_exc()
        return pd.DataFrame(columns=['dept_name', 'season', 'age_group', 'coverage_pct'])

def load_population_data():
    """
    Charge les estimations de population INSEE par département, sexe, âge.
    Returns: DataFrame avec année, département, classes d'âge
    """
    file_path = RAW_DATA_PATH / "estim-pop-dep-sexe-gca-1975-2025.xlsx"
    
    if not file_path.exists():
        print(f"Fichier non trouvé: {file_path}")
        return pd.DataFrame()
    
    # Charger une année récente (ex: 2023)
    # Le fichier a un onglet par année
    df = pd.read_excel(file_path, sheet_name='2023')
    
    return df

def normalize_age_groups(age_str):
    """
    Normalise les libellés de tranches d'âge pour harmoniser les sources.
    """
    age_mapping = {
        'Tous âges': 'Tous',
        '0-4 ans': '0-4',
        '05-14 ans': '5-14',
        '15-44 ans': '15-44',
        '45-64 ans': '45-64',
        '65 ans et plus': '65+',
        'moins de 65 ans': '<65',
        'Moins de 65 ans à risque': '<65_risque',
        '65 ans et +': '65+'
    }
    
    return age_mapping.get(age_str, age_str)

def prepare_ml_dataset():
    """
    Prépare un dataset combiné pour le machine learning.
    Combine incidence, urgences, couverture vaccinale par département/semaine.
    EXCLUT les années COVID (2020-2022) et normalise avec z-scores.
    
    Returns: DataFrame prêt pour l'entraînement ML avec z-scores normalisés
    """
    # Charger les données principales
    urgences = load_urgences_departement()
    sentinelle_region = load_sentinelle_region_data()
    
    # *** FILTRER LES ANNÉES COVID (2020-2022) ***
    print(f"Données urgences avant filtrage COVID: {len(urgences)} lignes")
    urgences = urgences[urgences['year'] >= 2023]
    print(f"Données urgences après filtrage COVID (>=2023): {len(urgences)} lignes")
    
    # Agréger urgences par département et semaine (moyenne sur classes d'âge)
    urgences_agg = urgences.groupby(['Département Code', 'year', 'week_num']).agg({
        'Taux de passages aux urgences pour grippe': 'mean',
        'Taux d\'hospitalisations après passages aux urgences pour grippe': 'mean',
        'Taux d\'actes médicaux SOS médecins pour grippe': 'mean'
    }).reset_index()
    
    urgences_agg.columns = ['dept_code', 'year', 'week', 'taux_urgences', 'taux_hospit', 'taux_sos']
    
    # Remplir les valeurs manquantes
    urgences_agg['taux_urgences'] = urgences_agg['taux_urgences'].fillna(0)
    urgences_agg['taux_hospit'] = urgences_agg['taux_hospit'].fillna(0)
    urgences_agg['taux_sos'] = urgences_agg['taux_sos'].fillna(0)
    
    # Ajouter features temporelles
    urgences_agg['month'] = urgences_agg['week'].apply(lambda w: (w * 7) // 30 + 1)
    urgences_agg['is_winter'] = urgences_agg['month'].isin([11, 12, 1, 2, 3]).astype(int)
    
    # Features de lag (semaines précédentes)
    urgences_agg = urgences_agg.sort_values(['dept_code', 'year', 'week'])
    urgences_agg['taux_urgences_lag1'] = urgences_agg.groupby('dept_code')['taux_urgences'].shift(1)
    urgences_agg['taux_urgences_lag2'] = urgences_agg.groupby('dept_code')['taux_urgences'].shift(2)
    
    # Supprimer les lignes avec NaN dans les lags
    ml_dataset = urgences_agg.dropna()
    
    # *** NORMALISATION Z-SCORE PAR DÉPARTEMENT ***
    print("Application des z-scores par département...")
    
    # Colonnes à normaliser
    cols_to_normalize = ['taux_urgences', 'taux_hospit', 'taux_sos', 
                         'taux_urgences_lag1', 'taux_urgences_lag2']
    
    # Sauvegarder les valeurs originales pour référence
    for col in cols_to_normalize:
        ml_dataset[f'{col}_raw'] = ml_dataset[col]
    
    # Calculer z-score par département
    for col in cols_to_normalize:
        # Calculer mean et std par département
        dept_stats = ml_dataset.groupby('dept_code')[col].agg(['mean', 'std']).reset_index()
        dept_stats.columns = ['dept_code', f'{col}_mean', f'{col}_std']
        
        # Merge les stats
        ml_dataset = ml_dataset.merge(dept_stats, on='dept_code', how='left')
        
        # Calculer z-score: (valeur - moyenne) / écart-type
        # Éviter division par zéro en ajoutant epsilon
        ml_dataset[col] = (ml_dataset[col] - ml_dataset[f'{col}_mean']) / (ml_dataset[f'{col}_std'] + 1e-8)
        
        # Supprimer les colonnes temporaires
        ml_dataset = ml_dataset.drop(columns=[f'{col}_mean', f'{col}_std'])
    
    print(f"Dataset ML créé: {len(ml_dataset)} lignes prêtes pour ML")
    print(f"Z-scores appliqués sur: {cols_to_normalize}")
    print(f"Colonnes finales: {list(ml_dataset.columns)}")
    
    return ml_dataset

if __name__ == "__main__":
    # Test de chargement
    print("Test de chargement des données...")
    
    print("\n1. Sentinelle (France):")
    sent = load_sentinelle_data()
    print(f"   {len(sent)} lignes, colonnes: {list(sent.columns)}")
    
    print("\n2. Sentinelle (Régions):")
    sent_reg = load_sentinelle_region_data()
    print(f"   {len(sent_reg)} lignes, {sent_reg['region_code'].nunique()} régions")
    
    print("\n3. Urgences département:")
    urgences = load_urgences_departement()
    print(f"   {len(urgences)} lignes, {urgences['Département Code'].nunique()} départements")
    
    print("\n4. Dataset ML:")
    ml_data = prepare_ml_dataset()
    print(f"   {len(ml_data)} lignes prêtes pour ML")
    print(f"   Colonnes: {list(ml_data.columns)}")
    print(ml_data.head())
