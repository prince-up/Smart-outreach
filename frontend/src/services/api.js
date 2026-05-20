import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
});

// Add token to requests
apiClient.interceptors.request.use(config => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle errors
apiClient.interceptors.response.use(
  response => response,
  error => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export const authAPI = {
  register: (data) => apiClient.post('/auth/register', data),
  login: (data) => apiClient.post('/auth/login', data),
  getMe: () => apiClient.get('/auth/me'),
  logout: () => apiClient.post('/auth/logout')
};

export const userAPI = {
  getProfile: () => apiClient.get('/users/profile'),
  updateProfile: (data) => apiClient.put('/users/profile', data),
  getSettings: () => apiClient.get('/users/settings'),
  updateSettings: (data) => apiClient.put('/users/settings', data)
};

export const contactAPI = {
  getAll: (skip = 0, limit = 50) => apiClient.get('/hr-contacts', { params: { skip, limit } }),
  get: (id) => apiClient.get(`/hr-contacts/${id}`),
  create: (data) => apiClient.post('/hr-contacts', data),
  update: (id, data) => apiClient.put(`/hr-contacts/${id}`, data),
  delete: (id) => apiClient.delete(`/hr-contacts/${id}`),
  search: (query) => apiClient.get('/hr-contacts/search', { params: { q: query } }),
  uploadCSV: (file) => {
    const formData = new FormData();
    formData.append('file', file);
    return apiClient.post('/hr-contacts/upload/csv', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
  }
};

export const emailAPI = {
  send: (data) => apiClient.post('/emails/send', data),
  getLogs: (skip = 0, limit = 50) => apiClient.get('/emails/logs', { params: { skip, limit } }),
  getAnalytics: () => apiClient.get('/emails/analytics'),
  getDefaultTemplates: () => apiClient.get('/emails/templates/default'),
  generateEmail: (data) => apiClient.post('/emails/generate', data)
};

export default apiClient;
