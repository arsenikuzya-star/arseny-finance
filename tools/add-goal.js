const fs = require('fs');
const p = require('path').join(__dirname, '..', 'app.js');
let s = fs.readFileSync(p, 'utf8');
if (s.includes('data-goal')) {
  console.log('exists');
} else {
  s += [
    '',
    '// Affiliate/partner link goal',
    "document.addEventListener('click', (event) => {",
    "  const link = event.target.closest('a');",
    '  if (!link) return;',
    "  if (link.dataset.goal === 'partner_click' || link.hasAttribute('data-affiliate')) {",
    "    if (typeof ym === 'function') ym(114938252, 'reachGoal', 'partner_click');",
    '  }',
    '});',
    '',
  ].join('\n');
  fs.writeFileSync(p, s, 'utf8');
  console.log('ok');
}
