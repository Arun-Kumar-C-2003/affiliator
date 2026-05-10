const API_BASE = 'http://localhost:5000/api';

function getUrlParam(name) {
  const params = new URLSearchParams(window.location.search);
  return params.get(name);
}

function escapeHtml(text) {
  if (!text) return '';
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

function formatPrice(price) {
  if (!price) return '0';
  return Math.round(price).toLocaleString('en-IN');
}

function renderStars(rating) {
  const fullStars = Math.floor(rating);
  const hasHalfStar = rating % 1 >= 0.5;
  let stars = '★'.repeat(fullStars);
  if (hasHalfStar) stars += '½';
  stars += '☆'.repeat(5 - fullStars - (hasHalfStar ? 1 : 0));
  return stars;
}

function renderProduct(product) {
  const container = document.getElementById('product-detail');
  if (!container) return;
  
  const platform = (product.platform || 'unknown').toLowerCase();
  const images = product.images && product.images.length > 0 
    ? product.images 
    : ['data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" width="400" height="400" fill="%23e5e7eb"%3E%3Crect width="400" height="400"/%3E%3Ctext x="200" y="200" text-anchor="middle" dy=".3em" fill="%239ca3af" font-size="16"%3ENo Image%3C/text%3E%3C/svg%3E'];
  
  const mainImage = images[0];
  const price = product.price || 0;
  const originalPrice = product.original_price || price;
  const hasDiscount = originalPrice > price && originalPrice > 0;
  const discountPercent = hasDiscount ? Math.round((1 - price / originalPrice) * 100) : 0;
  const rating = product.rating || 0;
  const reviewCount = product.review_count || 0;
  
  let thumbnailsHtml = '';
  images.forEach((img, index) => {
    const activeClass = index === 0 ? 'active' : '';
    thumbnailsHtml += `
      <button class="product-thumbnail ${activeClass}" data-index="${index}">
        <img src="${img}" alt="Thumbnail ${index + 1}">
      </button>
    `;
  });
  
  container.innerHTML = `
    <div class="product-detail-grid">
      <div class="product-gallery">
        <div class="product-main-image">
          <img src="${mainImage}" alt="${escapeHtml(product.title)}" id="main-image">
        </div>
        <div class="product-thumbnails">
          ${thumbnailsHtml}
        </div>
      </div>
      
      <div class="product-info">
        <span class="product-platform-badge platform-${platform}">${platform}</span>
        
        <h1 class="product-title">${escapeHtml(product.title)}</h1>
        
        <div class="product-rating">
          <span class="product-stars">${renderStars(rating)}</span>
          <span class="product-reviews">${reviewCount} reviews</span>
        </div>
        
        <div class="product-pricing">
          <span class="product-current-price">₹${formatPrice(price)}</span>
          ${hasDiscount ? `<span class="product-original-price">₹${formatPrice(originalPrice)}</span>` : ''}
          ${hasDiscount ? `<span class="product-discount">${discountPercent}% OFF</span>` : ''}
        </div>
        
        <div class="product-description">
          <p>${escapeHtml(product.description) || 'No description available.'}</p>
        </div>
        
        <div class="product-cta">
          <a href="/api/redirect/${product._id}" class="btn btn-primary product-cta-btn" target="_blank" rel="noopener">
            View Deal
          </a>
        </div>
      </div>
    </div>
  `;
  
  document.title = `${product.title} - AffiliateHub`;
  
  const thumbnails = container.querySelectorAll('.product-thumbnail');
  thumbnails.forEach(thumb => {
    thumb.addEventListener('click', () => {
      const index = parseInt(thumb.dataset.index);
      const mainImg = document.getElementById('main-image');
      mainImg.src = images[index];
      
      thumbnails.forEach(t => t.classList.remove('active'));
      thumb.classList.add('active');
    });
  });
}

function renderError() {
  const container = document.getElementById('product-detail');
  if (!container) return;
  
  container.innerHTML = `
    <div class="product-error">
      <h2>Product Not Found</h2>
      <p>The product you're looking for doesn't exist or has been removed.</p>
      <a href="/products.html" class="btn btn-primary">Browse Products</a>
    </div>
  `;
}

async function fetchProduct(productId) {
  try {
    const response = await fetch(`${API_BASE}/products/${productId}`);
    if (!response.ok) {
      return null;
    }
    const data = await response.json();
    return data.success ? data.data : null;
  } catch (error) {
    console.error('Error fetching product:', error);
    return null;
  }
}

async function initProductPage() {
  const productId = getUrlParam('product_id');
  
  if (!productId) {
    renderError();
    return;
  }
  
  const product = await fetchProduct(productId);
  
  if (!product) {
    renderError();
    return;
  }
  
  renderProduct(product);
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initProductPage);
} else {
  initProductPage();
}