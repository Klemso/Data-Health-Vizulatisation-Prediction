# 📊 Sources de Données - Dashboard Grippe

Ce document détaille toutes les sources de données utilisées par le système de prédiction et les graphiques du dashboard.

---

## 🎯 Vue d'ensemble

Le dashboard s'appuie sur **3 sources officielles principales** :

1. **Réseau Sentinelles** (surveillance épidémiologique)
2. **Santé publique France - ODiSSE SPF** (urgences hospitalières)
3. **INSEE** (données démographiques)

---

## 📈 1. Graphique "Incidence Grippe (France)"

### Source : Réseau Sentinelles
**Fichier** : `raw_data/sentinelle.csv`

**Organisme** : Réseau Sentinelles - INSERM / Sorbonne Université  
**URL** : https://www.sentiweb.fr/

**Description** :
- Surveillance hebdomadaire de la grippe en France
- Réseau de ~1,300 médecins généralistes volontaires
- Collecte des consultations pour syndromes grippaux (ILI - Influenza-Like Illness)

**Données collectées** :
```
- week (YYYYWW) : Année + numéro de semaine ISO
- inc100 : Incidence pour 100,000 habitants
- reg : Code région (0 = France entière)
```

**Période disponible** : 2018-2024 (290 semaines)

**Calcul affiché** :
```python
# Frontend : IncidenceChart.tsx
# Backend : /api/data/sentinelle/national
df[df['reg'] == 0]  # France entière uniquement
x_axis = 'week'
y_axis = 'inc100'  # Taux d'incidence pour 100k habitants
```

**Fiabilité** : ⭐⭐⭐⭐⭐
- Système de référence européen (European Influenza Surveillance Scheme)
- Méthodologie standardisée depuis 1984
- Données validées par des épidémiologistes

---

## 🏥 2. Graphique "Départements à Risque" (Prédictions ML)

### Sources combinées :

#### A) ODiSSE SPF - Passages aux urgences
**Fichier** : `raw_data/grippe-passages-aux-urgences-et-actes-sos-medecins-departement.csv`

**Organisme** : Santé publique France (SPF)  
**Système** : ODiSSE (Organisation de la surveillance coordonnée des urgences)

**Description** :
- Données quotidiennes des services d'urgences hospitaliers
- Passages aux urgences avec diagnostic grippe/syndrome grippal
- Couverture : ~650 services d'urgences en France

**Données collectées** :
```
- date_debut : Date de début de semaine
- Département Code : Code INSEE du département (01-95)
- Département : Nom du département
- Classe d'âge : 0-4, 5-14, 15-44, 45-64, 65+, Tous
- Taux de passages aux urgences pour grippe : pour 100k habitants
- Taux d'hospitalisations après passages : % hospitalisés après urgences
- Taux d'actes SOS médecins : consultations SOS médecins
```

**Période utilisée** : 2023-2024 uniquement (post-COVID)
- **Avant filtrage** : 157,040 lignes (2020-2024)
- **Après filtrage** : 75,400 lignes (2023-2024)

#### B) Features engineering pour ML

Le modèle Random Forest utilise **8 features** :

```python
# backend/data_processing/data_loader.py - prepare_ml_dataset()

Features temporelles :
- year : Année
- week : Numéro de semaine ISO (1-52)
- month : Mois calculé depuis la semaine
- is_winter : 1 si mois dans [11,12,1,2,3], sinon 0

Features épidémiologiques (normalisées z-score) :
- taux_urgences_lag1 : Taux urgences semaine précédente
- taux_urgences_lag2 : Taux urgences 2 semaines avant
- taux_hospit : Taux d'hospitalisation actuel
- taux_sos : Taux SOS médecins (proxy incidence nationale)
```

### Normalisation Z-Score

Pour chaque département, les valeurs sont normalisées :
```python
z_score = (valeur - moyenne_dept) / écart_type_dept
```

