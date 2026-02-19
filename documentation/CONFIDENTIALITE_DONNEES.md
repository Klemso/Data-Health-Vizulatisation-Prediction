# 🔒 Confidentialité et Protection des Données

## Vue d'ensemble

Le projet **Dashboard Vaccination Grippe** respecte strictement les réglementations européennes et françaises en matière de protection des données personnelles, notamment le **RGPD (Règlement Général sur la Protection des Données)** et la **Loi Informatique et Libertés**.

---

## 📊 Nature des Données Utilisées

### Données Publiques Agrégées Uniquement

**Toutes les données utilisées dans ce projet sont :**

✅ **Publiques** : Issues d'organismes officiels (Santé publique France, INSEE, Sentinelles)  
✅ **Agrégées** : Statistiques au niveau départemental ou régional  
✅ **Anonymisées** : Aucune donnée individuelle ou identifiable  
✅ **Non-sensibles** : Pas d'informations médicales personnelles  

### Sources de Données

| Source | Type de données | Niveau d'agrégation | Publique |
|--------|----------------|---------------------|----------|
| **Réseau Sentinelles** | Incidence grippe hebdomadaire | National / Régional | ✅ Oui |
| **ODiSSE SPF** | Passages aux urgences | Départemental | ✅ Oui |
| **IQVIA** | Actes de vaccination | Régional | ✅ Oui |
| **INSEE** | Population par département | Départemental | ✅ Oui |

**Aucune de ces sources ne contient :**
- ❌ Noms ou prénoms
- ❌ Numéros de sécurité sociale
- ❌ Adresses personnelles
- ❌ Dossiers médicaux individuels
- ❌ Données de santé identifiables

---

## 🛡️ Conformité RGPD

### Principes Appliqués

#### 1. **Minimisation des Données**
Seules les données strictement nécessaires à l'analyse épidémiologique sont collectées :
- Codes géographiques (départements)
- Taux d'incidence agrégés
- Classes d'âge larges (0-4, 5-14, 15-44, 45-64, 65+)

**Nous ne collectons PAS :**
- Données individuelles
- Informations permettant une ré-identification
- Données non pertinentes pour l'objectif

#### 2. **Finalité Déterminée**
Les données sont utilisées **uniquement** pour :
- ✅ Analyse épidémiologique de la grippe
- ✅ Prédiction des besoins en vaccination
- ✅ Aide à la décision pour la santé publique

**Les données ne sont PAS utilisées pour :**
- ❌ Profilage commercial
- ❌ Publicité ciblée
- ❌ Revente à des tiers

#### 3. **Durée de Conservation**
```
Données brutes : Conservation locale uniquement
Modèles ML : Sauvegarde des modèles entraînés (sans données personnelles)
Prédictions : Calcul à la demande, pas de stockage permanent
```

#### 4. **Transparence**
Toutes les sources de données sont documentées :
- 📄 `SOURCES_DONNEES.md` : Détail complet des sources
- 📄 `DONNEES_BRUTES.md` : Description des fichiers bruts
- 📄 Code source ouvert pour audit

---

## 🔐 Sécurité Technique

### Mesures de Protection

#### 1. **Stockage Local Sécurisé**
```
raw_data/           # Données brutes en lecture seule
├── *.csv           # Fichiers CSV publics
└── *.xlsx          # Fichiers Excel publics

❌ Pas de base de données externe
❌ Pas de cloud non sécurisé
❌ Pas de transmission de données personnelles
```

#### 2. **API REST Sans Stockage**
```python
# Les endpoints API ne stockent AUCUNE donnée utilisateur
@app.route('/api/predictions')
def predictions():
    # Calcul à la volée
    # Pas de logs d'utilisateurs
    # Pas de cookies de tracking
    return jsonify(results)
```

#### 3. **Pas de Traçage Utilisateur**
- ❌ Pas de cookies de suivi
- ❌ Pas de Google Analytics
- ❌ Pas de collecte d'adresses IP
- ❌ Pas de logs utilisateurs

---

## 📜 Droits des Citoyens

### Application du RGPD

Bien que nous n'utilisions **aucune donnée personnelle**, nous respectons les principes suivants :

#### Droit d'Accès
Les citoyens peuvent consulter les données sources publiques :
- https://www.sentiweb.fr
- https://odisse.santepubliquefrance.fr
- https://www.data.gouv.fr

#### Droit de Rectification
Les données provenant d'organismes officiels :
- Contactez directement les organismes sources
- Nous ne modifions pas les données brutes

#### Droit d'Opposition
Les données sont publiques et agrégées :
- Aucune donnée individuelle à opposer
- Les statistiques sont anonymes par nature

#### Droit à l'Oubli
Non applicable :
- Aucune donnée personnelle stockée
- Données publiques et historiques nécessaires pour la santé publique

---

## 🏛️ Conformité Légale

### Cadre Réglementaire Français

