import React, { useEffect, useState } from "react";
import { fetchDepartementStats } from "../services/api";

interface DeptStat {
  dept_code: string;
  dept_name: string;
  avg_urgences: number;
  avg_hospit: number;
}

type SortField = "dept_code" | "dept_name" | "avg_urgences" | "avg_hospit";
type SortDirection = "asc" | "desc";

const DepartmentStatsTable: React.FC = () => {
  const [data, setData] = useState<DeptStat[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [searchTerm, setSearchTerm] = useState("");
  const [sortField, setSortField] = useState<SortField>("dept_code");
  const [sortDirection, setSortDirection] = useState<SortDirection>("asc");

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      setLoading(true);
      const response = await fetchDepartementStats();
      if (response.success) {
        setData(response.data);
      }
    } catch (err) {
      setError("Erreur lors du chargement des statistiques");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleSort = (field: SortField) => {
    if (sortField === field) {
      // Toggle direction if clicking same field
      setSortDirection(sortDirection === "asc" ? "desc" : "asc");
    } else {
      // New field, default to ascending
      setSortField(field);
      setSortDirection("asc");
    }
  };

  const filteredData = data.filter(
    (d) =>
      d.dept_name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      d.dept_code.includes(searchTerm)
  );

  // Sort the filtered data
  const sortedData = [...filteredData].sort((a, b) => {
    const aValue = a[sortField];
    const bValue = b[sortField];

    if (typeof aValue === "string" && typeof bValue === "string") {
      return sortDirection === "asc"
        ? aValue.localeCompare(bValue)
        : bValue.localeCompare(aValue);
    }

    const aNum = Number(aValue) || 0;
    const bNum = Number(bValue) || 0;
    return sortDirection === "asc" ? aNum - bNum : bNum - aNum;
  });

  // Basé sur les percentiles des données historiques :
  // Médiane: 57, 75e percentile: 447, 90e percentile: 1923, Moyenne: 657
  const getRiskLevel = (value: number) => {
    if (value > 800) return { color: "#ff4444", label: "Élevé" }; // Au-dessus de la moyenne
    if (value > 400) return { color: "#ff9944", label: "Modéré" }; // Proche du 75e percentile
    return { color: "#4caf50", label: "Faible" }; // En-dessous du 75e percentile
  };

  if (loading) return <div className="loading">Chargement...</div>;
  if (error) return <div className="error">{error}</div>;

  return (
    <div className="table-container">
      <div className="table-header">
        <h2>📋 Statistiques par département</h2>
        <input
          type="text"
          placeholder="Rechercher un département..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="search-input"
          style={{ minWidth: "300px" }}
        />
      </div>
      <div
        style={{
          marginBottom: "20px",
          padding: "16px 20px",
          background: "linear-gradient(135deg, #f0f4ff 0%, #e8f0ff 100%)",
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
          Ce tableau présente les <strong>taux moyens historiques</strong> (pour
          100 000 habitants) de passages aux urgences et d'hospitalisations pour
          grippe par département. Les pastilles colorées indiquent le niveau de
          risque :
          <span
            style={{
              display: "inline-flex",
              alignItems: "center",
              gap: "8px",
              marginLeft: "8px",
            }}
          >
            <span
              style={{
                width: "8px",
                height: "8px",
                backgroundColor: "#4caf50",
                borderRadius: "50%",
                display: "inline-block",
              }}
            ></span>
            <strong>Faible</strong> (&lt;400),
          </span>
          <span
            style={{
              display: "inline-flex",
              alignItems: "center",
              gap: "8px",
              marginLeft: "8px",
            }}
          >
            <span
              style={{
                width: "8px",
                height: "8px",
                backgroundColor: "#ff9944",
                borderRadius: "50%",
                display: "inline-block",
              }}
            ></span>
            <strong>Modéré</strong> (400-800),
          </span>
          <span
            style={{
              display: "inline-flex",
              alignItems: "center",
              gap: "8px",
              marginLeft: "8px",
            }}
          >
            <span
              style={{
                width: "8px",
                height: "8px",
                backgroundColor: "#ff4444",
                borderRadius: "50%",
                display: "inline-block",
              }}
            ></span>
            <strong>Élevé</strong> (&gt;800).
          </span>
          Cliquez sur les en-têtes de colonne pour trier.
        </p>
      </div>
      <div className="table-wrapper">
        <table className="stats-table">
          <thead>
            <tr>
              <th
                onClick={() => handleSort("dept_code")}
                style={{ cursor: "pointer", userSelect: "none" }}
                title="Cliquer pour trier"
              >
                Code{" "}
                {sortField === "dept_code" &&
                  (sortDirection === "asc" ? "↑" : "↓")}
              </th>
              <th
                onClick={() => handleSort("dept_name")}
                style={{ cursor: "pointer", userSelect: "none" }}
                title="Cliquer pour trier"
              >
                Département{" "}
                {sortField === "dept_name" &&
                  (sortDirection === "asc" ? "↑" : "↓")}
              </th>
              <th
                onClick={() => handleSort("avg_urgences")}
                style={{ cursor: "pointer", userSelect: "none" }}
                title="Cliquer pour trier"
              >
                Taux urgences moyen{" "}
                {sortField === "avg_urgences" &&
                  (sortDirection === "asc" ? "↑" : "↓")}
              </th>
              <th
                onClick={() => handleSort("avg_hospit")}
                style={{ cursor: "pointer", userSelect: "none" }}
                title="Cliquer pour trier"
              >
                Taux hospit. moyen{" "}
                {sortField === "avg_hospit" &&
                  (sortDirection === "asc" ? "↑" : "↓")}
              </th>
            </tr>
          </thead>
          <tbody>
            {sortedData.map((dept) => {
              const hasUrgencesData =
                dept.avg_urgences !== null && dept.avg_urgences !== undefined;
              const hasHospitData =
                dept.avg_hospit !== null && dept.avg_hospit !== undefined;

              const urgencesRisk = getRiskLevel(dept.avg_urgences || 0);
              const hospitRisk = getRiskLevel(dept.avg_hospit || 0);

              return (
                <tr key={dept.dept_code}>
                  <td style={{ fontWeight: "700", color: "#667eea" }}>
                    {dept.dept_code}
                  </td>
                  <td style={{ fontWeight: "600" }}>{dept.dept_name}</td>
                  <td>
                    <span
                      style={{
                        display: "flex",
                        alignItems: "center",
                        gap: "8px",
                      }}
                    >
                      {hasUrgencesData && (
                        <span
                          style={{
                            width: "8px",
                            height: "8px",
                            borderRadius: "50%",
                            backgroundColor: urgencesRisk.color,
                            display: "inline-block",
                          }}
                        ></span>
                      )}
                      {hasUrgencesData ? dept.avg_urgences.toFixed(2) : "N/A"}
                    </span>
                  </td>
                  <td>
                    <span
                      style={{
                        display: "flex",
                        alignItems: "center",
                        gap: "8px",
                      }}
                    >
                      {hasHospitData && (
                        <span
                          style={{
                            width: "8px",
                            height: "8px",
                            borderRadius: "50%",
                            backgroundColor: hospitRisk.color,
                            display: "inline-block",
                          }}
                        ></span>
                      )}
                      {hasHospitData ? dept.avg_hospit.toFixed(2) : "N/A"}
                    </span>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default DepartmentStatsTable;
