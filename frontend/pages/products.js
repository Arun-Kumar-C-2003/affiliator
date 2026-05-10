import { createProductCard, renderProductListLoading } from '../components/ui/product-card/product-card.js';

const API_BASE = 'http://localhost:5000/api';

let allProducts = [];
let allCategories = [];

async function fetchCategories() {
  try {
    const response = await fetch(`${API_BASE}/categories`);
    const data = await response.json();
    return data.success ? data.data : [];
  } catch (error) {
    console.error('Error fetching categories:', error);
    return [];
  }
}

async function fetchProducts() {
  try {
    const response = await fetch(`${API_BASE}/products`);
    const data = await response.json();
    return data.success ? data.data : [];
  } catch (error) {
    console.error('Error fetching products:', error);
    return [];
  }
}

function renderCategories(categories) {
  const select = document.getElementById('category-filter');
  if (!select) return;
  
  const currentValue = select.value;
  select.innerHTML = '<option value="">All Categories</option>';
  
  categories.forEach(category => {
    const option = document.createElement('option');
    option.value = category._id;
    option.textContent = category.name;
    select.appendChild(option);
  });
  
  select.value = currentValue;
}

function applyFilters(products) {
  const categoryFilter = document.getElementById('category-filter')?.value || '';
  const priceFilter = document.getElementById('price-filter')?.value || '';
  const sortFilter = document.getElementById('sort-filter')?.value || '';
  
  let filtered = [...products];
  
  if (categoryFilter) {
    filtered = filtered.filter(p => p.category_id === categoryFilter);
  }
  
  if (priceFilter) {
    if (priceFilter === '5000+') {
      filtered = filtered.filter(p => p.price >= 5000);
    } else {
      const [min, max] = priceFilter.split('-').map(Number);
      filtered = filtered.filter(p => p.price >= min && p.price <= max);
    }
  }
  
  if (sortFilter) {
    if (sortFilter === 'price-asc') {
      filtered.sort((a, b) => (a.price || 0) - (b.price || 0));
    } else if (sortFilter === 'price-desc') {
      filtered.sort((a, b) => (b.price || 0) - (a.price || 0));
    } else if (sortFilter === 'rating-desc') {
      filtered.sort((a, b) => (b.rating || 0) - (a.rating || 0));
    }
  }
  
  return filtered;
}

function renderProducts(products) {
  const container = document.getElementById('products-grid');
  const countEl = document.getElementById('products-count');
  const titleEl = document.getElementById('products-title');
  
  if (!container) return;
  
  if (products.length === 0) {
    container.innerHTML = '<div class="empty-state"><p>No products found</p></div>';
    if (countEl) countEl.textContent = '';
    return;
  }
  
  const categoryFilter = document.getElementById('category-filter')?.value;
  const category = allCategories.find(c => c._id === categoryFilter);
  
  if (titleEl) {
    titleEl.textContent = category ? category.name : 'All Products';
  }
  
  if (countEl) {
    countEl.textContent = `${products.length} products`;
  }
  
  const fragment = document.createDocumentFragment();
  products.forEach(product => {
    fragment.appendChild(createProductCard(product));
  });
  
  container.innerHTML = '';
  container.appendChild(fragment);
}

function handleFilterChange() {
  const filtered = applyFilters(allProducts);
  renderProducts(filtered);
}

function getUrlParam(name) {
  const params = new URLSearchParams(window.location.search);
  return params.get(name);
}

async function initProductsPage() {
  const categoryFilter = document.getElementById('category-filter');
  const priceFilter = document.getElementById('price-filter');
  const sortFilter = document.getElementById('sort-filter');
  const paramsCategory = getUrlParam('category');
  
  if (categoryFilter) categoryFilter.addEventListener('change', handleFilterChange);
  if (priceFilter) priceFilter.addEventListener('change', handleFilterChange);
  if (sortFilter) sortFilter.addEventListener('change', handleFilterChange);
  
  renderProductListLoading('products-grid', 9);
  
  try {
    const [categories, products] = await Promise.all([
      fetchCategories(),
      fetchProducts()
    ]);
    
    allCategories = categories;
    allProducts = products;
    
    renderCategories(categories);
    
    if (paramsCategory) {
      categoryFilter.value = paramsCategory;
    }
    
    handleFilterChange();
  } catch (error) {
    console.error('Error loading products:', error);
    const container = document.getElementById('products-grid');
    if (container) {
      container.innerHTML = '<div class="error-state"><p>Failed to load products</p></div>';
    }
  }
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initProductsPage);
} else {
  initProductsPage();
}