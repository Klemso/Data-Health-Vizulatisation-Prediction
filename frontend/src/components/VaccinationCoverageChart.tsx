import React, { useEffect, useState, useRef } from "react";
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";
import { fetchVaccinationCoverage } from "../services/api";

interface VaccinationData {
  dept_name: string;
  season: string;
  age_group: string;
  coverage_pct: number;
}

interface ApiResponse {
  success: boolean;
  data: VaccinationData[];
  count: number;
  filters: {
    seasons: string[];
    age_groups: string[];
    departments: string[];
  };
}

const VaccinationCoverageChart: React.FC = () => {
  const [data, setData] = useState<VaccinationData[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [selectedAgeGroup, setSelectedAgeGroup] = useState<string>("Total");
  const [selectedDepartments, setSelectedDepartments] = useState<string[]>([]);
  const [searchTerm, setSearchTerm] = useState("");
  const [availableAgeGroups, setAvailableAgeGroups] = useState<string[]>([]);
  const [availableDepartments, setAvailableDepartments] = useState<string[]>([]);
  const [isDropdownOpen, setIsDropdownOpen] = useState(false);
  const dropdownRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const loadData = async () => {
      try {
        setLoading(true);
        setError(null);
        
        const response: ApiResponse = await fetchVaccinationCoverage(
          null,
          null,
          null
        );

        if (response.success) {
          setData(response.data);
          setAvailableAgeGroups(response.filters.age_groups);
          setAvailableDepartments(response.filters.departments.sort());
          
          // Pre-select some major departments
          const defaultDepts = [
            "Paris", "Hauts-de-Seine", "Seine-Saint-Denis", 
            "Val-de-Marne", "Rhône", "Nord", "Bouches-du-Rhône"
          ].filter(dept => response.filters.departments.includes(dept));
          
          setSelectedDepartments(defaultDepts);
        } else {
          setError("Erreur lors du chargement des données de couverture vaccinale");
        }
      } catch (err) {
        console.error("Error loading vaccination coverage data:", err);
        setError("Erreur lors du chargement des données de couverture vaccinale");
      } finally {
        setLoading(false);
      }
    };

    loadData();
  }, []);

  // Close dropdown when clicking outside
  useEffect(() => {
    const handleClickOutside = (event: MouseEvent) => {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target as Node)) {
        setIsDropdownOpen(false);
      }
    };

    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  // Transform data for chart
  const getChartData = () => {
    if (!data.length) return [];

    // Filter by selected age group and departments
    const filteredData = data.filter(
      item => 
        item.age_group === selectedAgeGroup &&
        selectedDepartments.includes(item.dept_name)
    );

    // Group by season
    const grouped = filteredData.reduce((acc, item) => {
      if (!acc[item.season]) {
        acc[item.season] = { season: item.season };
      }
      acc[item.season][item.dept_name] = item.coverage_pct;
      return acc;
    }, {} as Record<string, any>);

    // Sort by season
    return Object.values(grouped).sort((a: any, b: any) => 
      a.season.localeCompare(b.season)
    );
  };

  const toggleDepartment = (dept: string) => {
    setSelectedDepartments(prev => 
      prev.includes(dept)
        ? prev.filter(d => d !== dept)
        : [...prev, dept]
    );
  };

  const filteredDepartments = availableDepartments.filter(dept =>
    dept.toLowerCase().includes(searchTerm.toLowerCase())
  );

  const chartData = getChartData();
  
  // Color palette for lines (matching the app's gradient theme)
  const colors = [
    "#667eea", "#764ba2", "#8884d8", "#82ca9d", "#ffc658", 
    "#ff7c7c", "#8dd1e1", "#d084d0", "#ffb347", "#66b3ff",
    "#99ff99", "#ffcc99", "#ff99cc", "#c2c2f0", "#ffb3e6",
    "#c2f0c2", "#ffd9b3", "#b3d9ff", "#e6b3ff", "#b3ffb3"
  ];

  if (loading) {
    return <div className="loading">Chargement des données de couverture vaccinale</div>;
  }

  if (error) {
    return <div className="error">{error}</div>;
  }

  return (
    <div className="chart-container">
      <div className="chart-header">
        <h2>💉 Couverture Vaccinale Grippe</h2>
        
        {/* Age Group Filter */}
        <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
          <label style={{ fontSize: "0.9rem", fontWeight: "600", color: "#666" }}>
            Groupe d'âge :
          </label>
          <select
            value={selectedAgeGroup}
            onChange={(e) => setSelectedAgeGroup(e.target.value)}
          >
            {availableAgeGroups.map((group) => (
              <option key={group} value={group}>
                {group}
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Info Box */}
      <div
        style={{
          marginBottom: "20px",
          padding: "16px 20px",
          background: "linear-gradient(135deg, #f8f9ff 0%, #f0f2ff 100%)",
          borderLeft: "4px solid #667eea",
          borderRadius: "12px",
          fontSize: "0.95rem",
          color: "#444",
          lineHeight: "1.7",
          fontWeight: "500",
          boxShadow: "0 2px 8px rgba(102, 126, 234, 0.1)",
        }}
      >
        <p style={{ margin: 0 }}>
          📊 Visualisation de l'évolution de la couverture vaccinale contre la grippe
          par département sur <strong style={{ color: "#667eea" }}>8 saisons</strong> (2016-2024).
          Sélectionnez jusqu'à 20 départements parmi les{" "}
          <strong style={{ color: "#667eea" }}>101 disponibles</strong>.
        </p>
      </div>

      {/* Department Multi-Select Dropdown */}
      <div style={{ marginBottom: "20px", position: "relative" }} ref={dropdownRef}>
        <div style={{ display: "flex", alignItems: "center", gap: "10px", marginBottom: "8px" }}>
          <label style={{ fontSize: "0.9rem", fontWeight: "600", color: "#666" }}>
            Départements :
          </label>
          <span style={{ fontSize: "0.85rem", color: "#999", fontWeight: "500" }}>
            ({selectedDepartments.length} sélectionné{selectedDepartments.length > 1 ? 's' : ''})
          </span>
        </div>
        
        {/* Dropdown trigger */}
        <div
          onClick={() => setIsDropdownOpen(!isDropdownOpen)}
          style={{
            padding: "12px 18px",
            border: "2px solid #e8e8e8",
            borderRadius: "12px",
            background: isDropdownOpen ? "white" : "#fafafa",
            cursor: "pointer",
            transition: "all 0.3s ease",
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            minHeight: "48px",
            boxShadow: isDropdownOpen ? "0 4px 12px rgba(102, 126, 234, 0.15)" : "none",
            borderColor: isDropdownOpen ? "#667eea" : "#e8e8e8",
          }}
        >
          <div style={{ 
            flex: 1, 
            display: "flex", 
            flexWrap: "wrap", 
            gap: "6px",
            maxHeight: "120px",
            overflowY: "auto"
          }}>
            {selectedDepartments.length > 0 ? (
              selectedDepartments.slice(0, 5).map(dept => (
                <span
                  key={dept}
                  style={{
                    padding: "4px 10px",
                    background: "linear-gradient(135deg, #667eea, #764ba2)",
                    color: "white",
                    borderRadius: "6px",
                    fontSize: "0.85rem",
                    fontWeight: "600",
                    display: "inline-flex",
                    alignItems: "center",
                    gap: "6px",
                  }}
                  onClick={(e) => {
                    e.stopPropagation();
                    toggleDepartment(dept);
                  }}
                >
                  {dept}
                  <span style={{ cursor: "pointer", fontSize: "1rem" }}>×</span>
                </span>
              ))
            ) : (
              <span style={{ color: "#999", fontSize: "0.95rem" }}>
                Sélectionnez des départements...
              </span>
            )}
            {selectedDepartments.length > 5 && (
              <span style={{ 
                color: "#667eea", 
                fontSize: "0.85rem", 
                fontWeight: "600",
                padding: "4px 0"
              }}>
                +{selectedDepartments.length - 5} autre{selectedDepartments.length - 5 > 1 ? 's' : ''}
              </span>
            )}
          </div>
          <span style={{ 
            fontSize: "1.2rem", 
            color: "#666",
            transition: "transform 0.3s ease",
            transform: isDropdownOpen ? "rotate(180deg)" : "rotate(0deg)"
          }}>
            ▼
          </span>
        </div>

        {/* Dropdown menu */}
        {isDropdownOpen && (
          <div
            style={{
              position: "absolute",
              top: "100%",
              left: 0,
              right: 0,
              marginTop: "8px",
              background: "white",
              border: "2px solid #667eea",
              borderRadius: "12px",
              boxShadow: "0 8px 24px rgba(102, 126, 234, 0.2)",
              zIndex: 1000,
              maxHeight: "400px",
              display: "flex",
              flexDirection: "column",
            }}
          >
            {/* Search input */}
            <div style={{ padding: "12px", borderBottom: "1px solid #f0f0f0" }}>
              <input
                type="text"
                placeholder="🔍 Rechercher un département..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="search-input"
                style={{
                  width: "100%",
                  padding: "10px 14px",
                  border: "2px solid #e8e8e8",
                  borderRadius: "8px",
                  fontSize: "0.9rem",
                  minWidth: "auto",
                }}
                onClick={(e) => e.stopPropagation()}
              />
            </div>

            {/* Quick actions */}
            <div style={{ 
              padding: "8px 12px", 
              display: "flex", 
              gap: "8px",
              borderBottom: "1px solid #f0f0f0",
              background: "#fafbff"
            }}>
              <button
                onClick={(e) => {
                  e.stopPropagation();
                  setSelectedDepartments(availableDepartments);
                }}
                style={{
                  flex: 1,
                  padding: "6px 12px",
                  fontSize: "0.85rem",
                  fontWeight: "600",
                  background: "linear-gradient(135deg, #667eea, #764ba2)",
                  color: "white",
                  border: "none",
                  borderRadius: "6px",
                  cursor: "pointer",
                  transition: "transform 0.2s ease",
                }}
                onMouseEnter={(e) => e.currentTarget.style.transform = "scale(1.02)"}
                onMouseLeave={(e) => e.currentTarget.style.transform = "scale(1)"}
              >
                ✓ Tout sélectionner
              </button>
              <button
                onClick={(e) => {
                  e.stopPropagation();
                  setSelectedDepartments([]);
                }}
                style={{
                  flex: 1,
                  padding: "6px 12px",
                  fontSize: "0.85rem",
                  fontWeight: "600",
                  background: "#f5f5f5",
                  color: "#666",
                  border: "1px solid #e8e8e8",
                  borderRadius: "6px",
                  cursor: "pointer",
                  transition: "all 0.2s ease",
                }}
                onMouseEnter={(e) => {
                  e.currentTarget.style.background = "#ff4444";
                  e.currentTarget.style.color = "white";
                  e.currentTarget.style.borderColor = "#ff4444";
                }}
                onMouseLeave={(e) => {
                  e.currentTarget.style.background = "#f5f5f5";
                  e.currentTarget.style.color = "#666";
                  e.currentTarget.style.borderColor = "#e8e8e8";
                }}
              >
                × Tout désélectionner
              </button>
            </div>

            {/* Department list */}
            <div style={{ 
              overflowY: "auto", 
              maxHeight: "280px",
              padding: "8px"
            }}>
              {filteredDepartments.length > 0 ? (
                filteredDepartments.map((dept) => {
                  const isSelected = selectedDepartments.includes(dept);
                  return (
                    <div
                      key={dept}
                      onClick={(e) => {
                        e.stopPropagation();
                        toggleDepartment(dept);
                      }}
                      style={{
                        padding: "10px 14px",
                        cursor: "pointer",
                        background: isSelected ? "linear-gradient(90deg, #f8f9ff 0%, #ffffff 100%)" : "white",
                        borderRadius: "8px",
                        marginBottom: "4px",
                        display: "flex",
                        alignItems: "center",
                        gap: "10px",
                        transition: "all 0.2s ease",
                        border: isSelected ? "1px solid #667eea" : "1px solid transparent",
                      }}
                      onMouseEnter={(e) => {
                        if (!isSelected) {
                          e.currentTarget.style.background = "#fafbff";
                        }
                      }}
                      onMouseLeave={(e) => {
                        if (!isSelected) {
                          e.currentTarget.style.background = "white";
                        }
                      }}
                    >
                      <input
                        type="checkbox"
                        checked={isSelected}
                        readOnly
                        style={{
                          width: "18px",
                          height: "18px",
                          cursor: "pointer",
                          accentColor: "#667eea",
                        }}
                      />
                      <span style={{
                        fontSize: "0.9rem",
                        fontWeight: isSelected ? "600" : "500",
                        color: isSelected ? "#667eea" : "#333",
                      }}>
                        {dept}
                      </span>
                    </div>
                  );
                })
              ) : (
                <div style={{ 
                  padding: "20px", 
                  textAlign: "center", 
                  color: "#999",
                  fontSize: "0.9rem"
                }}>
                  Aucun département trouvé
                </div>
              )}
            </div>
          </div>
        )}
      </div>

      {/* Chart */}
      {selectedDepartments.length > 0 ? (
        <ResponsiveContainer width="100%" height={400}>
          <LineChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#e8e8e8" />
            <XAxis 
              dataKey="season"
              angle={-45}
              textAnchor="end"
              height={100}
              tick={{ fill: "#666", fontSize: 11 }}
              label={{
                value: "Saison",
                position: "insideBottom",
                offset: -10,
                style: { fill: "#666", fontWeight: 600, fontSize: 13 },
              }}
            />
            <YAxis 
              domain={[0, 100]}
              tick={{ fill: "#666", fontSize: 12 }}
              label={{
                value: "Couverture vaccinale (%)",
                angle: -90,
                position: "insideLeft",
                offset: 10,
                style: {
                  fill: "#666",
                  fontWeight: 600,
                  fontSize: 13,
                  textAnchor: "middle",
                },
              }}
            />
            <Tooltip />
            <Legend wrapperStyle={{ paddingTop: "10px", fontWeight: 500 }} />
            {selectedDepartments.map((dept, index) => (
              <Line
                key={dept}
                type="monotone"
                dataKey={dept}
                stroke={colors[index % colors.length]}
                strokeWidth={2}
                name={dept}
                dot={{ fill: colors[index % colors.length], r: 2 }}
                activeDot={{ r: 4, fill: colors[index % colors.length] }}
              />
            ))}
          </LineChart>
        </ResponsiveContainer>
      ) : (
        <div style={{
          textAlign: "center",
          padding: "60px 20px",
          color: "#999",
          fontSize: "1rem",
          background: "linear-gradient(135deg, #f8f9ff 0%, #f0f2ff 100%)",
          borderRadius: "12px",
          border: "2px dashed #d0d0d0",
        }}>
          <div style={{ fontSize: "3rem", marginBottom: "16px" }}>📊</div>
          <p style={{ margin: 0, fontWeight: 500 }}>
            Veuillez sélectionner au moins un département pour afficher le graphique
          </p>
        </div>
      )}

      {/* Info footer */}
      <div className="age-info" style={{ marginTop: "20px" }}>
        <p style={{ 
          display: "flex", 
          alignItems: "center", 
          justifyContent: "space-between",
          flexWrap: "wrap",
          gap: "12px"
        }}>
          <span>
            📍 <strong>{selectedDepartments.length}</strong> département{selectedDepartments.length > 1 ? 's' : ''} 
            {' '}sur <strong>{availableDepartments.length}</strong> disponibles
          </span>
          <span>
            👥 Groupe d'âge: <strong style={{ color: "#667eea" }}>{selectedAgeGroup}</strong>
          </span>
        </p>
      </div>
    </div>
  );
};

export default VaccinationCoverageChart;
