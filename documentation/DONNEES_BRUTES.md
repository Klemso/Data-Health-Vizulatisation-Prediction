# README — Documentation des données brutes (à partager)

Ce document décrit **les jeux de données bruts** utilisés. Objectif : **onboarding rapide** et transmission aux coéquipiers. Il précise **la source, le contenu, la signification des colonnes, les unités, la couverture temporelle/géo, les parti- **Format :** Excel `.xlsx`, possiblement **large** selon les indicateurs ; prévoir un passage en **long** pour les analyses multi-variables.
- **Remarque d'import :** Normaliser les libellés d'âges pour faciliter les jointures avec d'autres sources (ODiSSE, IQVIA, INSEE population).

---

## Clés transverses & stratégie de jointure (guides)s de formatage et les clés de jointure**.  
_Aucun traitement/pipeline ici — uniquement la description des données._

---

## 1) `sentinelle.csv` — Réseau Sentinelles (Sentiweb) — France (Indicateur 25)

- **Source :** https://www.sentiweb.fr/france/fr/?page=table&maladie=25  
- **Description :** Surveillance hebdomadaire de la grippe (indicateur **25** = syndrome grippal). L’exemple fourni est au niveau national (`geo_insee = "FR"`).
- **Couverture temporelle :** Semaine ISO au format `YYYYWW` (ex. `202016`), hebdomadaire.
- **Géographie :** `geo_insee` (ex. `"FR"` pour France entière ; d’autres niveaux peuvent exister selon l’export).
- **Unités :**
  - `inc` = **cas incidents** estimés (volume)
  - `inc100` = **incidence pour 100 000 habitants**
  - suffixes `_up` / `_low` = **bornes supérieures/inférieures** (IC) en volume et pour 100k
- **Schéma (colonnes) :**
  - `week` *(int/str)* — semaine épidémiologique `YYYYWW`
  - `geo_insee` *(str)* — code INSEE géographique
  - `indicator` *(int)* — fixé à `25`
  - `inc` *(int)* — cas incidents
  - `inc100` *(int/float)* — incidence pour 100k
  - `inc_up`, `inc_low` *(int)* — bornes (cas)
  - `inc100_up`, `inc100_low` *(int/float)* — bornes pour 100k
- **Exemple :** `202016,"FR",25,41726,63,44257,39195,67,60`
- **Format :** CSV, séparateur **`,`**, décimales avec **`.`**.

---

## 1bis) `sentinelle-region.csv` — Réseau Sentinelles (Sentiweb) — par Région (Indicateur 25)

- **Source :** https://www.sentiweb.fr/france/fr/?page=table&maladie=25  
- **Description :** Surveillance hebdomadaire de la grippe (indicateur **25** = syndrome grippal), déclinaison **régionale**. Même structure que `sentinelle.csv` mais avec `geo_insee` contenant les **codes région INSEE** (ex. `11`, `44`, `75`, `84`, etc.) au lieu de `"FR"`.
- **Couverture temporelle :** Semaine ISO au format `YYYYWW` (ex. `202016`), hebdomadaire.
- **Géographie :** `geo_insee` = **code région INSEE** (numérique, ex. `44` pour Pays de la Loire, `11` pour Île-de-France). Permet une granularité par région.
- **Unités :**
  - `inc` = **cas incidents** estimés (volume)
  - `inc100` = **incidence pour 100 000 habitants**
  - suffixes `_up` / `_low` = **bornes supérieures/inférieures** (IC) en volume et pour 100k
- **Schéma (colonnes) :**
  - `week` *(int/str)* — semaine épidémiologique `YYYYWW`
  - `geo_insee` *(int/str)* — code région INSEE
  - `indicator` *(int)* — fixé à `25`
  - `inc` *(int)* — cas incidents
  - `inc100` *(int/float)* — incidence pour 100k
  - `inc_up`, `inc_low` *(int)* — bornes (cas)
  - `inc100_up`, `inc100_low` *(int/float)* — bornes pour 100k
