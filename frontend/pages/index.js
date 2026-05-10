import { api } from '../utils/api.js';
import { createProductCard, renderProductListLoading } from '../components/ui/product-card/product-card.js';

const API_BASE = 'http://localhost:5000/api';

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
    return data.success ? data.data.slice(0, 8) : [];
  } catch (error) {
    console.error('Error fetching products:', error);
    return [];
  }
}

function renderCategories(categories) {
  const container = document.getElementById('categories-grid');
  if (!container) return;
  
  if (!categories || categories.length === 0) {
    container.innerHTML = '<div class="empty-state">No categories found</div>';
    return;
  }
  
  const fragment = document.createDocumentFragment();
  categories.forEach(category => {
    const link = document.createElement('a');
    link.href = `/products.html?category=${category._id}`;
    link.className = 'category-card';
    link.textContent = category.name;
    fragment.appendChild(link);
  });
  
  container.innerHTML = '';
  container.appendChild(fragment);
}

async function initHomepage() {
  const categoriesGrid = document.getElementById('categories-grid');
  const productsGrid = document.getElementById('products-grid');
  const searchInput = document.getElementById('hero-search-input');
  const searchBtn = document.getElementById('hero-search-btn');
  
  if (searchBtn && searchInput) {
    searchBtn.addEventListener('click', () => {
      const query = searchInput.value.trim();
      if (query) {
        window.location.href = `/search.html?q=${encodeURIComponent(query)}`;
      }
    });
    
    searchInput.addEventListener('keypress', (e) => {
      if (e.key === 'Enter') {
        const query = searchInput.value.trim();
        if (query) {
          window.location.href = `/search.html?q=${encodeURIComponent(query)}`;
        }
      }
    });
  }
  
  renderProductListLoading('products-grid', 8);
  
  try {
    const [categories, products] = await Promise.all([
      fetchCategories(),
      fetchProducts()
    ]);
    
    renderCategories(categories);
    
    if (productsGrid) {
      if (products.length === 0) {
        productsGrid.innerHTML = '<div class="empty-state"><p>No products found</p></div>';
      } else {
        const fragment = document.createDocumentFragment();
        products.forEach(product => {
          fragment.appendChild(createProductCard(product));
        });
        productsGrid.innerHTML = '';
        productsGrid.appendChild(fragment);
      }
    }
  } catch (error) {
    console.error('Error loading homepage:', error);
    
    if (categoriesGrid) {
      categoriesGrid.innerHTML = '<div class="error-state"><p>Failed to load categories</p></div>';
    }
    if (productsGrid) {
      productsGrid.innerHTML = '<div class="error-state"><p>Failed to load products</p></div>';
    }
  }
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initHomepage);
} else {
  initHomepage();
}