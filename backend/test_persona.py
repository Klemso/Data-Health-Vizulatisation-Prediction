import pandas as pd

# Charger les données
df = pd.read_excel('../raw_data/estim-pop-dep-sexe-gca-1975-2025.xlsx', 
                   sheet_name='2025', 
                   header=None, 
                   skiprows=5)

# Ordre correct: ENSEMBLE, HOMMES, FEMMES
df.columns = ['dept_code', 'dept_name', 
              'e_0_19', 'e_20_39', 'e_40_59', 'e_60_74', 'e_75plus', 'e_total',
              'h_0_19', 'h_20_39', 'h_40_59', 'h_60_74', 'h_75plus', 'h_total',
              'f_0_19', 'f_20_39', 'f_40_59', 'f_60_74', 'f_75plus', 'f_total']

# Nettoyer les données
df_clean = df.dropna(subset=['dept_code'])
df_clean = df_clean[df_clean['dept_code'].astype(str).str.isnumeric()]

# Test avec le département 01 (Ain)
dept_code = '01'
dept_data = df_clean[df_clean['dept_code'] == dept_code]

if not dept_data.empty:
    dept = dept_data.iloc[0]
    total = dept['e_total']
    
    print(f"Département: {dept['dept_code']} - {dept['dept_name']}")
    print(f"Population totale: {total:,.0f}")
    print(f"\nVérification des totaux:")
    print(f"  Total ENSEMBLE (e_total): {dept['e_total']:,.0f}")
    print(f"  Total HOMMES (h_total): {dept['h_total']:,.0f}")
    print(f"  Total FEMMES (f_total): {dept['f_total']:,.0f}")
    print(f"  Somme H+F: {dept['h_total'] + dept['f_total']:,.0f}")
    
    ages = {
        '0-19 ans': dept['e_0_19'],
        '20-39 ans': dept['e_20_39'],
        '40-59 ans': dept['e_40_59'],
        '60-74 ans': dept['e_60_74'],
        '75+ ans': dept['e_75plus']
    }
    
    print("\nRépartition par âge:")
    for age, pop in ages.items():
        print(f"  {age}: {pop:,.0f} ({pop/total*100:.1f}%)")
    
    # Trouver la tranche d'âge majoritaire
    max_age = max(ages, key=ages.get)
    max_percentage = ages[max_age] / total * 100
    print(f"\n✅ Tranche d'âge majoritaire: {max_age} ({max_percentage:.1f}%)")
    
    # Vérifier la somme des tranches
    sum_ages = sum(ages.values())
    print(f"\nVérification somme tranches d'âge: {sum_ages:,.0f}")
    print(f"Correspond au total? {sum_ages == total}")

print("\n" + "="*60)

# Test avec le module persona_analyzer
from models.persona_analyzer import PersonaAnalyzer

analyzer = PersonaAnalyzer()
result = analyzer.analyze_department('01')

if result:
    print("\nTest avec PersonaAnalyzer:")
    print(f"Département: {result['department']['name']}")
    print(f"Population: {result['department']['total_population']:,}")
    print(f"Persona: {result['dominant_persona']['age_group']} ({result['dominant_persona']['percentage']}%)")

