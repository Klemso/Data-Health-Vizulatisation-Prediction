import React, { useState, useEffect } from "react";
import { fetchDepartmentPersona } from "../services/api";

interface AgeGroup {
  population: number;
  percentage: number;
  hommes: number;
  femmes: number;
}

interface Recommendation {
  canal: string;
  type: string;
  efficacite: string;
  ai_score: string;
  description: string;
  justification: string;
  source: string;
}

interface Persona {
  age_group: string;
  percentage: number;
  population: number;
  description: string;
  recommendations: Recommendation[];
  priority_level: string;
}

interface DominantPersona {
  primary: Persona;
  secondary: Persona | null;
}

interface PersonaData {
  department: {
    code: string;
    name: string;
    total_population: number;
  };
  age_distribution: { [key: string]: AgeGroup };
  dominant_persona: DominantPersona;
}

const PersonaSearch: React.FC = () => {
  const [searchTerm, setSearchTerm] = useState("");
  const [personaData, setPersonaData] = useState<PersonaData | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [showSecondary, setShowSecondary] = useState(false);

  // Réinitialiser showSecondary à false quand on change de département
  // pour toujours afficher le persona principal en premier
  useEffect(() => {
    if (personaData) {
      setShowSecondary(false);
    }
  }, [personaData]);

  const handleSearch = async () => {
    if (!searchTerm.trim()) {
      setError("Veuillez saisir un code ou un nom de département");
      return;
    }

    setLoading(true);
    setError(null);
    setPersonaData(null);

    try {
      const data = await fetchDepartmentPersona(searchTerm.trim());
      setPersonaData(data);
    } catch (err: any) {
      setError(
        err.message || "Département non trouvé. Vérifiez le code ou le nom."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === "Enter") {
      handleSearch();
    }
  };

  const getPriorityColor = (level: string) => {
    if (level.includes("Critique") || level.includes("Très élevée"))
      return "#dc3545";
    if (level.includes("Élevée")) return "#fd7e14";
    return "#ffc107";
  };

  const getTypeIcon = (type: string) => {
    const icons: { [key: string]: string } = {
      Digital: "📱",
      Papier: "📄",
      Téléphone: "📞",
      Présentiel: "�",
      Hybride: "🔄",
      Indirect: "👨‍👩‍👧‍👦",
      "Média traditionnel": "�",
    };
    return icons[type] || "📋";
  };

  const getTypeColor = (type: string) => {
    const colors: { [key: string]: string } = {
      Digital: "#4a90e2",
      Papier: "#8b7355",
      Téléphone: "#27ae60",
      Présentiel: "#e74c3c",
      Hybride: "#9b59b6",
      Indirect: "#f39c12",
      "Média traditionnel": "#34495e",
    };
    return colors[type] || "#95a5a6";
  };

  return (
    <div className="chart-container">
      <div className="chart-header">
        <h2>👥 Analyse Persona Département</h2>
      </div>

      <div
        style={{
          marginBottom: "24px",
          padding: "16px 20px",
          background: "linear-gradient(135deg, #f0f8ff 0%, #e6f3ff 100%)",
          borderLeft: "4px solid #4a90e2",
          borderRadius: "12px",
          fontSize: "0.95rem",
          color: "#444",
          lineHeight: "1.7",
          fontWeight: "500",
          boxShadow: "0 2px 8px rgba(74, 144, 226, 0.1)",
        }}
      >
        <p style={{ margin: 0 }}>
          🔍 Identifiez la <strong>tranche d'âge majoritaire</strong> d'un
          département et obtenez des{" "}
          <strong>recommandations personnalisées</strong> pour optimiser la
          campagne de vaccination.
        </p>
      </div>

      {/* Barre de recherche */}
      <div
        style={{
          display: "flex",
          gap: "12px",
          marginBottom: "24px",
          alignItems: "center",
        }}
      >
        <input
          type="text"
          placeholder="Code (ex: 37, 75) ou nom (ex: Paris, Loire)"
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          onKeyPress={handleKeyPress}
          style={{
            flex: 1,
            padding: "14px 18px",
            fontSize: "1rem",
            border: "2px solid #e0e0e0",
            borderRadius: "12px",
            outline: "none",
            transition: "all 0.3s ease",
          }}
          onFocus={(e) => {
            e.target.style.borderColor = "#4a90e2";
            e.target.style.boxShadow = "0 0 0 3px rgba(74, 144, 226, 0.1)";
          }}
          onBlur={(e) => {
            e.target.style.borderColor = "#e0e0e0";
            e.target.style.boxShadow = "none";
          }}
        />
        <button
          onClick={handleSearch}
          disabled={loading}
          style={{
            padding: "14px 32px",
            fontSize: "1rem",
            fontWeight: "600",
            color: "#fff",
            background: loading
              ? "#ccc"
              : "linear-gradient(135deg, #4a90e2 0%, #357abd 100%)",
            border: "none",
            borderRadius: "12px",
            cursor: loading ? "not-allowed" : "pointer",
            transition: "all 0.3s ease",
            boxShadow: loading
              ? "none"
              : "0 4px 12px rgba(74, 144, 226, 0.3)",
          }}
          onMouseEnter={(e) => {
            if (!loading) {
              e.currentTarget.style.transform = "translateY(-2px)";
              e.currentTarget.style.boxShadow =
                "0 6px 16px rgba(74, 144, 226, 0.4)";
            }
          }}
          onMouseLeave={(e) => {
            if (!loading) {
              e.currentTarget.style.transform = "translateY(0)";
              e.currentTarget.style.boxShadow =
                "0 4px 12px rgba(74, 144, 226, 0.3)";
            }
          }}
        >
          {loading ? "⏳ Recherche..." : "🔍 Rechercher"}
        </button>
      </div>

      {/* Message d'erreur */}
      {error && (
        <div
          style={{
            padding: "16px 20px",
            background: "#fff5f5",
            border: "1px solid #ffcccc",
            borderRadius: "12px",
            color: "#d32f2f",
            marginBottom: "20px",
            fontSize: "0.95rem",
          }}
        >
          ❌ {error}
        </div>
      )}

      {/* Résultats */}
      {personaData && (
        <div style={{ display: "flex", flexDirection: "column", gap: "24px" }}>
          {/* Informations du département */}
          <div
            style={{
              padding: "24px",
              background: "linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%)",
              borderRadius: "16px",
              boxShadow: "0 4px 16px rgba(0, 0, 0, 0.08)",
            }}
          >
            <h3
              style={{
                margin: "0 0 16px 0",
                color: "#2c3e50",
                fontSize: "1.5rem",
                fontWeight: "700",
              }}
            >
              📍 {personaData.department.name} (
              {personaData.department.code})
            </h3>
            <p
              style={{
                margin: 0,
                fontSize: "1.1rem",
                color: "#666",
                fontWeight: "500",
              }}
            >
              Population totale :{" "}
              <strong style={{ color: "#2c3e50" }}>
                {personaData.department.total_population.toLocaleString()}
              </strong>{" "}
              habitants
            </p>
          </div>

          {/* Persona principal & Switch */}
          <div
            style={{
              padding: "28px",
              background: `linear-gradient(135deg, ${getPriorityColor(
                personaData.dominant_persona.primary.priority_level
              )}15 0%, ${getPriorityColor(
                personaData.dominant_persona.primary.priority_level
              )}08 100%)`,
              borderRadius: "16px",
              border: `2px solid ${getPriorityColor(
                personaData.dominant_persona.primary.priority_level
              )}40`,
              boxShadow: "0 4px 16px rgba(0, 0, 0, 0.08)",
            }}
          >
            <div
              style={{
                display: "flex",
                justifyContent: "space-between",
                alignItems: "flex-start",
                marginBottom: "20px",
                flexWrap: "wrap",
                gap: "16px",
              }}
            >
              <div>
                <h3
                  style={{
                    margin: "0 0 8px 0",
                    fontSize: "1.8rem",
                    fontWeight: "700",
                    color: "#2c3e50",
                  }}
                >
                  👤 Persona Majoritaire
                </h3>
                <p
                  style={{
                    margin: 0,
                    fontSize: "1.1rem",
                    color: "#555",
                    fontWeight: "500",
                  }}
                >
                  {personaData.dominant_persona.primary.description}
                </p>
              </div>
              <div
                style={{
                  textAlign: "right",
                  padding: "16px 24px",
                  background: "#fff",
                  borderRadius: "12px",
                  boxShadow: "0 2px 8px rgba(0, 0, 0, 0.1)",
                }}
              >
                <div
                  style={{
                    fontSize: "2.5rem",
                    fontWeight: "700",
                    color: getPriorityColor(
                      personaData.dominant_persona.primary.priority_level
                    ),
                    lineHeight: 1,
                    marginBottom: "8px",
                  }}
                >
                  {personaData.dominant_persona.primary.age_group}
                </div>
                <div style={{ fontSize: "1.2rem", color: "#666" }}>
                  {personaData.dominant_persona.primary.percentage}% de la population
                </div>
              </div>
            </div>

            <div
              style={{
                display: "inline-block",
                padding: "10px 20px",
                background: getPriorityColor(
                  personaData.dominant_persona.primary.priority_level
                ),
                color: "#fff",
                borderRadius: "8px",
                fontSize: "0.9rem",
                fontWeight: "600",
                marginBottom: "20px",
              }}
            >
              Priorité : {personaData.dominant_persona.primary.priority_level}
            </div>
          </div>

          {/* Distribution par âge - CARTES CLIQUABLES */}
          <div
            style={{
              padding: "24px",
              background: "#ffffff",
              borderRadius: "16px",
              boxShadow: "0 4px 16px rgba(0, 0, 0, 0.08)",
            }}
          >
            <h4
              style={{
                margin: "0 0 12px 0",
                fontSize: "1.3rem",
                color: "#2c3e50",
                fontWeight: "700",
              }}
            >
              📊 Répartition démographique
            </h4>
            <p
              style={{
                margin: "0 0 20px 0",
                fontSize: "0.9rem",
                color: "#666",
                fontStyle: "italic",
              }}
            >
              💡 Cliquez sur une tranche d'âge pour voir ses recommandations personnalisées
            </p>
            <div
              style={{
                display: "grid",
                gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))",
                gap: "16px",
              }}
            >
              {Object.entries(personaData.age_distribution).map(
                ([age, data]) => {
                  const isPrimary = age === personaData.dominant_persona.primary.age_group;
                  const isSecondary = personaData.dominant_persona.secondary && 
                                      age === personaData.dominant_persona.secondary.age_group;
                  const isClickable = isPrimary || isSecondary;
                  const isActive = (showSecondary && isSecondary) || (!showSecondary && isPrimary);
                  
                  return (
                    <div
                      key={age}
                      onClick={() => {
                        if (isPrimary) setShowSecondary(false);
                        else if (isSecondary) setShowSecondary(true);
                      }}
                      style={{
                        padding: "16px",
                        background: isActive
                          ? isPrimary
                            ? "linear-gradient(135deg, #4a90e2 0%, #357abd 100%)"
                            : "linear-gradient(135deg, #ffc107 0%, #ff9800 100%)"
                          : isPrimary
                          ? "linear-gradient(135deg, #4a90e215 0%, #4a90e208 100%)"
                          : isSecondary
                          ? "linear-gradient(135deg, #ffc10715 0%, #ffc10708 100%)"
                          : "#f8f9fa",
                        borderRadius: "12px",
                        border: isActive
                          ? isPrimary
                            ? "3px solid #4a90e2"
                            : "3px solid #ffc107"
                          : isPrimary
                          ? "2px solid #4a90e2"
                          : isSecondary
                          ? "2px solid #ffc107"
                          : "1px solid #e0e0e0",
                        cursor: isClickable ? "pointer" : "default",
                        transition: "all 0.3s ease",
                        transform: isActive ? "scale(1.05)" : "scale(1)",
                        boxShadow: isActive
                          ? isPrimary
                            ? "0 6px 20px rgba(74, 144, 226, 0.4)"
                            : "0 6px 20px rgba(255, 193, 7, 0.4)"
                          : "0 2px 8px rgba(0, 0, 0, 0.05)",
                      }}
                      onMouseEnter={(e) => {
                        if (isClickable && !isActive) {
                          e.currentTarget.style.transform = "scale(1.03)";
                          e.currentTarget.style.boxShadow = isPrimary
                            ? "0 4px 16px rgba(74, 144, 226, 0.3)"
                            : "0 4px 16px rgba(255, 193, 7, 0.3)";
                        }
                      }}
                      onMouseLeave={(e) => {
                        if (!isActive) {
                          e.currentTarget.style.transform = "scale(1)";
                          e.currentTarget.style.boxShadow = "0 2px 8px rgba(0, 0, 0, 0.05)";
                        }
                      }}
                    >
                      <div
                        style={{
                          fontSize: "1.1rem",
                          fontWeight: "700",
                          color: isActive ? "#fff" : "#2c3e50",
                          marginBottom: "8px",
                        }}
                      >
                        {age}
                        {isPrimary && " ⭐"}
                        {isSecondary && " 🥈"}
                      </div>
                      <div
                        style={{
                          fontSize: "1.5rem",
                          fontWeight: "700",
                          color: isActive
                            ? "#fff"
                            : isPrimary
                            ? "#4a90e2"
                            : isSecondary
                            ? "#ffc107"
                            : "#888",
                          marginBottom: "4px",
                        }}
                      >
                        {data.percentage}%
                      </div>
                      <div
                        style={{
                          fontSize: "0.85rem",
                          color: isActive ? "rgba(255, 255, 255, 0.9)" : "#666",
                        }}
                      >
                        {data.population.toLocaleString()} habitants
                      </div>
                      {isClickable && (
                        <div
                          style={{
                            marginTop: "8px",
                            fontSize: "0.75rem",
                            fontWeight: "600",
                            color: isActive ? "#fff" : isPrimary ? "#4a90e2" : "#ffc107",
                            textAlign: "center",
                            opacity: isActive ? 1 : 0.7,
                          }}
                        >
                          {isActive ? "✓ Affiché" : "👆 Cliquer"}
                        </div>
                      )}
                    </div>
                  );
                }
              )}
            </div>
          </div>

          {/* Recommandations IA */}
          <div
            style={{
              padding: "28px",
              background: "#ffffff",
              borderRadius: "16px",
              boxShadow: "0 4px 16px rgba(0, 0, 0, 0.08)",
            }}
          >
            <div style={{ marginBottom: "24px" }}>
              <h4
                style={{
                  margin: "0 0 8px 0",
                  fontSize: "1.4rem",
                  color: "#2c3e50",
                  fontWeight: "700",
                }}
              >
                🤖 Recommandations Optimisées par IA
              </h4>
              <p
                style={{
                  margin: 0,
                  fontSize: "0.9rem",
                  color: "#666",
                  fontStyle: "italic",
                }}
              >
                Canaux de communication classés par efficacité et pertinence pour
                la tranche d'âge{" "}
                {showSecondary && personaData.dominant_persona.secondary
                  ? personaData.dominant_persona.secondary.age_group
                  : personaData.dominant_persona.primary.age_group}
              </p>
            </div>

            {/* Affichage du persona actif (primary ou secondary selon le switch) */}
            <div 
              style={{ 
                display: "flex", 
                flexDirection: "column", 
                gap: "16px",
              }}
            >
              {(showSecondary && personaData.dominant_persona.secondary
                ? personaData.dominant_persona.secondary.recommendations
                : personaData.dominant_persona.primary.recommendations
              ).map(
                (rec, index) => (
                  <div
                    key={index}
                    style={{
                      padding: "20px",
                      background: showSecondary && personaData.dominant_persona.secondary
                        ? "linear-gradient(135deg, #fffbf0 0%, #ffffff 100%)"
                        : "linear-gradient(135deg, #f8f9fa 0%, #ffffff 100%)",
                      borderRadius: "12px",
                      borderLeft: `4px solid ${getTypeColor(rec.type)}`,
                      boxShadow: showSecondary && personaData.dominant_persona.secondary
                        ? "0 2px 8px rgba(255, 193, 7, 0.15)"
                        : "0 2px 8px rgba(0, 0, 0, 0.05)",
                    }}
                  >
                    <div
                      style={{
                        display: "flex",
                        alignItems: "flex-start",
                        gap: "12px",
                      }}
                    >
                      <span style={{ fontSize: "1.5rem" }}>
                        {getTypeIcon(rec.type)}
                      </span>
                      <div style={{ flex: 1 }}>
                        {/* En-tête avec rang et type */}
                        <div
                          style={{
                            display: "flex",
                            justifyContent: "space-between",
                            alignItems: "center",
                            marginBottom: "12px",
                          }}
                        >
                          <div
                            style={{
                              fontSize: "0.75rem",
                              fontWeight: "700",
                              color: "#666",
                              textTransform: "uppercase",
                              letterSpacing: "0.5px",
                              padding: "4px 12px",
                              background: `${getTypeColor(rec.type)}20`,
                              borderRadius: "6px",
                            }}
                          >
                            #{index + 1} • {rec.type}
                          </div>
                          <div
                            style={{
                              display: "flex",
                              gap: "12px",
                              alignItems: "center",
                            }}
                          >
                            <div
                              style={{
                                fontSize: "0.8rem",
                                fontWeight: "600",
                                color: "#27ae60",
                                background: "#27ae6020",
                                padding: "4px 10px",
                                borderRadius: "6px",
                              }}
                            >
                              Efficacité: {rec.efficacite}
                            </div>
                            <div
                              style={{
                                fontSize: "0.8rem",
                                fontWeight: "600",
                                color: "#4a90e2",
                                background: "#4a90e220",
                                padding: "4px 10px",
                                borderRadius: "6px",
                              }}
                            >
                              Score IA: {rec.ai_score}
                            </div>
                          </div>
                        </div>

                        {/* Canal principal */}
                        <div
                          style={{
                            fontSize: "1.15rem",
                            fontWeight: "700",
                            color: "#2c3e50",
                            marginBottom: "10px",
                          }}
                        >
                          {rec.canal}
                        </div>

                        {/* Description */}
                        <div
                          style={{
                            fontSize: "0.95rem",
                            color: "#555",
                            lineHeight: "1.6",
                            marginBottom: "10px",
                          }}
                        >
                          💡 {rec.description}
                        </div>

                        {/* Justification */}
                        <div
                          style={{
                            fontSize: "0.88rem",
                            color: "#666",
                            lineHeight: "1.5",
                            fontStyle: "italic",
                            padding: "10px 12px",
                            background: "#f8f9fa",
                            borderRadius: "8px",
                            marginBottom: "8px",
                          }}
                        >
                          📊 {rec.justification}
                        </div>

                        {/* Source */}
                        <div
                          style={{
                            fontSize: "0.78rem",
                            color: "#7f8c8d",
                            fontWeight: "600",
                          }}
                        >
                          📚 Source: {rec.source}
                        </div>
                      </div>
                    </div>
                  </div>
                )
              )}
            </div>

            {/* Note méthodologique */}
            <div
              style={{
                marginTop: "20px",
                padding: "16px",
                background: "linear-gradient(135deg, #e3f2fd 0%, #f0f8ff 100%)",
                borderRadius: "12px",
                border: "1px solid #bbdefb",
              }}
            >
              <div
                style={{
                  fontSize: "0.85rem",
                  color: "#555",
                  lineHeight: "1.6",
                }}
              >
                <strong>🔬 Méthodologie IA :</strong> Le score d'optimisation
                est calculé en pondérant l'efficacité mesurée (70%) et la
                priorité stratégique (30%) de chaque canal pour cette tranche
                d'âge. Les données proviennent d'études INSEE 2024, du
                Baromètre du numérique et de Santé Publique France.
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default PersonaSearch;