- **Exemple :** `202016,44,25,4318,76,5147,3489,91,62`
- **Format :** CSV, séparateur **`,`**, décimales avec **`.`**.
- **Remarques :**
  - Fichier **beaucoup plus volumineux** que `sentinelle.csv` (3 734 lignes vs 290) car multiplié par le nombre de régions.
  - Utile pour des **analyses territoriales** ou comparaisons inter-régionales.
  - Clé de jointure avec autres sources régionales : utiliser `geo_insee` (code région) + `week` normalisé.

---

## 2) `grippe-passages-aux-urgences-et-actes-sos-medecins-france.csv` — ODiSSE SPF (France)

- **Source :** https://odisse.santepubliquefrance.fr/explore/dataset/grippe-passages-aux-urgences-et-actes-sos-medecins-france/export/?flg=en-us&sort=date_complet  
- **Description :** Indicateurs hebdomadaires **nationaux** : **passages aux urgences pour grippe**, **hospitalisations après urgences**, **actes SOS Médecins pour grippe**, par classe d’âge et « tous âges ».
- **Couverture temporelle :** Hebdomadaire (`Semaine` ex. `2020-S01`) + `1er jour de la semaine` (date ISO, lundi).
- **Géographie :** France entière.
- **Unités :** **Taux pour 100 000 habitants** (valeurs décimales).
- **Schéma (colonnes) :**
  - `1er jour de la semaine` *(date)* — début de semaine (YYYY-MM-DD)
  - `Semaine` *(str)* — `YYYY-SWW`
  - `Classe d'âge` *(str)* — ex. `Tous âges`, `0-4 ans`, etc.
  - `Taux de passages aux urgences pour grippe` *(float)*
  - `Taux d'hospitalisations après passages aux urgences pour grippe` *(float)*
  - `Taux d'actes médicaux SOS médecins pour grippe` *(float)*
- **Exemple :** `2019-12-30,2020-S01,Tous âges,900.94982103,400.70930152,4468.3846483`
- **Format :** CSV, **`,`**, décimales **`.`**.

---

## 3) `SEV_2024_Tableau_20_CV_grippe_donnees_dep_par_saison_groupe_age_2024.xlsx` — SPF (Couverture vaccinale **département × saison × âge**)

- **Source :** fichier Excel (SPF, tableau 20 couverture vaccinale saisonnière).
- **Description :** **Couverture vaccinale grippe (%)** par **département** et **groupe d’âge** :
  - `Moins de 65 ans à risque`
  - `65 ans et +`
  - `Total`
- **Couverture temporelle :** Par **saison** (ex. `2016-2017` … `2023-2024`), trois colonnes par saison.
- **Géographie :** Département (1 ligne par département).
- **Unités :** **Pourcentages** (avec signe `%`). **Décimales françaises `,`** (ex. `28,4%`).
- **Mise en page :**
  - **Lignes :** Départements (ex. `Ain`)
  - **Colonnes :** Pour chaque saison : `Moins de 65 ans à risque`, `65 ans et +`, `Total`
- **Exemple (Ain) :** valeurs par saison telles que `28,4%`, `46,8%`, etc.
- **Format :** Excel `.xlsx`, **large (wide)** ; convertir les `%` et `,` en numérique à l’import.

---

## 4) `grippe-passages-aux-urgences-et-actes-sos-medecins-departement.csv` — ODiSSE SPF (par **département**)

- **Source :** https://odisse.santepubliquefrance.fr/explore/dataset/grippe-passages-aux-urgences-et-actes-sos-medecins-departement/information/?disjunctive.reglib&sort=date_complet  
- **Description :** Indicateurs hebdomadaires **départementaux** : taux de passages aux urgences pour grippe, taux d’hospitalisations après urgences, taux d’actes SOS Médecins, par classe d’âge.
- **Couverture temporelle :** Hebdomadaire (`Semaine`) + `1er jour de la semaine`.
- **Géographie :** Département + Région (libellés et codes).
- **Unités :** **Taux pour 100 000 habitants**. **Valeurs manquantes** possibles (vides).
- **Schéma (colonnes) :**
  - `1er jour de la semaine` *(date)*
  - `Semaine` *(str)* — `YYYY-SWW`
  - `Département Code` *(str/int)* — ex. `61`
  - `Département` *(str)* — ex. `Orne`
  - `Classe d'âge` *(str)* — ex. `05-14 ans`
  - `Taux de passages aux urgences pour grippe` *(float)*
  - `Taux d'hospitalisations après passages aux urgences pour grippe` *(float)*
  - `Taux d'actes médicaux SOS médecins pour grippe` *(float/NA)*
  - `Région` *(str)*, `Région Code` *(str/int)*
