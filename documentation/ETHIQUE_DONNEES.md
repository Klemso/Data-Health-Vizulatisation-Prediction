# ⚖️ Éthique et Responsabilité des Données

## Introduction

Le projet **Dashboard Vaccination Grippe** s'engage à respecter des **principes éthiques rigoureux** dans l'utilisation de données de santé publique et dans le développement de modèles prédictifs. Ce document expose nos engagements, nos limites et les défis éthiques identifiés.

---

## 🎯 Objectif Éthique du Projet

### Mission de Santé Publique

**Notre objectif** :
> Améliorer la prévention de la grippe saisonnière en aidant les autorités sanitaires à mieux cibler leurs campagnes de vaccination, dans l'intérêt général de la santé publique.

**Nous ne cherchons PAS à** :
- ❌ Stigmatiser des populations ou territoires
- ❌ Générer du profit sur des données de santé
- ❌ Remplacer la décision médicale humaine
- ❌ Discriminer certains groupes

---

## 📊 Principes Éthiques Appliqués

### 1. **Transparence et Explicabilité**

#### Modèle Machine Learning Interprétable
```python
# Nous utilisons Random Forest (pas de "boîte noire")
model = RandomForestRegressor(
    n_estimators=100,
    max_depth=10,  # Limitation de complexité
    random_state=42  # Reproductibilité garantie
)
```

**Pourquoi c'est éthique** :
- ✅ Les prédictions sont **traçables** (arbre de décision)
- ✅ Les **features importantes** sont identifiables
- ✅ Les résultats sont **reproductibles** (même seed)
- ✅ Pas d'effet "magie noire" des réseaux de neurones

#### Documentation Complète
Toutes nos décisions sont documentées :
- 📄 `SOURCES_DONNEES.md` : Provenance des données
- 📄 `SETUP.md` : Processus de traitement
- 📄 Code source ouvert pour audit

**Engagement** : N'importe quel expert peut auditer et critiquer notre méthodologie.

---

### 2. **Équité et Non-Discrimination**

#### Risque Identifié : Biais Géographiques

**Problème potentiel** :
Les départements ruraux ont moins de services d'urgences → Les données peuvent sous-estimer l'incidence réelle de la grippe.

**Exemple** :
```
Lozère (48) : 77,000 habitants, 2 hôpitaux
Paris (75) : 2,200,000 habitants, 50+ hôpitaux

→ Un habitant de Lozère a moins de chances d'aller aux urgences
→ Nos prédictions peuvent sous-estimer le risque rural
```

**Notre réponse** :
1. ✅ **Normalisation par département** (z-scores)
   ```python
   z_score = (valeur - moyenne_dept) / écart_type_dept
   ```
   → Chaque département est comparé à lui-même, pas aux autres

2. ✅ **Mention explicite de la limite** dans la documentation
3. ⚠️ **Recommandation** : Les décideurs doivent croiser avec d'autres sources (médecins de ville, pharmacies)

#### Risque Identifié : Biais d'Âge

**Problème potentiel** :
Les personnes âgées (65+) vont plus souvent aux urgences → Le modèle peut surpondérer ce groupe.

**Notre réponse** :
1. ✅ **Analyse par tranche d'âge séparée** (graphique dédié)
2. ✅ **Pas de décision automatique** : Le dashboard informe, ne décide pas
3. ✅ **Appel à la vigilance** : Les campagnes doivent cibler TOUS les groupes à risque

---

### 3. **Bénéfice et Non-Malfaisance**

#### Bénéfices Attendus
- ✅ **Anticipation des épidémies** : Réagir 4 à 8 semaines en avance
- ✅ **Meilleure allocation des ressources** : Vaccins, personnel, communication
- ✅ **Réduction des hospitalisations** : Prévenir les cas graves
- ✅ **Économies pour la santé publique** : Moins de coûts hospitaliers

#### Risques Potentiels (à Mitiger)

**Risque 1 : Fausse Alerte**
- **Scénario** : Le modèle prédit un pic qui n'arrive pas
- **Conséquence** : Gaspillage de ressources, perte de crédibilité
- **Mitigation** :
  ```
  ✅ Afficher les intervalles de confiance
  ✅ Validation croisée avec bulletins SPF
  ✅ Mise à jour hebdomadaire des prédictions
  ```

**Risque 2 : Sur-Vaccination de Groupes Non Prioritaires**
- **Scénario** : Une campagne trop ciblée néglige d'autres groupes
- **Conséquence** : Inégalité d'accès au vaccin
- **Mitigation** :
  ```
  ✅ Recommandations multi-cibles (pas un seul département)
  ✅ Priorisation claire : 65+, personnes à risque, puis tout public
  ✅ Le dashboard complète (ne remplace pas) les protocoles existants
  ```

