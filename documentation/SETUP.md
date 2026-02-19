# 🏥 Dashboard Vaccination Grippe - Prédiction ML

## 📋 Description

Projet de **dashboard interactif** avec **machine learning** pour optimiser la stratégie vaccinale contre la grippe. Le système permet de :

- 📊 **Visualiser** les données historiques de grippe (incidence, urgences, hospitalisations)
- 🤖 **Prédire** les besoins en vaccination par département et tranche d'âge
- ⚠️ **Identifier** les départements et populations à risque
- 📈 **Analyser** les tendances temporelles et géographiques

### Problématique
**Optimisation de la stratégie vaccinale contre la grippe : prédiction des besoins et amélioration de l'accès aux soins.**

### Technologies
- **Backend** : Python, Flask, scikit-learn (Random Forest), pandas
- **Frontend** : React, TypeScript, Vite, Recharts
- **ML** : Régression avec Random Forest pour prédictions hebdomadaires

---

## 🚀 Installation et Démarrage Rapide

### Prérequis
- **Python 3.8+** (avec pip)
- **Node.js 16+** (avec npm)

### 1️⃣ Installation Backend (Python/Flask)

```powershell
# Aller dans le dossier backend
cd backend

# Créer un environnement virtuel
python -m venv venv

# Activer l'environnement (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Installer les dépendances
pip install -r requirements.txt
```

### 2️⃣ Installation Frontend (React/Vite)

```powershell
# Aller dans le dossier frontend
cd ..\frontend

# Installer les dépendances
npm install
```

---

## ▶️ Lancement de l'Application

### Terminal 1 : Backend API

```powershell
cd backend
.\venv\Scripts\Activate.ps1
python app.py
```

L'API sera accessible sur **http://localhost:5000**

### Terminal 2 : Frontend React

```powershell
cd frontend
npm run dev
```

Le dashboard sera accessible sur **http://localhost:5173**

---

## 🧠 Entraînement du Modèle ML

Le modèle se charge automatiquement au premier lancement de l'API. Pour ré-entraîner manuellement :

```powershell
cd backend
.\venv\Scripts\Activate.ps1
python models/flu_predictor.py
```

Cela va :
1. Charger et nettoyer les données brutes
2. Entraîner un modèle Random Forest
3. Sauvegarder le modèle dans `backend/models/saved_models/`
4. Afficher les métriques (R², MAE, MSE)

---

## 📊 Données Utilisées

Les données brutes sont dans le dossier `raw_data/`. Voir `README.md` pour les détails complets.

### Sources principales :
- **Sentinelles** : Incidence hebdomadaire de la grippe (France et régions)
- **ODiSSE SPF** : Passages aux urgences et hospitalisations par département
- **IQVIA** : Données de vaccination et couverture
- **INSEE** : Populations par département et âge
- **SPF** : Couvertures vaccinales historiques

---

## 🔌 API Endpoints

### Données historiques

| Endpoint | Description |
|----------|-------------|
| `GET /api/data/sentinelle/national` | Incidence grippe France (Sentinelles) |
| `GET /api/data/sentinelle/regions` | Incidence par région |
| `GET /api/data/urgences/departements` | Urgences par département |
| `GET /api/data/stats/departements` | Statistiques agrégées par département |
| `GET /api/data/stats/age-groups` | Statistiques par tranche d'âge |

### Prédictions ML

| Endpoint | Description |
|----------|-------------|
| `GET /api/predictions/next-weeks?n_weeks=4` | Prédictions pour les prochaines semaines |
| `GET /api/predictions/risk-departments?threshold=75` | Départements à risque |
| `GET /api/predictions/department/:code` | Prédictions pour un département |
| `GET /api/predictions/age-risk` | Analyse de risque par âge |
| `GET /api/predictions/model-info` | Informations sur le modèle |

### Exemples de requêtes

```bash
# Prédictions pour les 6 prochaines semaines
curl http://localhost:5000/api/predictions/next-weeks?n_weeks=6

# Départements à risque (top 25%)
curl http://localhost:5000/api/predictions/risk-departments?threshold=75

# Analyse de risque par tranche d'âge
curl http://localhost:5000/api/predictions/age-risk
```

