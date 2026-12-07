const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..');
const sitemap = fs.readFileSync(path.join(root, 'sitemap.xml'), 'utf8');

function walk(dir, out = []) {
  for (const name of fs.readdirSync(dir)) {
    if (name === '.git' || name === 'tools' || name === 'node_modules') continue;
    const p = path.join(dir, name);
    if (fs.statSync(p).isDirectory()) walk(p, out);
    else if (name.endsWith('.html')) out.push(p);
  }
  return out;
}

const files = walk(root);
const titles = new Map();
const issues = [];

for (const file of files) {
  const rel = path.relative(root, file).replace(/\\/g, '/');
  const html = fs.readFileSync(file, 'utf8');

  const title = html.match(/<title>([\s\S]*?)<\/title>/)?.[1];
  if (!title) issues.push(`${rel}: no title`);
  else {
    if (titles.has(title)) issues.push(`${rel}: duplicate title with ${titles.get(title)}`);
    titles.set(title, rel);
  }
  if (!/<meta name="description"/.test(html)) issues.push(`${rel}: no description`);
  if (!/rel="canonical"/.test(html)) issues.push(`${rel}: no canonical`);
  if (!/mc\.yandex\.ru\/metrika\/tag\.js/.test(html)) issues.push(`${rel}: no metrika`);

  for (const m of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
    const url = m[1];
    if (/^(https?:|mailto:|tel:|#|data:)/.test(url)) continue;
    const clean = url.split('#')[0].split('?')[0];
    if (!clean) continue;
    const target = path.resolve(path.dirname(file), clean);
    if (!fs.existsSync(target)) issues.push(`${rel}: missing ${url}`);
  }

  if (rel.startsWith('articles/')) {
    if (!new RegExp(rel.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).test(sitemap)) issues.push(`${rel}: not in sitemap`);
    const body = html.match(/<div class="article-body">([\s\S]*?)<\/div>\s*<nav class="article-related"/s)?.[1] || html;
    const text = body.replace(/<[^>]+>/g, ' ').replace(/&[a-z]+;/g, ' ');
    const words = text.split(/\s+/).filter(Boolean).length;
    console.log(`${rel.padEnd(52)} ~${words} слов, ~${Math.round(words / 160)} мин`);
    if (words < 900) issues.push(`${rel}: too short (${words} words)`);
  }
}

console.log('\nHTML files:', files.length);
console.log('Issues:', issues.length);
issues.forEach((i) => console.log(' -', i));