#### 1. **Loi Informatique et Libertés (1978, modifiée 2018)**
✅ Conforme : Pas de traitement de données personnelles

#### 2. **Code de la Santé Publique**
✅ Conforme : Utilisation de données épidémiologiques publiques à des fins de santé publique

#### 3. **RGPD (Règlement UE 2016/679)**
✅ Conforme : 
- Article 6.1.e : Traitement nécessaire à l'intérêt public (santé publique)
- Article 9.2.i : Traitement à des fins de santé publique
- Article 89 : Traitement à des fins statistiques et de recherche

---

## 🔬 Anonymisation et Agrégation

### Méthodes Appliquées

#### 1. **Agrégation Géographique**
```
Niveau individuel : ❌ Jamais collecté
Niveau commune : ❌ Non utilisé (trop précis)
Niveau département : ✅ Utilisé (104 départements)
Niveau région : ✅ Utilisé (13 régions)
Niveau national : ✅ Utilisé (France entière)
```

**Exemple** :
```python
# Au lieu de :
# "Jean Dupont, 45 ans, vacciné le 15/10/2024 à la pharmacie X"

# Nous utilisons :
# "Département 75 : 45-64 ans, taux de vaccination : 52%"
```

#### 2. **Agrégation Temporelle**
- Pas de dates individuelles
- Semaines épidémiologiques uniquement (ex: 2024-S42)
- Saisons (ex: 2023-2024)

#### 3. **Classes d'Âge Larges**
```
Au lieu de : "45 ans"
Nous utilisons : "45-64 ans" (tranche de 20 ans)
```

**Impossible de ré-identifier** un individu avec ces classes.

---

## 🔍 Audit et Transparence

### Code Source Ouvert
```bash
# Tout le code est auditable :
git clone https://github.com/EpitechMscProPromo2027/T-HAK-700-NCE_2
cd backend/data_processing
cat data_loader.py  # Voir les traitements appliqués
```

### Documentation Complète
- 📄 Pipeline de traitement documenté
- 📄 Transformations expliquées
- 📄 Sources citées avec URLs

### Reproductibilité
```bash
# N'importe qui peut reproduire l'analyse :
python models/flu_predictor.py
# Résultats identiques garantis (random_state=42)
```

---

## ⚖️ Responsabilités

### Organisme Responsable du Traitement
**Équipe projet** : Étudiants Epitech MSc Pro 2027  
**Cadre** : Projet académique - Hackathon T-HAK-700-NCE_2  
**Contact** : [À compléter si nécessaire]

### Responsable de la Protection des Données
Pour un déploiement en production :
- Désigner un DPO (Data Protection Officer)
- Enregistrer le traitement auprès de la CNIL (si applicable)
- Effectuer une DPIA (Data Protection Impact Assessment)

**Note** : En l'état actuel (prototype académique avec données publiques uniquement), ces obligations ne s'appliquent pas.

---

## 📞 Contact et Signalement

### Déclaration d'Incident
En cas de problème de confidentialité (bien qu'aucune donnée personnelle ne soit traitée) :

1. **Contacter l'équipe projet** : [À compléter]
2. **Signaler à la CNIL** : https://www.cnil.fr/fr/plaintes

### Questions sur la Protection des Données
Pour toute question concernant l'utilisation des données :
- 📧 Consulter la documentation : `documentation/`
- 🌐 Vérifier les sources officielles : `SOURCES_DONNEES.md`

---

## ✅ Certification de Conformité

### Déclaration

**Nous certifions que :**

1. ✅ **Aucune donnée personnelle** n'est collectée, stockée ou traitée
2. ✅ **Toutes les données** proviennent de sources publiques officielles
3. ✅ **Les données sont agrégées** au niveau départemental minimum
4. ✅ **Aucun risque de ré-identification** d'individus
5. ✅ **Finalité unique** : Santé publique et prévention
6. ✅ **Transparence totale** : Code et sources documentés
7. ✅ **Pas de commercialisation** des données ou prédictions

---

## 🔄 Mises à Jour de la Politique

**Version** : 1.0  
**Date** : 21 octobre 2025  
**Dernière révision** : 21 octobre 2025

En cas de modification de cette politique, une nouvelle version sera publiée avec :
- Date de mise à jour
- Liste des changements
- Justification des modifications

---

## 📚 Références Légales

- **RGPD** : https://www.cnil.fr/fr/reglement-europeen-protection-donnees
- **Loi Informatique et Libertés** : https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000886460/
- **Code de la Santé Publique** : https://www.legifrance.gouv.fr/codes/id/LEGITEXT000006072665/
- **Open Data Santé** : https://www.data.gouv.fr/fr/organizations/sante-publique-france/

---

**🔐 En résumé** : Ce projet respecte scrupuleusement la vie privée car il n'utilise **aucune donnée personnelle**. Toutes les données sont publiques, agrégées et anonymes.
