// Reveal on scroll
const revealItems = document.querySelectorAll('.reveal');
if ('IntersectionObserver' in window && revealItems.length) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  revealItems.forEach((el) => observer.observe(el));
} else {
  revealItems.forEach((el) => el.classList.add('visible'));
}

// Category filters
const filters = document.querySelectorAll('.filter');
const cards = document.querySelectorAll('.article-card');
if (filters.length && cards.length) {
  const updateCounts = () => {
    filters.forEach((filter) => {
      const count = filter.querySelector('.filter-count');
      if (!count) return;
      const value = filter.dataset.filter;
      const total = value === 'all' ? cards.length : Array.from(cards).filter((card) => card.dataset.category === value).length;
      count.textContent = String(total).padStart(2, '0');
    });
  };
  updateCounts();
  filters.forEach((filter) => filter.addEventListener('click', () => {
    filters.forEach((item) => {
      item.classList.remove('active');
      item.setAttribute('aria-pressed', 'false');
    });
    filter.classList.add('active');
    filter.setAttribute('aria-pressed', 'true');
    const value = filter.dataset.filter;
    cards.forEach((card) => {
      const show = value === 'all' || card.dataset.category === value;
      card.classList.toggle('hidden', !show);
      if (show) {
        card.classList.remove('visible');
        void card.offsetWidth;
        card.classList.add('visible');
      } else {
        card.classList.remove('visible');
      }
    });
    const status = document.getElementById('filter-status');
    if (status) {
      const shown = Array.from(cards).filter((card) => !card.classList.contains('hidden')).length;
      status.textContent = 'Показано статей: ' + shown + ' из ' + cards.length;
    }
  }));
}

// Card spotlight follows the pointer
document.querySelectorAll('.article-card').forEach((card) => {
  card.addEventListener('pointermove', (event) => {
    const rect = card.getBoundingClientRect();
    card.style.setProperty('--mx', (((event.clientX - rect.left) / rect.width) * 100).toFixed(1) + '%');
    card.style.setProperty('--my', (((event.clientY - rect.top) / rect.height) * 100).toFixed(1) + '%');
  });
});

// Mobile menu
const menu = document.querySelector('.menu-button');
const nav = document.querySelector('.desktop-nav');
if (menu && nav) {
  menu.addEventListener('click', () => {
    const open = menu.getAttribute('aria-expanded') === 'true';
    menu.setAttribute('aria-expanded', String(!open));
    nav.classList.toggle('mobile-open', !open);
  });
}


// Reading progress
const progress = document.getElementById('reading-progress');
if (progress) {
  const update = () => {
    const doc = document.documentElement;
    const max = doc.scrollHeight - window.innerHeight;
    const ratio = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    progress.style.width = (ratio * 100).toFixed(2) + '%';
  };
  update();
  window.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update);
}

// Partner link goal
document.addEventListener('click', (event) => {
  const link = event.target.closest('a');
  if (!link) return;
  if (link.dataset.goal === 'partner_click' || link.hasAttribute('data-affiliate')) {
    if (typeof ym === 'function') ym(114938252, 'reachGoal', 'partner_click');
  }
});