- **Exemple :** `2020-12-21,2020-S52,61,Orne,05-14 ans,0.0,0.0,,Normandie,28`
- **Format :** CSV, **`,`**, décimales **`.`** ; **valeurs manquantes** à gérer.

---

## 5) IQVIA — Vaccination grippe (actes & couverture), 2021–2025

- **Source (exemple) :** https://www.data.gouv.fr/datasets/vaccination-grippe-2024-2025/  
- **Description :** Comptes d’**actes de vaccination (ACTE/VGP)** et **couverture** par région & groupe ; + **fichier de synthèse de campagne**.
- **Fichiers & schémas :**
  - **`doses-actes-2021.csv`** (et années analogues)
    - `campagne` *(str)* — ex. `2020-2021`
    - `date` *(date)* — ex. `2020-10-13`
    - `jour` *(int)* — index de jour de campagne
    - `variable` *(str)* — ex. `ACTE(VGP)`
    - `groupe` *(str)* — ex. `65 ans et plus`
    - `valeur` *(int)* — volume d’actes
    - **Exemple :** `2020-2021,2020-10-13,1,ACTE(VGP),65 ans et plus,296119`
  - **`couverture-2021.csv`**
    - `region` *(str)* — libellé + code (ex. `11 - ILE-DE-France`)
    - `code` *(str/int)* — code région (ex. `11`)
    - `variable` *(str)* — ex. `ACTE(VGP)` (indicateur de couverture selon la doc)
    - `groupe` *(str)* — ex. `moins de 65 ans`
    - `valeur` *(int/float)* — **unité à vérifier** (souvent % ou pour 100)
    - **Exemple :** `11 - ILE-DE-France,11,ACTE(VGP),moins de 65 ans,204`
  - **`campagne.csv`**
    - `campagne` *(str)* — ex. `2021-2022`
    - `date` *(date)* — date de consolidation
    - `variable` *(str)* — ex. `ACTE(VGP)`
    - `valeur` *(int)* — total d’actes
    - `cible` *(int)* — population cible (si présente)
    - **Exemple :** `2021-2022,2022-02-28,ACTE(VGP),4475890,3823445`
- **Couverture temporelle :** Saisons de campagne (ex. 2020–2021 … 2024–2025).
- **Géographie :** Région (codes INSEE région).
- **Format :** CSV, **`,`**. Les fichiers sont **versionnés par année** ; bien conserver le suffixe d’année. **Vérifier l’unité** de `valeur` dans `couverture-*.csv`.

---

## 6) `les-service-de-sante-par-commune-ou-par-arrondissement-base-permanente-des-equip.csv` — BPE (Île-de-France)

- **Source :** https://www.data.gouv.fr/datasets/les-services-de-sante-par-commune-ou-par-arrondissement-base-permanente-des-equipements-idf/  
- **Description :** **Équipements/établissements de santé par commune/arrondissement** (BPE), **périmètre Île-de-France** : types d’établissements (court/moyen/long séjour), psychiatrie, centres, dialyse, **urgences**, **maternité**, pharmacies, laboratoires, ambulances, etc., + géométrie.
- **Couverture temporelle :** Année de référence selon version du BPE (ex. champ `population_2010` présent).
- **Géographie :** Département, code commune, libellés, **coordonnées et géométrie**.
- **Schéma (sélection) :**
  - `departement` *(str/int)* — code dép. (ex. `91`)
  - `departement_commune` *(str)* — code INSEE commune
  - `libelle_de_commune` *(str)*
  - `arrondissement`, `canton_ville`, `zone_d_emploi`, `unite_urbaine` *(str/int)*
  - `population_2010` *(int)*
  - Indicateurs/compteurs : `etablissement_sante_court_sejour`, `…_moyen_sejour`, `…_long_sejour`, `etablissement_psychiatrique`, `centre_lutte_cancer`, `urgences`, `maternite`, `centre_de_sante`, `structures_psychiatriques_en_ambulatoire`, `centre_medecine_preventive`, `dialyse`, `hospitalisation_a_domicile`, `pharmacie`, `laboratoire_d_analyses_medicales`, `ambulance`, `transfusion_sanguine`, `etablissement_thermal`, `etablissement_lutte_contre_l_alcoolisme`
  - `geo_point_2d` *(lat,lon)*
  - `geo_shape` *(str GeoJSON)*
