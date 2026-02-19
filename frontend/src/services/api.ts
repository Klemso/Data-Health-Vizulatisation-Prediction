import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 60000, // 60 secondes pour les prédictions ML
  headers: {
    'Content-Type': 'application/json',
  },
});

// === Data endpoints ===
export const fetchSentinelleNational = async (year: number | null = null) => {
  const params = year ? { year } : {};
  const response = await api.get('/data/sentinelle/national', { params });
  return response.data;
};

export const fetchSentinelleRegions = async (regionCode = null, year = null) => {
  const params = {};
  if (regionCode) params.region_code = regionCode;
  if (year) params.year = year;
  const response = await api.get('/data/sentinelle/regions', { params });
  return response.data;
};

export const fetchUrgencesDepartements = async (deptCode = null, year = null, limit = 100) => {
  const params = { limit };
  if (deptCode) params.dept_code = deptCode;
  if (year) params.year = year;
  const response = await api.get('/data/urgences/departements', { params });
  return response.data;
};

export const fetchDepartementStats = async () => {
  const response = await api.get('/data/stats/departements');
  return response.data;
};

export const fetchAgeGroupStats = async () => {
  const response = await api.get('/data/stats/age-groups');
  return response.data;
};

// === Prediction endpoints ===
export const fetchPredictionsNextWeeks = async (nWeeks = 4) => {
  const response = await api.get('/predictions/next-weeks', {
    params: { n_weeks: nWeeks },
  });
  return response.data;
};

export const fetchRiskDepartments = async (nWeeks = 4, threshold = 75) => {
  const response = await api.get('/predictions/risk-departments', {
    params: { n_weeks: nWeeks, threshold },
  });
  return response.data;
};

export const fetchDepartmentPrediction = async (deptCode, nWeeks = 4) => {
  const response = await api.get(`/predictions/department/${deptCode}`, {
    params: { n_weeks: nWeeks },
  });
  return response.data;
};

export const fetchAgeRiskAnalysis = async () => {
  const response = await api.get('/predictions/age-risk');
  return response.data;
};

export const fetchModelInfo = async () => {
  const response = await api.get('/predictions/model-info');
  return response.data;
};

export const fetchVaccinationCoverage = async (season: string | null = null, ageGroup: string | null = null, deptName: string | null = null) => {
  const params: any = {};
  if (season) params.season = season;
  if (ageGroup) params.age_group = ageGroup;
  if (deptName) params.dept_name = deptName;
  const response = await api.get('/data/vaccination-coverage', { params });
  return response.data;
};

// === Persona Analysis endpoints ===
export const fetchDepartmentPersona = async (deptSearch: string) => {
  const response = await api.get(`/analysis/persona/${encodeURIComponent(deptSearch)}`);
  return response.data;
};

export const fetchAllDepartments = async () => {
  const response = await api.get('/analysis/departments');
  return response.data;
};

export const fetchAgeDistribution = async (deptSearch: string) => {
  const response = await api.get(`/analysis/persona/${encodeURIComponent(deptSearch)}/age-distribution`);
  return response.data;
};

export const searchDepartments = async (query: string) => {
  const response = await api.get('/analysis/search', {
    params: { q: query },
  });
  return response.data;
};

export default api;
