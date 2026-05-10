const API_BASE = 'http://localhost:5000/api';

async function apiGet(endpoint) {
  try {
    const response = await fetch(`${API_BASE}${endpoint}`);
    return await response.json();
  } catch (e) {
    console.error(`API GET error: ${endpoint}`, e);
    return { success: false, error: e.message };
  }
}

async function apiPost(endpoint, body) {
  try {
    const response = await fetch(`${API_BASE}${endpoint}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    });
    return await response.json();
  } catch (e) {
    console.error(`API POST error: ${endpoint}`, e);
    return { success: false, error: e.message };
  }
}

export const api = {
  getProducts: () => apiGet('/products'),
  getProduct: (id) => apiGet(`/products/${id}`),
  searchProducts: (query) => apiGet(`/search?q=${encodeURIComponent(query)}`),
  getCategories: () => apiGet('/categories'),
  createProduct: (data) => apiPost('/products', data),
  createCategory: (data) => apiPost('/categories', data),
  trackClick: (productId, clickData) => apiPost('/clicks', { product_id: productId, ...clickData })
};

export default api;