- **Exemple (tronqué) :** `91;91174;Corbeil-Essonnes;…;urgences=0;…;pharmacie=13;…;geo_point_2d=48.60348,2.46934;geo_shape="{…}"`
- **Format :** CSV, **`;`**. Géométrie en **GeoJSON sérialisé**. Champs numériques en entiers (comptes). Coordonnées en décimales **`.`**.

---

## 7) `estim-pop-dep-sexe-gca-1975-2025.xlsx` — INSEE (Population par **département × sexe × grandes classes d’âge**)

- **Source :** https://www.insee.fr/fr/statistiques/8331297  
- **Description :** **Population au 1er janvier** par **département**, **sexe** (hommes/femmes) et **grandes classes d’âge** (`0–19`, `20–39`, `40–59`, `60–74`, `75+`) + totaux.
- **Couverture temporelle :** **1975–2025**, **une feuille par année** (onglets nommés par l’année).
- **Géographie :** Départements (codes + noms ; attention Corse `2A`/`2B`).
- **Schéma (par onglet annuel) :**
  - **Lignes :** Départements
  - **Colonnes :** Pour `Ensemble`, `Hommes`, `Femmes` : cinq classes d’âge + `Total`
- **Unités :** Comptes absolus.
- **Exemple (2025, Ain) :** `0–19 : 173 034 … 75+ : 63 720 … Total : 688 626`
- **Format :** Excel `.xlsx`, **large (wide)**. Séparateurs de milliers en **espaces insécables** dans l’exemple ; à nettoyer à l’import.

---

## 8) `couvertures-vaccinales-des-adolescents-et-adultes-depuis-2011-france.csv` — SPF (France, séries longues)

- **Source :** Santé publique France — séries de couvertures vaccinales par année (national).
- **Description :** Couvertures (%) pour plusieurs vaccins et groupes (HPV, Méningocoque C, Grippe par âge, Covid 65+, Ehpad), **au niveau France entière**.
- **Couverture temporelle :** Annuel, de `2011` à `2024` (selon champ `Année`).
- **Géographie :** France entière.
- **Unités :** Pourcentages (valeurs en décimal avec `.`).
- **Schéma (colonnes principales) :**
  - `Année` *(int)*
  - Indicateurs colonnes (sélection) : `HPV filles 1 dose à 15 ans`, `HPV filles 2 doses à 16 ans`, `HPV garçons 1 dose à 15 ans`, `HPV garçons 2 doses à 16 ans`,
    `Méningocoque C 10-14 ans`, `Méningocoque C 15-19 ans`, `Méningocoque C 20-24 ans`,
    `Grippe moins de 65 ans à risque`, `Grippe 65 ans et plus`, `Grippe 65-74 ans`, `Grippe 75 ans et plus`,
    `Covid-19 65 ans et plus`, `Grippe résidents en Ehpad`, `Grippe professionnels en Ehpad`, `Covid-19 résidents en Ehpad`, `Covid-19 professionnels en Ehpad`.
- **Exemple (extrait réel) :** `2019,34.9,27.9,,,52.9,34.8,,31.0,52.0,,,,,,`
- **Format :** CSV, `,`, décimales `.` ; valeurs manquantes possibles (vides).

---

## 9) `couvertures-vaccinales-des-adolescents-et-adultes-depuis-2011-region.csv` — SPF (régions, séries longues)

- **Source :** Santé publique France — déclinaison **régionale** des mêmes indicateurs que (9).
- **Description :** Couvertures (%) par **région** et **année** pour les mêmes familles d’indicateurs.
- **Couverture temporelle :** Annuel (2011 → 2024 selon disponibilité par région).
- **Géographie :** Régions (inclut **`Région Code`** et **`Région`** libellé).
- **Unités :** Pourcentages (décimales `.`).
- **Schéma (colonnes) :**
  - `Année` *(int)*
  - `Région Code` *(str/int)* — ex. `11`
  - `Région` *(str)* — ex. `Île-de-France`
  - Indicateurs colonnes identiques à (9).
