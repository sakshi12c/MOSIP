import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'multipart/form-data',
  },
});

export const extractText = async (file) => {
  try {
    const formData = new FormData();
    formData.append('file', file);

    const response = await api.post('/api/extract', formData);
    return response.data;
  } catch (error) {
    if (error.response) {
      throw new Error(error.response.data.detail || 'Extraction failed');
    }
    throw new Error('Network error. Please check if the backend is running.');
  }
};

export const verifyData = async (file, formDataObj) => {
  try {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('form_data', JSON.stringify(formDataObj));

    const response = await api.post('/api/verify', formData);
    return response.data;
  } catch (error) {
    if (error.response) {
      throw new Error(error.response.data.detail || 'Verification failed');
    }
    throw new Error('Network error. Please check if the backend is running.');
  }
};

export default api;