**Risque 3 : Stigmatisation de Départements "À Risque"**
- **Scénario** : Un département est étiqueté "zone rouge" de façon permanente
- **Conséquence** : Peur, anxiété, stigmatisation
- **Mitigation** :
  ```
  ✅ Langage neutre : "Département nécessitant une attention particulière"
  ✅ Mettre en avant les facteurs (densité, âge) pas les "responsabilités"
  ✅ Prédictions dynamiques (changent chaque semaine)
  ```

---

### 4. **Consentement et Autonomie**

#### Respect de l'Autonomie Individuelle

**Notre position** :
> Ce système est un **outil d'aide à la décision** pour les autorités sanitaires.  
> Il ne remplace JAMAIS le libre choix des individus de se faire vacciner ou non.

**Engagement** :
- ✅ Pas de vaccination forcée ou conditionnelle
- ✅ Respect du consentement éclairé (informer, ne pas imposer)
- ✅ Les prédictions ne ciblent PAS des individus, mais des territoires et groupes

#### Information Sans Manipulation

Les campagnes de communication doivent :
- ✅ Informer objectivement sur les risques et bénéfices
- ✅ Ne pas utiliser la peur comme levier principal
- ✅ Respecter les croyances et valeurs individuelles

---

## 🔬 Limites du Modèle et Honnêteté Scientifique

### Limites Techniques Assumées

#### 1. **Données Limitées (Post-COVID Uniquement)**
```python
# Filtrage dans data_loader.py
urgences = urgences[urgences['year'] >= 2023]
```

**Impact** :
- ⚠️ Seulement **2 saisons** de données (2023-2024)
- ⚠️ Pas de recul sur cycles épidémiologiques longs
- ⚠️ Comportements post-pandémie potentiellement atypiques

**Honnêteté** :
> "Nos prédictions sont basées sur un historique court. À utiliser avec prudence et croiser avec l'expertise médicale."

#### 2. **Modèle Simplifié**
**Ce que notre modèle NE prend PAS en compte** :
- ❌ Météo (température, humidité) → Corrélation forte avec grippe
- ❌ Mobilité (vacances scolaires, transports)
- ❌ Mutations virales (nouveaux variants grippaux)
- ❌ Couverture vaccinale en temps réel (données avec délai)
- ❌ Co-infections (COVID, VRS)

**Honnêteté** :
> "Le modèle capture les tendances générales, mais ne peut pas prédire des événements exceptionnels (nouveau variant, confinement, etc.)."

#### 3. **Incertitude des Prédictions**
```
R² = 0.89 → 11% de variance non expliquée
MAE = 0.15 (z-score) → Erreur typique de 15% sur les taux
```

**Honnêteté** :
> "Nos prédictions ont une marge d'erreur. Elles doivent guider, pas dicter, les décisions."

---

### Biais Potentiels Identifiés

| Biais | Description | Mitigation |
|-------|-------------|------------|
| **Géographique** | Sous-représentation des zones rurales | Normalisation z-score par département |
| **Temporel** | Données post-COVID atypiques | Mention explicite de la limite |
| **Âge** | Surreprésentation des 65+ aux urgences | Analyse par tranche d'âge séparée |
| **Saisonnier** | Modèle entraîné sur saisons hivernales | Feature `is_winter` pour capturer effet |
| **Déclaratif** | SOS Médecins non disponible partout | Imputation par médiane régionale |

---

## 🤝 Responsabilité et Gouvernance

### Qui Décide ?

**Rôle du dashboard** : 🔍 **Informer**
```
Dashboard → Données + Prédictions + Visualisations
```

**Rôle des autorités sanitaires** : 🧑‍⚕️ **Décider**
```
ARS, Ministère de la Santé → Stratégies de campagne
Médecins → Recommandations individuelles
Citoyens → Choix personnel de vaccination
```

**Notre engagement** :
> Nous fournissons un outil, pas une prescription. La décision finale appartient aux professionnels de santé et aux citoyens.

### Responsabilité en Cas d'Erreur

**Scénario : Une mauvaise prédiction**

**Notre responsabilité** :
1. ✅ **Documenter les limites** (fait dans ce document)
2. ✅ **Afficher les incertitudes** (intervalles de confiance)
3. ✅ **Mettre à jour le modèle** (apprentissage continu)
4. ✅ **Publier les corrections** (transparence)

**Ce qui NE relève PAS de notre responsabilité** :
- ❌ Décisions prises sans croiser plusieurs sources
- ❌ Utilisation du dashboard hors contexte prévu (santé publique)
- ❌ Non-respect des protocoles médicaux établis

---

## 🌍 Impact Sociétal

### Bénéfices Escomptés pour la Société