**Pourquoi ?**
- Les départements ont des populations différentes (Paris : 2M vs Lozère : 77k)
- Évite que les grands départements dominent le modèle
- Permet de comparer les tendances relatives, pas les valeurs absolues

**Dénormalisation pour affichage** :
```python
valeur_réelle = z_score × écart_type_dept + moyenne_dept
```

### Algorithme de prédiction

**Modèle** : Random Forest Regressor
- **n_estimators** : 100 arbres de décision
- **max_depth** : 10 niveaux maximum par arbre
- **random_state** : 42 (reproductibilité)

**Performance** :
- **R² (test)** : 0.89 → Le modèle explique 89% de la variance
- **MAE** : 0.15 (sur z-scores normalisés)
- **Données d'entraînement** : 14,872 lignes (après nettoyage)

**Prédiction itérative** :
```python
# Pour chaque département, pour les 4 prochaines semaines :
for semaine in [1, 2, 3, 4]:
    # Utiliser les prédictions précédentes comme lag features
    prediction[semaine] = model.predict([
        year, week, month, is_winter,
        prediction[semaine-1],  # lag1
        prediction[semaine-2],  # lag2
        taux_hospit_actuel,
        taux_sos_actuel
    ])
```

**Identification des départements à risque** :
- Calcul de la moyenne des prédictions sur les N prochaines semaines
- Seuil au 75ème percentile (top 25% des départements)
- Tri décroissant par taux moyen prédit

**Fiabilité** : ⭐⭐⭐⭐
- Basé sur données officielles validées
- Performances ML solides (R²=0.89)
- ⚠️ Limitation : Seulement 2 ans de données post-COVID

---

## 👥 3. Graphique "Risque par Tranche d'Âge"

### Source : ODiSSE SPF (même que Départements à Risque)
**Fichier** : `raw_data/grippe-passages-aux-urgences-et-actes-sos-medecins-departement.csv`

**Calcul statistique** :
```python
# Backend : /api/predictions/age-risk
# Agrégation par classe d'âge (tous départements confondus)

df.groupby('Classe d\'âge').agg({
    'Taux de passages aux urgences pour grippe': 'mean',
    'Taux d\'hospitalisations après passages': 'mean'
})
```

**Classes d'âge disponibles** :
- 0-4 ans (nourrissons/jeunes enfants)
- 5-14 ans (enfants/adolescents)
- 15-44 ans (jeunes adultes)
- 45-64 ans (adultes)
- 65 ans et plus (seniors)
- Tous âges (moyenne globale)

**Période** : 2023-2024 (post-COVID)

