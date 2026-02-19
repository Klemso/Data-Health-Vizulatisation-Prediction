from models.persona_analyzer import PersonaAnalyzer

# Test avec Paris (20-39 ans)
analyzer = PersonaAnalyzer()
result = analyzer.analyze_department('75')

if result:
    print("="*60)
    print(f"Département: {result['department']['name']} ({result['department']['code']})")
    print(f"Population: {result['department']['total_population']:,}")
    print(f"\nPersona dominant: {result['dominant_persona']['age_group']}")
    print(f"Pourcentage: {result['dominant_persona']['percentage']}%")
    print(f"Priorité: {result['dominant_persona']['priority_level']}")
    
    print(f"\n🤖 RECOMMANDATIONS OPTIMISÉES PAR IA (Score basé sur efficacité + priorité)")
    print("="*60)
    
    for i, rec in enumerate(result['dominant_persona']['recommendations'], 1):
        print(f"\n{i}. 📢 {rec['canal']}")
        print(f"   Type: {rec['type']}")
        print(f"   Efficacité: {rec['efficacite']} | Score IA: {rec['ai_score']}")
        print(f"   💡 {rec['description']}")
        print(f"   📊 Justification: {rec['justification']}")
        print(f"   📚 Source: {rec['source']}")
    
    print("\n" + "="*60)
    print("Test avec département 01 (40-59 ans)")
    print("="*60)
    
    result2 = analyzer.analyze_department('01')
    if result2:
        print(f"\nPersona: {result2['dominant_persona']['age_group']}")
        print(f"\nTop 5 canaux recommandés:")
        for i, rec in enumerate(result2['dominant_persona']['recommendations'][:5], 1):
            print(f"{i}. {rec['canal']} - {rec['efficacite']} (Score: {rec['ai_score']})")
