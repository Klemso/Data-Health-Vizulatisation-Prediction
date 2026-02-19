import React, { useEffect, useState } from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Cell,
} from "recharts";
import { fetchRiskDepartments } from "../services/api";

interface RiskDept {
  dept_code: string;
  avg_predicted_rate: number;
  max_predicted_rate: number;
}

const RiskDepartmentsChart: React.FC = () => {
  const [data, setData] = useState<RiskDept[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [nWeeks, setNWeeks] = useState(4);

  // Mapping des codes département vers les noms
  const deptNames: { [key: string]: string } = {
    "01": "Ain",
    "02": "Aisne",
    "03": "Allier",
    "04": "Alpes-de-Haute-Provence",
    "05": "Hautes-Alpes",
    "06": "Alpes-Maritimes",
    "07": "Ardèche",
    "08": "Ardennes",
    "09": "Ariège",
    "10": "Aube",
    "11": "Aude",
    "12": "Aveyron",
    "13": "Bouches-du-Rhône",
    "14": "Calvados",
    "15": "Cantal",
    "16": "Charente",
    "17": "Charente-Maritime",
    "18": "Cher",
    "19": "Corrèze",
    "21": "Côte-d'Or",
    "22": "Côtes-d'Armor",
    "23": "Creuse",
    "24": "Dordogne",
    "25": "Doubs",
    "26": "Drôme",
    "27": "Eure",
    "28": "Eure-et-Loir",
    "29": "Finistère",
    "2A": "Corse-du-Sud",
    "2B": "Haute-Corse",
    "30": "Gard",
    "31": "Haute-Garonne",
    "32": "Gers",
    "33": "Gironde",
    "34": "Hérault",
    "35": "Ille-et-Vilaine",
    "36": "Indre",
    "37": "Indre-et-Loire",
    "38": "Isère",
    "39": "Jura",
    "40": "Landes",
    "41": "Loir-et-Cher",
    "42": "Loire",
    "43": "Haute-Loire",
    "44": "Loire-Atlantique",
    "45": "Loiret",
    "46": "Lot",
    "47": "Lot-et-Garonne",
    "48": "Lozère",
    "49": "Maine-et-Loire",
    "50": "Manche",
    "51": "Marne",
    "52": "Haute-Marne",
    "53": "Mayenne",
    "54": "Meurthe-et-Moselle",
    "55": "Meuse",
    "56": "Morbihan",
    "57": "Moselle",
    "58": "Nièvre",
    "59": "Nord",
    "60": "Oise",
    "61": "Orne",
    "62": "Pas-de-Calais",
    "63": "Puy-de-Dôme",
    "64": "Pyrénées-Atlantiques",
    "65": "Hautes-Pyrénées",
    "66": "Pyrénées-Orientales",
    "67": "Bas-Rhin",
    "68": "Haut-Rhin",
    "69": "Rhône",
    "70": "Haute-Saône",
    "71": "Saône-et-Loire",
    "72": "Sarthe",
    "73": "Savoie",
    "74": "Haute-Savoie",
    "75": "Paris",
    "76": "Seine-Maritime",
    "77": "Seine-et-Marne",
    "78": "Yvelines",
    "79": "Deux-Sèvres",
    "80": "Somme",
    "81": "Tarn",
    "82": "Tarn-et-Garonne",
    "83": "Var",
    "84": "Vaucluse",
    "85": "Vendée",
    "86": "Vienne",
    "87": "Haute-Vienne",
    "88": "Vosges",
    "89": "Yonne",
    "90": "Territoire de Belfort",
    "91": "Essonne",
    "92": "Hauts-de-Seine",
    "93": "Seine-Saint-Denis",
    "94": "Val-de-Marne",
    "95": "Val-d'Oise",
    "971": "Guadeloupe",
    "972": "Martinique",
    "973": "Guyane",
    "974": "La Réunion",
    "976": "Mayotte",
  };

  useEffect(() => {
    loadData();
  }, [nWeeks]);

  const loadData = async () => {
    try {
      setLoading(true);
      const response = await fetchRiskDepartments(nWeeks, 75);
      if (response.success) {
        // Prendre les 15 premiers départements
        setData(response.risk_departments.slice(0, 15));
      }
    } catch (err) {
      setError("Erreur lors du chargement des prédictions");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const chartData = data.map((d) => ({
    département: deptNames[d.dept_code] || d.dept_code,
    code: d.dept_code,
    "Taux moyen prédit": d.avg_predicted_rate.toFixed(1),
    "Taux max prédit": d.max_predicted_rate.toFixed(1),
  }));

  const getColor = (index: number) => {
    if (index < 5) return "#ff4444"; // Rouge pour top 5
    if (index < 10) return "#ff9944"; // Orange pour 5-10
    return "#ffdd44"; // Jaune pour le reste
  };

  if (loading) {
    return (
      <div
        className="chart-container"
        style={{
          minHeight: "500px",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        <div
          style={{
            textAlign: "center",
            padding: "40px",
            background: "linear-gradient(135deg, #fff8f0 0%, #fff5eb 100%)",
            borderRadius: "20px",
            boxShadow: "0 8px 32px rgba(255, 153, 68, 0.15)",
            maxWidth: "400px",
          }}
        >
          <div
            style={{
              width: "50px",
              height: "50px",
              margin: "0 auto 24px",
              border: "4px solid #f0f0f0",
              borderTop: "4px solid #ff6b35",
              borderRadius: "50%",
              animation: "spin 1s linear infinite",
            }}
          ></div>
          <h3
            style={{
              color: "#ff6b35",
              marginBottom: "12px",
              fontSize: "1.2rem",
              fontWeight: "600",
            }}
          >
            Calcul des prédictions
          </h3>
          <p
            style={{
              color: "#666",
              fontSize: "0.9rem",
              margin: 0,
            }}
          >
            Analyse des 101 départements en cours...
          </p>
        </div>
      </div>
    );
  }

  if (error) return <div className="error">{error}</div>;

  return (
    <div className="chart-container">
      <div className="chart-header">
        <h2>⚠️ Départements à risque</h2>
      </div>
      <div
        style={{
          marginBottom: "20px",
          padding: "16px 20px",
          background: "linear-gradient(135deg, #fff8f0 0%, #fff5eb 100%)",
          borderLeft: "4px solid #ff9944",
          borderRadius: "12px",
          fontSize: "0.95rem",
          color: "#444",
          lineHeight: "1.7",
          fontWeight: "500",
          boxShadow: "0 2px 8px rgba(255, 153, 68, 0.1)",
        }}
      >
        <p style={{ margin: 0 }}>
          📊 Ce graphique présente les{" "}
          <strong style={{ color: "#ff6b35" }}>15 départements</strong> avec les
          prédictions de taux de passages aux urgences pour grippe les plus
          élevés. Les départements sont classés par ordre décroissant de risque
          sur la période sélectionnée.
        </p>
      </div>
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: "10px",
          marginBottom: "20px",
        }}
      >
        <label style={{ fontSize: "0.9rem", fontWeight: "600", color: "#666" }}>
          Prédiction sur :
        </label>
        <select
          value={nWeeks}
          onChange={(e) => setNWeeks(parseInt(e.target.value))}
        >
          <option value={2}>2 semaines</option>
          <option value={4}>4 semaines</option>
          <option value={6}>6 semaines</option>
          <option value={8}>8 semaines</option>
        </select>
      </div>
      <ResponsiveContainer width="100%" height={450}>
        <BarChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" stroke="#e8e8e8" />
          <XAxis
            dataKey="département"
            tick={{ fill: "#666", fontSize: 11, fontWeight: 500 }}
            angle={-45}
            textAnchor="end"
            height={120}
            interval={0}
          />
          <YAxis
            label={{
              value: "Taux pour 100k",
              angle: -90,
              position: "insideLeft",
              style: { fill: "#666", fontWeight: 600 },
            }}
            tick={{ fill: "#666", fontSize: 12 }}
          />
          <Tooltip />
          <Bar dataKey="Taux moyen prédit" radius={[8, 8, 0, 0]}>
            {chartData.map((_entry, index) => (
              <Cell key={`cell-${index}`} fill={getColor(index)} />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
      <div className="risk-info">
        <p
          style={{
            display: "flex",
            alignItems: "center",
            gap: "20px",
            flexWrap: "wrap",
            justifyContent: "center",
          }}
        >
          <span style={{ display: "flex", alignItems: "center", gap: "8px" }}>
            <span
              style={{
                width: "12px",
                height: "12px",
                backgroundColor: "#ff4444",
                borderRadius: "50%",
                display: "inline-block",
              }}
            ></span>
            <strong>Top 5 : Risque élevé</strong>
          </span>
          <span style={{ display: "flex", alignItems: "center", gap: "8px" }}>
            <span
              style={{
                width: "12px",
                height: "12px",
                backgroundColor: "#ff9944",
                borderRadius: "50%",
                display: "inline-block",
              }}
            ></span>
            <strong>6-10 : Risque modéré</strong>
          </span>
          <span style={{ display: "flex", alignItems: "center", gap: "8px" }}>
            <span
              style={{
                width: "12px",
                height: "12px",
                backgroundColor: "#ffdd44",
                borderRadius: "50%",
                display: "inline-block",
              }}
            ></span>
            <strong>11+ : Risque faible</strong>
          </span>
        </p>
      </div>
    </div>
  );
};

export default RiskDepartmentsChart;