- **Exemple (extrait réel) :** `2014,44,Grand Est,25.4,20.9,,,29.5,21.2,,,,,,,,,,`
- **Format :** CSV, `,`, décimales `.` ; valeurs manquantes possibles.

---

## 10) `couvertures-vaccinales-du-nourrisson-depuis-2018-france.csv` — SPF (Nourrisson, France)

- **Source :** Santé publique France — couvertures vaccinales du nourrisson (France entière) depuis 2018.
- **Description :** Couvertures (%) pour les principaux vaccins du nourrisson (DTP-coq-Hib-HB, Pneumocoque, ROR, Méningocoque B/C, Rotavirus) au niveau national.
- **Couverture temporelle :** Annuel (`Année`), 2018 → 2024.
- **Géographie :** France entière.
- **Unités :** Pourcentages (décimales `.`).
- **Schéma (colonnes) :**
  - `Année` *(int)*
  - `DTP-coq-hib-hépatite b 3 doses` *(float %)*
  - `Pneumocoque 1 dose` *(float %)*, `Pneumocoque 3 doses` *(float %)*
  - `ROR 1 dose` *(float %)*, `ROR 2 doses` *(float %)*
  - `Méningocoque B 1 dose`, `Méningocoque B 3 doses` *(float % / NA selon années)*
  - `Rotavirus 1 dose`, `Rotavirus complet` *(float % / NA selon années)*
  - `Méningocoque C à 8 mois`, `Méningocoque C à 21 mois` *(float %)*
- **Exemple (extrait réel) :** `2024,91.8,99.7,92.0,94.6,87.1,81.9,55.7,45.1,35.6,88.6,88.6`
- **Format :** CSV, `,`, décimales `.` ; champs récents (Rotavirus, Méningocoque B) absents avant certaines années.

---

## 11) `couvertures-vaccinales-du-nourrisson-dep.csv` — SPF (Nourrisson, département)

- **Source :** Santé publique France — déclinaison **départementale** des couvertures nourrisson.
- **Description :** Pour chaque **département** et **année**, les mêmes indicateurs que (11).
- **Couverture temporelle :** 2018 → présent (selon années).
- **Géographie :**
  - `Département Code`, `Département`
  - `Région Code`, `Région` (référence régionale utile pour agrégations)
- **Unités :** Pourcentages (décimales `.`).
- **Schéma (colonnes) :**
  - `Année` *(int)*
  - `Département Code` *(str/int)*, `Département` *(str)*
  - `Région Code` *(str/int)*, `Région` *(str)*
  - Indicateurs colonnes identiques à (11)
- **Exemple (extrait réel) :** `2018,2,Aisne,32,Hauts-de-France,87.4,99.7,90.4,91.5,82.4,,,,,76.9,77.2459…`
- **Format :** CSV, `,`, décimales `.` ; quelques valeurs manquantes possibles selon indicateurs/années.

---

## 12) `santefr-lieux-vaccination-grippe-pharmacie.csv` — Santé.fr (Points d’offre en pharmacie)

- **Source :** https://sante.fr (export lieux d’offre de vaccination grippe en pharmacie).
- **Description :** Liste des **pharmacies** proposant la vaccination grippe, avec coordonnées postales et **coordonnées géographiques** + informations d’accueil (souvent HTML embarqué).
- **Couverture temporelle :** Instantané à la date d’export.
- **Géographie :** Adresse, code postal, commune ; coordonnées **latitude/longitude**.
- **Unités :** N/A (descriptif).
- **Schéma (colonnes, extrait) :**
  - `Finess` *(str/int)* — identifiant FINESS
  - `Titre` *(str)* — nom de l’établissement
  - `Adresse_voie 1`, `Adresse_voie 2`, `Adresse_codepostal`, `Adresse_ville` *(str)*
  - `Modalites_accueil` *(str)* — texte HTML décrivant modalités (RDV, horaires, etc.)
  - `Adresse_latitude` *(float)*, `Adresse_longitude` *(float)*
