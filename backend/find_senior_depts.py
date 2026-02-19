from models.persona_analyzer import PersonaAnalyzer

analyzer = PersonaAnalyzer()
depts = analyzer.get_all_departments()

print("Recherche de départements avec populations seniors majoritaires...\n")

senior_depts = []
for dept in depts:
    result = analyzer.analyze_department(dept['code'])
    if result and result['dominant_persona']['age_group'] in ['60-74 ans', '75+ ans']:
        senior_depts.append({
            'code': dept['code'],
            'name': dept['name'],
            'age_group': result['dominant_persona']['age_group'],
            'percentage': result['dominant_persona']['percentage']
        })

if senior_depts:
    print(f"Trouvé {len(senior_depts)} départements avec population senior majoritaire:\n")
    for dept in senior_depts[:10]:
        print(f"{dept['code']} - {dept['name']}: {dept['age_group']} ({dept['percentage']}%)")
else:
    print("Aucun département avec 60+ ou 75+ majoritaire trouvé.")
    print("\nExemple avec département à forte population senior:")
    # Test avec Creuse (23) qui a généralement une population âgée
    result = analyzer.analyze_department('23')
    if result:
        print(f"\n23 - Creuse: {result['dominant_persona']['age_group']} ({result['dominant_persona']['percentage']}%)")
        print("\nTop 3 recommandations:")
        for i, rec in enumerate(result['dominant_persona']['recommendations'][:3], 1):
            print(f"{i}. {rec['canal']} - {rec['efficacite']}")
