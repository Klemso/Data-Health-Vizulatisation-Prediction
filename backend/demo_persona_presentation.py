"""
Démo interactive du système de switch entre 2 personas
À utiliser pendant la présentation pour montrer le fonctionnement
"""

from models.persona_analyzer import get_analyzer
import time

def demo_persona_switch():
    """Démo interactive du système de switch"""
    
    analyzer = get_analyzer()
    
    print("\n" + "="*80)
    print("🎯 DÉMO : SYSTÈME DE SWITCH ENTRE 2 PERSONAS")
    print("="*80 + "\n")
    
    # Exemple 1 : Paris (jeunes adultes)
    print("📍 EXEMPLE 1 : PARIS (75)")
    print("-" * 80)
    result = analyzer.analyze_department('75')
    dept = result['department']
    primary = result['dominant_persona']['primary']
    secondary = result['dominant_persona']['secondary']
    
    print(f"\n🏛️  Département : {dept['name']}")
    print(f"👥 Population totale : {dept['total_population']:,} habitants\n")
    
    print("⭐ PERSONA PRINCIPAL (affiché par défaut)")
    print(f"   └─ Tranche d'âge : {primary['age_group']}")
    print(f"   └─ Pourcentage : {primary['percentage']}% de la population")
    print(f"   └─ Population : {primary['population']:,} personnes")
    print(f"   └─ Priorité vaccinale : {primary['priority_level']}")
    print(f"   └─ Top 3 recommandations :")
    for i, rec in enumerate(primary['recommendations'][:3], 1):
        print(f"      {i}. {rec['canal']} - {rec['efficacite']} (Score IA: {rec['ai_score']})")
    
    print(f"\n🥈 PERSONA SECONDAIRE (après clic sur le bouton)")
    if secondary:
        print(f"   └─ Tranche d'âge : {secondary['age_group']}")
        print(f"   └─ Pourcentage : {secondary['percentage']}% de la population")
        print(f"   └─ Population : {secondary['population']:,} personnes")
        print(f"   └─ Priorité vaccinale : {secondary['priority_level']}")
        print(f"   └─ Top 3 recommandations :")
        for i, rec in enumerate(secondary['recommendations'][:3], 1):
            print(f"      {i}. {rec['canal']} - {rec['efficacite']} (Score IA: {rec['ai_score']})")
    
    print("\n" + "="*80)
    
    # Exemple 2 : Lozère (département rural, population plus âgée)
    print("\n📍 EXEMPLE 2 : LOZÈRE (48) - Département rural")
    print("-" * 80)
    result = analyzer.analyze_department('48')
    dept = result['department']
    primary = result['dominant_persona']['primary']
    secondary = result['dominant_persona']['secondary']
    
    print(f"\n🏔️  Département : {dept['name']}")
    print(f"👥 Population totale : {dept['total_population']:,} habitants\n")
    
    print("⭐ PERSONA PRINCIPAL")
    print(f"   └─ Tranche d'âge : {primary['age_group']}")
    print(f"   └─ Pourcentage : {primary['percentage']}%")
    print(f"   └─ Top canal : {primary['recommendations'][0]['canal']}")
    
    if secondary:
        print(f"\n🥈 PERSONA SECONDAIRE")
        print(f"   └─ Tranche d'âge : {secondary['age_group']}")
        print(f"   └─ Pourcentage : {secondary['percentage']}%")
        print(f"   └─ Top canal : {secondary['recommendations'][0]['canal']}")
    
    print("\n" + "="*80)
    
    # Comparaison
    print("\n📊 COMPARAISON DES STRATÉGIES")
    print("-" * 80)
    print(f"\n✨ Paris (urbain, jeune) :")
    print(f"   1er : 20-39 ans → SMS/Push, Réseaux sociaux, Email")
    print(f"   2ème : 40-59 ans → Email, Médecin traitant, SMS")
    
    print(f"\n🏔️ Lozère (rural, âgé) :")
    print(f"   1er : 40-59 ans → Email, Médecin traitant, SMS")
    print(f"   2ème : 60-74 ans → Courrier papier, Médecin, Pharmacie")
    
    print("\n💡 INSIGHT :")
    print("   Le système adapte automatiquement les recommandations selon")
    print("   la démographie locale, permettant une stratégie sur-mesure")
    print("   pour chaque département en ciblant les 2 segments principaux.")
    
    print("\n" + "="*80)
    print("✅ AVANTAGES DU SYSTÈME DE SWITCH")
    print("="*80)
    print("✓ Pas de scroll : Le contenu est remplacé, pas ajouté")
    print("✓ Indicateurs visuels : Badge + couleur du bouton + style des cartes")
    print("✓ Comparaison facile : Un clic pour basculer entre les 2 personas")
    print("✓ Couverture maximale : Les 2 segments les plus importants du département")
    print("✓ Présentation claire : Le primary reste toujours le principal")
    print("\n" + "="*80 + "\n")

if __name__ == "__main__":
    demo_persona_switch()