- **Exemple (extrait réel) :** `750020927;"Pharmacie Dang Trung";"237 Rue de Charenton";;75012;Paris;"<h3>Informations…</h3>…";48.837516000000;2.391121000000`
- **Format :** CSV, séparateur **`;`** ; présence d’**HTML** et de **guillemets/échappements** dans certains champs. Prévoir un nettoyage (strip tags, normalisation des espaces) avant usage.

---

## 13) `TICM_TE1.xlsx` — INSEE (Équipements TIC des ménages)

- **Source :** INSEE — « Technologies de l’information et de la communication (TIC) et médias » (tableau TE1 de l’enquête ménages). Référence générique INSEE TIC-ménages.
- **Description :** Indicateurs de **taux d’équipement des ménages** en biens et services numériques (ex. **accès Internet**, **ordinateur**, **smartphone**, **tablette**, etc.). Données structurées par **année** et **caractéristiques socio-démographiques** (ex. tranches d’âge, niveau de vie, type de ménage) selon l’onglet.
- **Couverture temporelle :** **Annuel** (période couverte selon le fichier reçu ; vérifier les années disponibles dans les onglets).
- **Géographie :** Généralement **France entière**; certaines déclinaisons peuvent exister (à confirmer selon onglet).
- **Unités :** **Pourcentages** (%), parfois en décimaux avec `,` selon format Excel.
- **Mise en page / schéma (à vérifier dans le fichier) :**
  - Organisation **par onglets** (chaque onglet peut couvrir un angle : ensemble, par âge, par niveau de vie…).
  - Colonnes usuelles observées sur la série INSEE : `Année`, `Indicateur` (ex. « Ménages équipés d’un accès Internet »), `Modalité` (ex. tranche d’âge), `Valeur` (%).
- **Format :** Excel `.xlsx`, tableau souvent **large** (wide) par onglet. À l’import : convertir les `%` et les décimales `,` en numériques.
- **Remarque d’import :** Si besoin de reshape, privilégier un **pivot_longer** (ou équivalent) pour harmoniser `Année` × `Indicateur` × `Modalité` × `Valeur`.

---

## 14) `cond-vie-soc-usage-internet-age.xlsx` — INSEE (Conditions de vie & société — Usage d’Internet par âge)

- **Source :** INSEE — « Conditions de vie et société » (module **usage d’Internet** par **tranche d’âge**).
- **Description :** Part des personnes selon **l’usage d’Internet** (ex. utilisation au cours des 3 derniers mois, **usage quotidien**, achats en ligne, démarches administratives, etc.) **par tranche d’âge**.
- **Couverture temporelle :** **Annuel** (vérifier les années disponibles dans le fichier/onglets).
- **Géographie :** **France entière**.
- **Unités :** **Pourcentages** (%), valeurs décimales (souvent `,` en Excel).
- **Mise en page / schéma (à confirmer) :**
  - Organisation **par onglet** ou tableau unique avec colonnes : `Année`, `Tranche d’âge`, `Indicateur d’usage`, `Valeur` (%).
  - Tranches d’âge typiques : `15-24`, `25-39`, `40-59`, `60-74`, `75 ans et plus` (à ajuster selon le fichier).
- **Format :** Excel `.xlsx`, possiblement **large** selon les indicateurs ; prévoir un passage en **long** pour les analyses multi-variables.
- **Remarque d’import :** Normaliser les libellés d’âges pour faciliter les jointures avec d’autres sources (ODiSSE, IQVIA, INSEE population).

---

## Clés transverses & stratégie de jointure (guides)

- **Temps :**
  - Hebdo : `YYYYWW` (ex. `202016`) vs `YYYY-SWW` (ex. `2020-S01`).  
    → Créer une **clé semaine normalisée** : `epi_year`, `epi_week` et/ou `epi_week_start` (date ISO, lundi) pour joindre 1, 2 et 5.
- **Géographie :**
  - National : `geo_insee="FR"` (Sentinelles) ; le fichier ODiSSE France n’a pas de code département.
  - Département : utiliser le **code INSEE département** (chaîne pour conserver les zéros initiaux ; gérer `2A`/`2B`).
  - Région : IQVIA fournit des **codes région** ; le fichier ODiSSE départemental fournit aussi `Région Code` (pont département→région).
