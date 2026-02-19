import React, { useEffect, useState } from "react";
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
import { fetchSentinelleNational } from "../services/api";

interface SentinelleData {
  week: number;
  year: number;
  week_num: number;
  inc: number;
  inc100: number;
}

const IncidenceChart: React.FC = () => {
  const [data, setData] = useState<SentinelleData[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [selectedYear, setSelectedYear] = useState<number | null>(null);

  useEffect(() => {
    loadData();
  }, [selectedYear]);

  const loadData = async () => {
    try {
      setLoading(true);
      const response = await fetchSentinelleNational(selectedYear);
      if (response.success) {
        setData(response.data);
      }
    } catch (err) {
      setError("Erreur lors du chargement des données");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const chartData = data.map((d) => ({
    semaine: `${d.year}-S${d.week_num}`,
    "Incidence (pour 100k)": d.inc100,
    "Cas incidents": d.inc,
  }));

  const availableYears = [...new Set(data.map((d) => d.year))].sort(
    (a, b) => b - a
  );

  if (loading) return <div className="loading">Chargement...</div>;
  if (error) return <div className="error">{error}</div>;

  return (
    <div className="chart-container">
      <div className="chart-header">
        <h2>📈 Incidence grippe (France)</h2>
        <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
          <label
            style={{ fontSize: "0.9rem", fontWeight: "600", color: "#666" }}
          >
            Année :
          </label>
          <select
            value={selectedYear || ""}
            onChange={(e) =>
              setSelectedYear(e.target.value ? parseInt(e.target.value) : null)
            }
          >
            <option value="">Toutes les années</option>
            {availableYears.map((year) => (
              <option key={year} value={year}>
                {year}
              </option>
            ))}
          </select>
        </div>
      </div>
      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" stroke="#e8e8e8" />
          <XAxis
            dataKey="semaine"
            angle={-45}
            textAnchor="end"
            height={80}
            tick={{ fill: "#666", fontSize: 11 }}
            label={{
              value: "Semaine",
              position: "insideBottom",
              offset: -10,
              style: { fill: "#666", fontWeight: 600, fontSize: 13 },
            }}
          />
          <YAxis
            tick={{ fill: "#666", fontSize: 12 }}
            label={{
              value: "Incidence (pour 100k habitants)",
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
          <Line
            type="monotone"
            dataKey="Incidence (pour 100k)"
            stroke="#667eea"
            strokeWidth={2}
            dot={{ fill: "#667eea", r: 2 }}
            activeDot={{ r: 4, fill: "#764ba2" }}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
};

export default IncidenceChart;
