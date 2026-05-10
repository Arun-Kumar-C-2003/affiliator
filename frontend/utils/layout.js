let navbarLoaded = false;
let footerLoaded = false;

export async function loadNavbar() {
  if (navbarLoaded) return;
  
  const container = document.getElementById('navbar-container');
  if (!container) return;
  
  try {
    const response = await fetch('/components/navbar.html');
    const html = await response.text();
    container.innerHTML = html;
    
    const script = document.createElement('script');
    script.src = '/components/navbar.js';
    container.appendChild(script);
    
    navbarLoaded = true;
  } catch (error) {
    console.error('Error loading navbar:', error);
  }
}

export async function loadFooter() {
  if (footerLoaded) return;
  
  const container = document.getElementById('footer-container');
  if (!container) return;
  
  try {
    const response = await fetch('/components/footer.html');
    const html = await response.text();
    container.innerHTML = html;
    
    const script = document.createElement('script');
    script.src = '/components/footer.js';
    container.appendChild(script);
    
    footerLoaded = true;
  } catch (error) {
    console.error('Error loading footer:', error);
  }
}

export async function initLayout() {
  await Promise.all([loadNavbar(), loadFooter()]);
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initLayout);
} else {
  initLayout();
}