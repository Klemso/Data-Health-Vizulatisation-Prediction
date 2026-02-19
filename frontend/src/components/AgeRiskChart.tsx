import React, { useEffect, useState } from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";
import { fetchAgeRiskAnalysis } from "../services/api";

interface AgeRisk {
  age_group: string;
  avg_urgences: number;
  avg_hospit: number;
  risk_score: number;
}

const AgeRiskChart: React.FC = () => {
  const [data, setData] = useState<AgeRisk[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      setLoading(true);
      const response = await fetchAgeRiskAnalysis();
      if (response.success) {
        setData(response.age_risk_analysis);
      }
    } catch (err) {
      setError("Erreur lors du chargement de l'analyse par âge");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const chartData = data.map((d) => ({
    "Tranche d'âge": d.age_group,
    "Taux hospit.": d.avg_hospit.toFixed(1),
    "Taux urgences": d.avg_urgences.toFixed(1),
    "Score risque": d.risk_score.toFixed(0),
  }));

  if (loading) return <div className="loading">Chargement...</div>;
  if (error) return <div className="error">{error}</div>;

  return (
    <div className="chart-container">
      <div className="chart-header">
        <h2>👥 Risque par tranche d'âge</h2>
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
          👴👶 Ce graphique présente les{" "}
          <strong style={{ color: "#667eea" }}>taux moyens historiques</strong>{" "}
          de passages aux urgences et d'hospitalisations pour grippe par tranche
          d'âge (pour 100 000 habitants). Ces moyennes calculées sur{" "}
          <strong style={{ color: "#667eea" }}>
            l'ensemble des données disponibles
          </strong>{" "}
          permettent d'identifier les groupes d'âge les plus vulnérables
          nécessitant une priorité vaccinale.
        </p>
      </div>
      <ResponsiveContainer width="100%" height={350}>
        <BarChart data={chartData} layout="vertical">
          <CartesianGrid strokeDasharray="3 3" stroke="#e8e8e8" />
          <XAxis type="number" tick={{ fill: "#666", fontSize: 12 }} />
          <YAxis
            dataKey="Tranche d'âge"
            type="category"
            width={120}
            tick={{ fill: "#666", fontSize: 12, fontWeight: 500 }}
          />
          <Tooltip />
          <Legend wrapperStyle={{ paddingTop: "20px", fontWeight: 500 }} />
          <Bar dataKey="Taux hospit." fill="#ff7c7c" radius={[0, 8, 8, 0]} />
          <Bar dataKey="Taux urgences" fill="#667eea" radius={[0, 8, 8, 0]} />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
};

export default AgeRiskChart;