**Fiabilité** : ⭐⭐⭐⭐⭐
- Agrégation statistique simple (moyenne)
- Pas de prédiction ML (donc pas d'incertitude de modèle)
- Basé sur données exhaustives des urgences

---

## 📋 4. Tableau "Statistiques par Département"

### Source : ODiSSE SPF
**Fichier** : `raw_data/grippe-passages-aux-urgences-et-actes-sos-medecins-departement.csv`

**Calcul** :
```python
# Backend : /api/data/stats/departements
# Agrégation par département (moyenne sur toutes les semaines et âges)

df.groupby(['Département Code', 'Département']).agg({
    'Taux de passages aux urgences pour grippe': lambda x: x.dropna().mean(),
    'Taux d\'hospitalisations après passages': lambda x: x.dropna().mean()
})
```

**Gestion des valeurs manquantes** :
- `dropna()` : Ignore les NaN lors du calcul de moyenne
- Si aucune donnée : affiche 0.00

**Période** : 2023-2024 (104 départements)

**Fiabilité** : ⭐⭐⭐⭐⭐
- Statistiques descriptives simples
- Données brutes sans transformation

---

## 🗂️ Autres fichiers disponibles (non utilisés actuellement)

### Vaccination
- `couverture-*.csv` : Taux de couverture vaccinale grippe par campagne
- `doses-actes-*.csv` : Nombre de doses administrées
- `santefr-lieux-vaccination-grippe-pharmacie.csv` : Pharmacies vaccinatrices

### Démographie
- `estim-pop-dep-sexe-gca-1975-2025.xlsx` : Estimations de population INSEE
- `TICM_TE1.xlsx` : Taux d'accès internet (indicateur socio-économique)

### Services de santé
- `les-service-de-sante-par-commune-ou-par-arrondissement-base-permanente-des-equip.csv` : Géolocalisation des établissements

**Ces données pourraient être intégrées pour** :
- Corrélation vaccination ↔ incidence
- Segmentation par âge/genre
- Analyse géographique fine (communes)
- Facteurs socio-économiques

---

## 🔍 Validation des données

### Nettoyage appliqué :

1. **Filtrage temporel** :
   ```python
   urgences = urgences[urgences['year'] >= 2023]
   ```
   ➡️ Exclut les années COVID (2020-2022) qui faussent les prédictions

2. **Gestion des valeurs manquantes** :
   ```python
   df['taux_urgences'] = df['taux_urgences'].fillna(0)
   df['taux_sos'] = df['taux_sos'].fillna(df['taux_sos'].mean())
   ```

3. **Normalisation par département** :
   ```python
   # Z-score pour chaque département indépendamment
   z = (valeur - mean_dept) / std_dept
   ```

4. **Suppression des lignes incomplètes** :
   ```python
   df.dropna(subset=['taux_urgences_lag1', 'taux_urgences_lag2'])
   ```
   ➡️ Retire les 2 premières semaines de chaque département (pas de lag)

### Résumé du pipeline :

```
┌─────────────────────┐
│  Données brutes     │
│  (CSV Sentinelles,  │
│   ODiSSE SPF)       │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Filtrage COVID     │
│  (>= 2023)          │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Feature engineering│
│  (lag, saison)      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Normalisation      │
│  z-score/dept       │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Random Forest      │
│  (entraînement)     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Prédictions        │
│  (4 semaines)       │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Dénormalisation    │
│  (affichage)        │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  API REST           │
│  (JSON)             │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Dashboard React    │
│  (visualisation)    │
└─────────────────────┘
```

---

## 📊 Métriques de qualité

| Source | Couverture | Fréquence | Délai publication | Fiabilité |
|--------|-----------|-----------|------------------|-----------|
| **Sentinelles** | France entière | Hebdomadaire | ~1 semaine | ⭐⭐⭐⭐⭐ |
| **ODiSSE SPF** | 104 départements | Quotidienne | ~3 jours | ⭐⭐⭐⭐⭐ |
| **Prédictions ML** | 104 départements | 4 semaines | Temps réel | ⭐⭐⭐⭐ |

---

## 🎓 Références académiques

1. **Réseau Sentinelles** :
   - Flahault A, et al. (2006). "Sentiweb: French communicable disease surveillance on the Web."
   - https://www.sentiweb.fr/france/fr/?page=methodes

2. **ODiSSE SPF** :
   - Santé publique France. "Surveillance syndromique SurSaUD®."
   - https://www.santepubliquefrance.fr/surveillance-syndromique-sursaud-R

3. **Random Forest** :
   - Breiman, L. (2001). "Random forests." Machine learning, 45(1), 5-32.

---

## 💡 Améliorations futures possibles

1. **Données supplémentaires** :
   - Météo (température, humidité) ➡️ corrélation forte avec grippe
   - Mobilité (Google Mobility, transports) ➡️ propagation virale
   - Vaccination en temps réel ➡️ impact sur l'incidence

2. **Modèles avancés** :
   - LSTM/GRU pour séries temporelles
   - Prophet (Facebook) pour saisonnalité
   - Ensemble methods (RF + XGBoost + LSTM)

3. **Validation externe** :
   - Comparaison avec bulletins SPF officiels
   - Backtesting sur saisons précédentes
   - Cross-validation géographique

---

📅 **Dernière mise à jour** : 21 octobre 2025  
🔗 **Code source** : `backend/data_processing/data_loader.py`, `backend/models/flu_predictor.py`