---

## 🎯 Fonctionnalités du Dashboard

### 1. Graphique d'Incidence
- Affiche l'incidence hebdomadaire de la grippe en France
- Filtrable par année
- Données issues du réseau Sentinelles

### 2. Départements à Risque
- Identifie les départements avec prédictions élevées
- Top 15 départements classés par risque
- Personnalisation du nombre de semaines de prédiction

### 3. Analyse par Âge
- Taux d'urgences et hospitalisations par tranche d'âge
- Identification des groupes les plus vulnérables

### 4. Tableau Statistiques
- Données détaillées par département
- Fonction de recherche
- Taux moyens d'urgences et hospitalisations

---

## 🔧 Architecture du Projet

```
T-HAK-700-NCE_2/
├── backend/                    # API Python Flask
│   ├── app.py                  # Point d'entrée Flask
│   ├── requirements.txt        # Dépendances Python
│   ├── data_processing/        # Scripts de nettoyage données
│   │   └── data_loader.py      # Chargement et préparation datasets
│   ├── models/                 # Modèles ML
│   │   ├── flu_predictor.py    # Random Forest pour prédictions
│   │   └── saved_models/       # Modèles sauvegardés
│   └── routes/                 # Routes API
│       ├── data_routes.py      # Endpoints données historiques
│       └── prediction_routes.py # Endpoints prédictions ML
│
├── frontend/                   # Dashboard React
│   ├── src/
│   │   ├── App.tsx             # Composant principal
│   │   ├── components/         # Composants React
│   │   │   ├── IncidenceChart.tsx
│   │   │   ├── RiskDepartmentsChart.tsx
│   │   │   ├── AgeRiskChart.tsx
│   │   │   └── DepartmentStatsTable.tsx
│   │   └── services/
│   │       └── api.ts          # Requêtes API
│   └── package.json
│
└── raw_data/                   # Données brutes (CSV, Excel)
    ├── sentinelle.csv
    ├── sentinelle-region.csv
    ├── grippe-passages-aux-urgences-...csv
    └── ...
```

---

## 🧪 Modèle Machine Learning

### Algorithme : Random Forest Regressor

**Features utilisées :**
- Année et semaine épidémiologique
- Mois (dérivé)
- Indicateur hiver (booléen)
- Taux urgences semaines précédentes (lag-1, lag-2)
- Taux hospitalisations
- Taux SOS Médecins

**Target :** Taux de passages aux urgences pour grippe (pour 100k habitants)

### Métriques typiques (à vérifier après entraînement)
- **R²** : ~0.70-0.85 (capacité d'explication)
- **MAE** : ~5-15 (erreur moyenne absolue)

### Limites
- Modèle simple pour proof-of-concept
- Amélioration possible avec : XGBoost, LSTM, features météo, etc.

---

## 📝 TODO / Améliorations Futures

- [ ] Ajouter une carte interactive des départements (Leaflet/MapboxGL)
- [ ] Intégrer plus de features (météo, mobilité, vacances scolaires)
- [ ] Modèle plus sophistiqué (LSTM pour séries temporelles)
- [ ] Export PDF des prédictions
- [ ] Alertes automatiques départements à risque
- [ ] Tests unitaires backend/frontend
- [ ] Docker Compose pour déploiement facile

---

## 👥 Équipe & Licence

**Projet académique** - T-HAK-700-NCE_2

Données : Sources publiques (Sentinelles, SPF, IQVIA, INSEE)

---

## 🆘 Dépannage

### Erreur CORS
Si vous voyez des erreurs CORS dans la console :
- Vérifiez que le backend tourne sur port 5000
- Vérifiez `flask-cors` est installé

### Erreur chargement données
- Assurez-vous que le dossier `raw_data/` contient tous les fichiers CSV
- Vérifiez les chemins dans `data_loader.py`

### Modèle non trouvé
- Lancez `python models/flu_predictor.py` pour entraîner le modèle

---

**🎉 Bon développement !**
