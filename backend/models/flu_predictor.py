"""
Modèles de Machine Learning pour prédire l'incidence de la grippe.
Utilise Random Forest et Régression Linéaire pour des prédictions simples.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import joblib
from pathlib import Path
import sys

# Ajouter le dossier parent au path pour imports
sys.path.append(str(Path(__file__).parent.parent))
from data_processing.data_loader import prepare_ml_dataset

MODEL_DIR = Path(__file__).parent / "saved_models"
MODEL_DIR.mkdir(exist_ok=True)

class FluPredictionModel:
    """
    Classe pour gérer l'entraînement et les prédictions du modèle grippe.
    Gère la normalisation z-score et la dénormalisation des prédictions.
    """
    
    def __init__(self, model_type='random_forest'):
        """
        Args:
            model_type: 'random_forest' ou 'linear_regression'
        """
        self.model_type = model_type
        self.model = None
        self.feature_columns = None
        self.target_column = 'taux_urgences'
        self.dept_stats = {}  # Stocker les stats par département pour dénormalisation
        
    def prepare_features(self, df):
        """
        Prépare les features pour le ML.
        """
        # Features à utiliser pour la prédiction
        feature_cols = [
            'year', 
            'week', 
            'month', 
            'is_winter',
            'taux_urgences_lag1', 
            'taux_urgences_lag2',
            'taux_hospit',
            'taux_sos'
        ]
        
        # Vérifier que toutes les colonnes existent
        available_features = [col for col in feature_cols if col in df.columns]
        self.feature_columns = available_features
        
        X = df[available_features]
        y = df[self.target_column] if self.target_column in df.columns else None
        
        return X, y
    
    def train(self, df, test_size=0.2):
        """
        Entraîne le modèle sur les données.
        Stocke les statistiques de normalisation par département.
        
        Returns:
            dict: Métriques d'évaluation
        """
        # Sauvegarder les stats pour chaque département (pour dénormalisation)
        if 'taux_urgences_raw' in df.columns:
            for dept in df['dept_code'].unique():
                dept_df = df[df['dept_code'] == dept]
                self.dept_stats[dept] = {
                    'mean': dept_df['taux_urgences_raw'].mean(),
                    'std': dept_df['taux_urgences_raw'].std()
                }
        
        X, y = self.prepare_features(df)
        
        if y is None:
            raise ValueError(f"Colonne cible '{self.target_column}' non trouvée")
        
        # Split train/test
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42
        )
        
        # Créer et entraîner le modèle
        if self.model_type == 'random_forest':
            self.model = RandomForestRegressor(
                n_estimators=100,
                max_depth=10,
                random_state=42,
                n_jobs=-1
            )
        else:  # linear_regression
            self.model = LinearRegression()
        
        self.model.fit(X_train, y_train)
        
        # Prédictions et évaluation
        y_pred_train = self.model.predict(X_train)
        y_pred_test = self.model.predict(X_test)
        
        metrics = {
            'train': {
                'mse': mean_squared_error(y_train, y_pred_train),
                'mae': mean_absolute_error(y_train, y_pred_train),
                'r2': r2_score(y_train, y_pred_train)
            },
            'test': {
                'mse': mean_squared_error(y_test, y_pred_test),
                'mae': mean_absolute_error(y_test, y_pred_test),
                'r2': r2_score(y_test, y_pred_test)
            }
        }
        
        return metrics
    
    def predict(self, X):
        """
        Fait des prédictions sur de nouvelles données.
        """
        if self.model is None:
            raise ValueError("Le modèle n'est pas entraîné. Appelez train() d'abord.")
        
        # S'assurer que X a les bonnes colonnes
        if isinstance(X, pd.DataFrame):
            X = X[self.feature_columns]
        
        predictions = self.model.predict(X)
        return predictions
    
    def denormalize_predictions(self, predictions, dept_code):
        """
        Dénormalise les prédictions z-score en valeurs brutes.
        
        Args:
            predictions: array de prédictions normalisées (z-scores)
            dept_code: code du département pour récupérer ses stats
            
        Returns:
            array de valeurs dénormalisées
        """
        if dept_code not in self.dept_stats:
            # Si pas de stats, retourner tel quel
            print(f"⚠️ Pas de stats pour département {dept_code}, retour z-score brut")
            return predictions
        
        stats = self.dept_stats[dept_code]
        # Formule inverse: valeur = z_score * std + mean
        denormalized = predictions * stats['std'] + stats['mean']
        
        # S'assurer que les valeurs sont >= 0 (taux ne peut pas être négatif)
        denormalized = np.maximum(denormalized, 0)
        
        return denormalized
    
    def predict_next_weeks(self, current_data, n_weeks=4):
        """
        Prédit les prochaines semaines pour chaque département.
        Retourne les valeurs dénormalisées (brutes).
        
        Args:
            current_data: DataFrame avec les dernières données connues
            n_weeks: nombre de semaines à prédire
            
        Returns:
            DataFrame avec les prédictions dénormalisées
        """
        predictions = []
        
        # Pour chaque département
        for dept in current_data['dept_code'].unique():
            dept_data = current_data[current_data['dept_code'] == dept].copy()
            dept_data = dept_data.sort_values(['year', 'week']).tail(1)
            
            if len(dept_data) == 0:
                continue
            
            # Prédire semaine par semaine
            for i in range(1, n_weeks + 1):
                last_row = dept_data.iloc[-1].copy()
                
                # Incrémenter la semaine
                new_week = last_row['week'] + 1
                new_year = last_row['year']
                if new_week > 52:
                    new_week = 1
                    new_year += 1
                
                # Créer nouvelle ligne pour prédiction
                new_row = pd.DataFrame([{
                    'dept_code': dept,
                    'year': new_year,
                    'week': new_week,
                    'month': (new_week * 7) // 30 + 1,
                    'is_winter': 1 if ((new_week * 7) // 30 + 1) in [11, 12, 1, 2, 3] else 0,
                    'taux_urgences_lag1': last_row['taux_urgences'],
                    'taux_urgences_lag2': last_row.get('taux_urgences_lag1', last_row['taux_urgences']),
                    'taux_hospit': last_row['taux_hospit'],
                    'taux_sos': last_row['taux_sos']
                }])
                
                # Prédire (z-score)
                X_pred, _ = self.prepare_features(new_row)
                prediction_zscore = self.predict(X_pred)[0]
                
                # Dénormaliser pour avoir la valeur brute
                prediction_raw = self.denormalize_predictions(
                    np.array([prediction_zscore]), 
                    dept
                )[0]
                
                new_row['taux_urgences'] = prediction_zscore  # Garder z-score pour la prochaine itération
                new_row['taux_urgences_raw'] = prediction_raw  # Valeur dénormalisée pour l'affichage
                new_row['is_prediction'] = True
                
                predictions.append(new_row)
                dept_data = pd.concat([dept_data, new_row], ignore_index=True)
        
        if predictions:
            return pd.concat(predictions, ignore_index=True)
        return pd.DataFrame()
    
    def get_risk_departments(self, predictions_df, threshold_percentile=75):
        """
        Identifie les départements à risque basé sur les prédictions.
        Utilise les valeurs dénormalisées si disponibles.
        
        Args:
            predictions_df: DataFrame avec les prédictions
            threshold_percentile: percentile au-dessus duquel un dept est "à risque"
            
        Returns:
            list: Codes départements à risque
        """
        if predictions_df.empty:
            return []
        
        # Utiliser les valeurs brutes si disponibles
        value_col = 'taux_urgences_raw' if 'taux_urgences_raw' in predictions_df.columns else 'taux_urgences'
        
        threshold = predictions_df[value_col].quantile(threshold_percentile / 100)
        risk_depts = predictions_df[predictions_df[value_col] >= threshold]['dept_code'].unique()
        
        return risk_depts.tolist()
    
    def save_model(self, filename=None):
        """Sauvegarde le modèle entraîné avec ses stats de normalisation."""
        if filename is None:
            filename = f"{self.model_type}_model.pkl"
        
        filepath = MODEL_DIR / filename
        joblib.dump({
            'model': self.model,
            'feature_columns': self.feature_columns,
            'model_type': self.model_type,
            'dept_stats': self.dept_stats  # Sauvegarder les stats pour dénormalisation
        }, filepath)
        
        print(f"Modèle sauvegardé: {filepath}")
    
    def load_model(self, filename=None):
        """Charge un modèle sauvegardé avec ses stats de normalisation."""
        if filename is None:
            filename = f"{self.model_type}_model.pkl"
        
        filepath = MODEL_DIR / filename
        
        if not filepath.exists():
            raise FileNotFoundError(f"Modèle non trouvé: {filepath}")
        
        data = joblib.load(filepath)
        self.model = data['model']
        self.feature_columns = data['feature_columns']
        self.model_type = data['model_type']
        self.dept_stats = data.get('dept_stats', {})  # Charger les stats si disponibles
        
        print(f"Modèle chargé: {filepath}")
        if self.dept_stats:
            print(f"  Stats de normalisation pour {len(self.dept_stats)} départements")


def train_and_save_models():
    """
    Script pour entraîner et sauvegarder les modèles.
    """
    print("Chargement des données...")
    df = prepare_ml_dataset()
    print(f"Dataset: {len(df)} lignes")
    
    # Entraîner Random Forest
    print("\n=== Entraînement Random Forest ===")
    rf_model = FluPredictionModel(model_type='random_forest')
    rf_metrics = rf_model.train(df)
    
    print(f"Train - R²: {rf_metrics['train']['r2']:.4f}, MAE: {rf_metrics['train']['mae']:.2f}")
    print(f"Test  - R²: {rf_metrics['test']['r2']:.4f}, MAE: {rf_metrics['test']['mae']:.2f}")
    
    rf_model.save_model()
    
    # Entraîner Linear Regression
    print("\n=== Entraînement Régression Linéaire ===")
    lr_model = FluPredictionModel(model_type='linear_regression')
    lr_metrics = lr_model.train(df)
    
    print(f"Train - R²: {lr_metrics['train']['r2']:.4f}, MAE: {lr_metrics['train']['mae']:.2f}")
    print(f"Test  - R²: {lr_metrics['test']['r2']:.4f}, MAE: {lr_metrics['test']['mae']:.2f}")
    
    lr_model.save_model()
    
    # Test de prédiction
    print("\n=== Test de prédiction (4 prochaines semaines) ===")
    predictions = rf_model.predict_next_weeks(df, n_weeks=4)
    print(f"Prédictions générées: {len(predictions)} lignes")
    
    # Afficher avec valeurs dénormalisées
    if 'taux_urgences_raw' in predictions.columns:
        print("\nPremières prédictions (valeurs brutes dénormalisées):")
        print(predictions[['dept_code', 'year', 'week', 'taux_urgences_raw']].head(10))
    else:
        print(predictions[['dept_code', 'year', 'week', 'taux_urgences']].head(10))
    
    # Départements à risque
    risk_depts = rf_model.get_risk_departments(predictions, threshold_percentile=75)
    print(f"\nDépartements à risque (top 25%): {risk_depts[:10]}...")
    
    # Afficher statistiques des prédictions
    if 'taux_urgences_raw' in predictions.columns:
        print(f"\nStatistiques des prédictions (valeurs brutes):")
        print(f"  Min: {predictions['taux_urgences_raw'].min():.2f}")
        print(f"  Max: {predictions['taux_urgences_raw'].max():.2f}")
        print(f"  Moyenne: {predictions['taux_urgences_raw'].mean():.2f}")
        print(f"  Médiane: {predictions['taux_urgences_raw'].median():.2f}")
    
    return rf_model, lr_model


if __name__ == "__main__":
    train_and_save_models()
