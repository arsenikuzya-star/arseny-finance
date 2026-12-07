const revealObserver = new IntersectionObserver((entries) => entries.forEach(entry => { if (entry.isIntersecting) { entry.target.classList.add('visible'); revealObserver.unobserve(entry.target); } }), {threshold:.12});
document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));
const filters = document.querySelectorAll('.filter');
const cards = document.querySelectorAll('.article-card');
filters.forEach(filter => filter.addEventListener('click', () => { filters.forEach(item => item.classList.remove('active')); filter.classList.add('active'); const value = filter.dataset.filter; cards.forEach(card => card.classList.toggle('hidden', value !== 'all' && card.dataset.category !== value)); }));
const menu = document.querySelector('.menu-button');
const nav = document.querySelector('.desktop-nav');
menu.addEventListener('click', () => { const open = menu.getAttribute('aria-expanded') === 'true'; menu.setAttribute('aria-expanded', String(!open)); nav.classList.toggle('mobile-open', !open); });
document.querySelector('.signup')?.addEventListener('submit', (event) => { event.preventDefault(); const button = event.currentTarget.querySelector('button'); button.textContent = '✓'; button.setAttribute('aria-label', 'Заявка принята'); });
// Яндекс Метрика: после получения счётчика вставьте его код перед закрывающим </head>.
// События для партнёрских ссылок можно отправлять через ym(ID, 'reachGoal', 'partner_click').

// Affiliate/partner link goal
document.addEventListener('click', (event) => {
  const link = event.target.closest('a');
  if (!link) return;
  if (link.dataset.goal === 'partner_click' || link.hasAttribute('data-affiliate')) {
    if (typeof ym === 'function') ym(114938252, 'reachGoal', 'partner_click');
  }
});
