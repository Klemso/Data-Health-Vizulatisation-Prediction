import IncidenceChart from "./components/IncidenceChart";
import RiskDepartmentsChart from "./components/RiskDepartmentsChart";
import AgeRiskChart from "./components/AgeRiskChart";
import DepartmentStatsTable from "./components/DepartmentStatsTable";
import VaccinationCoverageChart from "./components/VaccinationCoverageChart";
import PersonaSearch from "./components/PersonaSearch";
import "./App.css";

function App() {
  return (
    <div className="App">
      <header className="app-header">
        <h1>🏥 Dashboard Vaccination Grippe</h1>
        <p className="subtitle">
          Prédiction des besoins et analyse des risques par département et
          tranche d'âge
        </p>
      </header>

      <main className="dashboard">
        <section className="dashboard-row">
          <div className="dashboard-item full-width">
            <IncidenceChart />
          </div>
        </section>

        <section className="dashboard-row">
          <div className="dashboard-item">
            <RiskDepartmentsChart />
          </div>
          <div className="dashboard-item">
            <AgeRiskChart />
          </div>
        </section>

        <section className="dashboard-row">
          <div className="dashboard-item full-width">
            <PersonaSearch />
          </div>
        </section>

        <section className="dashboard-row">
          <div className="dashboard-item full-width">
            <VaccinationCoverageChart />
          </div>
        </section>

        <section className="dashboard-row">
          <div className="dashboard-item full-width">
            <DepartmentStatsTable />
          </div>
        </section>
      </main>

      <footer className="app-footer">
        <p>
          📊 Données : Sentinelles, ODiSSE SPF, IQVIA | 🤖 Machine Learning :
          Random Forest
        </p>
      </footer>
    </div>
  );
}

export default App;