- **Âge :**
  - Libellés hétérogènes :
    - ODiSSE : classes fines + `Tous âges`
    - SPF couverture : `Moins de 65 ans à risque`, `65 ans et +`, `Total`
    - INSEE : grandes classes (5)
    - Ameli : tranches de 5 ans (ex. `75-79`)
    - IQVIA : `moins de 65 ans`, `65 ans et plus`  
    → Prévoir un **tableau de correspondance d’âges** si des comparaisons sont nécessaires.

---

## Qualité des données & points d’attention

- **Délimiteurs :**  
  - `;` (Ameli effectifs, BPE) vs `,` (Sentinelles, ODiSSE, IQVIA). Paramétrer le lecteur par fichier.
- **Séparateurs décimaux :**  
  - Majoritairement **`.`** (ODiSSE, Ameli `prev`), mais **SPF couverture utilise `,`** et certains champs Ameli (ex. `Niveau prioritaire`) aussi `,`. Convertir explicitement.
- **Valeurs manquantes :** fréquences de blancs dans SOS Médecins départemental ; traiter en `NA`.
- **Large vs long :** SPF couverture & INSEE sont en **large** ; envisager un **reshape** pour analyses multi-saisons/années.
- **Codes en chaînes :** Conserver **les zéros initiaux** pour les codes (ex. `01` Ain).
- **Semaines/dates :** Normaliser `Semaine` (`YYYY-SWW`) et `week` (`YYYYWW`) vers une même clé hebdo.

---

## Inventaire rapide

| Fichier | Périmètre | Grain temporel | Grain géo | Colonnes clés |
|---|---|---|---|---|
| `sentinelle.csv` | Incidence SGP (indic. 25) | Hebdo | National (ou `geo_insee`) | `week`, `geo_insee`, `inc`, `inc100` |
| `sentinelle-region.csv` | Incidence SGP (indic. 25) | Hebdo | Région (codes INSEE) | `week`, `geo_insee`, `inc`, `inc100` |
| `grippe-passages-aux-urgences-et-actes-sos-medecins-france.csv` | Urgences/hosp/SOS (taux) | Hebdo | France | `1er jour de la semaine`, `Semaine`, `Classe d'âge`, colonnes de taux |
| `SEV_2024_Tableau_20_CV_...xlsx` | Couverture vaccinale (%) | Saison | Département | Lignes dép ; par saison : `<65 à risque`, `65+`, `Total` |
| `grippe-...-departement.csv` | Urgences/hosp/SOS (taux) | Hebdo | Département (+ Région) | `Semaine`, `Département Code`, `Classe d'âge`, colonnes de taux |
| `doses-actes-*.csv` (IQVIA) | Actes de vaccination | Journalier/campagne | Région | `campagne`, `date`, `groupe`, `valeur` |
| `couverture-*.csv` (IQVIA) | Indicateur de couverture | Par diffusion | Région | `region`, `code`, `groupe`, `valeur` |
| `campagne.csv` (IQVIA) | Totaux de campagne | Campagne | France (global) | `campagne`, `date`, `valeur`, `cible` |
| `les-service-de-sante-...idf.csv` | Équipements de santé | Instantané | Commune (IDF) | `departement_commune`, compteurs d’équipements, `geo_shape` |
| `estim-pop-dep-sexe-gca-1975-2025.xlsx` | Population | Annuel | Département × sexe × âge | Onglet année, lignes dép, colonnes âge/sexe |
| `TICM_TE1.xlsx` | Équipements TIC des ménages | Annuel | France (selon onglet) | `Année`, `Indicateur`, `Modalité`, `Valeur (%)` |
| `cond-vie-soc-usage-internet-age.xlsx` | Usage d’Internet par âge | Annuel | France | `Année`, `Tranche d’âge`, `Indicateur`, `Valeur (%)` |

---

## Traçabilité & versionnage

- **Versionnage :** Conserver les fichiers d’origine dans `/raw_data/` en **lecture seule**, avec un **horodatage** du lot (ex. `/raw_data/2025-10-21/`).  
- **Provenance :** Les URL ci-dessus sont les sources de référence ; noter **la date de téléchargement** et **les paramètres** (le cas échéant).

--- 