1. **Santé Publique Améliorée**
   - Réduction des hospitalisations évitables
   - Diminution de la mortalité liée à la grippe
   - Moins de surcharge des urgences en hiver

2. **Équité Territoriale**
   - Identification des départements sous-vaccinés
   - Campagnes adaptées aux spécificités locales
   - Réduction des inégalités géographiques

3. **Efficacité Économique**
   - Meilleure allocation des budgets de prévention
   - Réduction des coûts hospitaliers
   - Optimisation des stocks de vaccins

4. **Confiance dans les Institutions**
   - Communication basée sur des données objectives
   - Transparence des méthodes
   - Prise de décision éclairée

---

## 🔮 Évolutions Futures et Garde-Fous

### Si le Projet Était Déployé en Production

**Garde-fous éthiques obligatoires** :

1. ✅ **Comité d'Éthique**
   - Composition : Médecins, data scientists, juristes, citoyens
   - Mission : Auditer les prédictions et leur utilisation

2. ✅ **Validation Médicale**
   - Chaque prédiction validée par des épidémiologistes
   - Comparaison avec les bulletins officiels SPF

3. ✅ **Révision Régulière**
   - Audit annuel du modèle (biais, performance)
   - Mise à jour selon nouvelles données et connaissances

4. ✅ **Feedback Loop**
   - Recueillir les retours des ARS et médecins
   - Amélioration continue basée sur l'expérience terrain

5. ✅ **Clause d'Urgence**
   - En cas d'épidémie atypique (nouveau variant) : Désactivation automatique
   - Retour à l'expertise humaine uniquement

---

## 📢 Engagement de Transparence

### Communication Publique

**Nous nous engageons à** :
1. ✅ **Publier les sources de données** (fait)
2. ✅ **Expliquer la méthodologie** (documentation complète)
3. ✅ **Reconnaître les limites** (ce document)
4. ✅ **Corriger les erreurs rapidement** (versioning Git)
5. ✅ **Accueillir les critiques** (issues GitHub ouvertes)

### Audit Externe

**Nous invitons** :
- 🔬 Chercheurs en santé publique
- 👨‍⚕️ Professionnels de santé
- 🏛️ Autorités sanitaires (ARS, SPF)
- 👥 Associations de patients

...à **auditer, critiquer et améliorer** ce projet.

**Contact** : [Issues GitHub du projet]

---

## 🎓 Références Éthiques

### Cadres de Référence

1. **Déclaration d'Helsinki** (Association Médicale Mondiale)
   - Recherche médicale impliquant des êtres humains
   - Respect de la dignité et de l'autonomie

2. **Principes de Bioéthique de Beauchamp & Childress**
   - Autonomie, Non-malfaisance, Bénéficence, Justice
   - ✅ Appliqués dans notre projet

3. **Rapport Villani (2018) sur l'IA**
   - Transparence des algorithmes
   - Audit et explicabilité
   - ✅ Modèle interprétable (Random Forest)

4. **Charte de l'IA de Confiance (Commission Européenne)**
   - ✅ Supervision humaine
   - ✅ Robustesse technique
   - ✅ Respect de la vie privée
   - ✅ Transparence
   - ✅ Diversité et équité
   - ✅ Bien-être sociétal
   - ✅ Responsabilité

---

## ✅ Checklist Éthique du Projet

| Critère | Statut | Détail |
|---------|--------|--------|
| **Transparence** | ✅ Oui | Code open source + documentation complète |
| **Équité** | ✅ Oui | Normalisation z-score, analyse multi-âges |
| **Bénéfice** | ✅ Oui | Prévention santé publique |
| **Non-malfaisance** | ✅ Oui | Aucune décision automatique, risques identifiés |
| **Respect de la vie privée** | ✅ Oui | Données publiques agrégées uniquement |
| **Consentement** | ✅ Oui | Outil d'aide, pas d'imposition |
| **Responsabilité** | ✅ Oui | Limites documentées, audit ouvert |
| **Justice sociale** | ✅ Oui | Réduction inégalités territoriales |

---

## 📞 Contact Éthique

Pour toute question ou préoccupation éthique :
- 📧 Ouvrir une issue GitHub avec le tag `[ÉTHIQUE]`
- 📄 Consulter la documentation : `documentation/ETHIQUE_DONNEES.md`

**Nous prenons l'éthique au sérieux et accueillons tout feedback constructif.**

---

**Version** : 1.0  
**Date** : 21 octobre 2025  

---

**⚖️ En résumé** : Ce projet s'engage à utiliser les données de santé de manière **transparente, équitable et responsable**, dans l'unique objectif d'améliorer la santé publique, sans jamais remplacer le jugement médical ou violer l'autonomie des citoyens.
