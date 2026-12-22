#!/usr/bin/env node
/*
 * Проверка сайта Kuzyainvest: чистота URL, метатеги, Open Graph, иконки,
 * JSON-LD, внутренние ссылки, sitemap, редирект-заглушки и статьи.
 * Запуск: node tools/qa.js (из любой папки).
 */
const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '..');
const BASE = 'https://kuzyainvest.ru';
const issues = [];

function rel(file) {
  return path.relative(root, file).replace(/\\/g, '/');
}

function walk(dir, out = []) {
  for (const name of fs.readdirSync(dir)) {
    if (['.git', 'node_modules', 'archive', 'templates'].includes(name)) continue;
    const p = path.join(dir, name);
    if (fs.statSync(p).isDirectory()) walk(p, out);
    else if (name.endsWith('.html')) out.push(p);
  }
  return out;
}

function pngSize(file) {
  try {
    const buffer = fs.readFileSync(file);
    if (buffer.toString('ascii', 1, 4) !== 'PNG') return null;
    return { width: buffer.readUInt32BE(16), height: buffer.readUInt32BE(20) };
  } catch (error) {
    return null;
  }
}

function resolveLocal(url, fromFile) {
  const clean = url.split('#')[0].split('?')[0].trim();
  if (!clean) return null;
  if (clean.startsWith('/')) return path.join(root, clean);
  return path.resolve(path.dirname(fromFile), clean);
}

function targetExists(url, fromFile) {
  const target = resolveLocal(url, fromFile);
  if (!target) return true;
  if (fs.existsSync(target) && fs.statSync(target).isFile()) return true;
  if (fs.existsSync(path.join(target, 'index.html'))) return true;
  if (fs.existsSync(target) && fs.statSync(target).isDirectory()) return true;
  return false;
}

function expectedUrl(file) {
  const r = rel(file);
  if (r === 'index.html') return `${BASE}/`;
  if (r === '404.html') return null;
  if (r.endsWith('/index.html')) return `${BASE}/${r.slice(0, -'index.html'.length)}`;
  return null;
}

function urlToLocal(url) {
  if (!url.startsWith(BASE)) return null;
  const p = url.slice(BASE.length);
  if (p === '' || p === '/') return path.join(root, 'index.html');
  if (p.endsWith('/')) return path.join(root, p, 'index.html');
  return path.join(root, p);
}

const files = walk(root).sort();
const publicPages = [];
const redirectStubs = [];
const canonicalSet = new Set();
const titles = new Map();
const descriptions = new Map();

for (const file of files) {
  const r = rel(file);
  const html = fs.readFileSync(file, 'utf8');
  const isStub = /<meta http-equiv="refresh"/i.test(html);
  if (isStub) {
    redirectStubs.push(r);
    const refresh = html.match(/<meta http-equiv="refresh" content="0; url=([^"]+)"/i)?.[1];
    const canonical = html.match(/<link rel="canonical" href="([^"]+)"/)?.[1];
    if (!refresh) issues.push(`${r}: redirect stub without meta refresh URL`);
    if (!canonical) issues.push(`${r}: redirect stub without canonical`);
    if (refresh && canonical && refresh !== canonical) issues.push(`${r}: refresh (${refresh}) != canonical (${canonical})`);
    const local = refresh ? urlToLocal(refresh) : null;
    if (refresh && !local) issues.push(`${r}: redirect target is not on ${BASE}`);
    else if (local && !fs.existsSync(local)) issues.push(`${r}: redirect target missing (${refresh})`);
    continue;
  }
  publicPages.push({ file, r, html });
}

for (const { file, r, html } of publicPages) {
  const is404 = r === '404.html';
  const canonical = html.match(/<link rel="canonical" href="([^"]+)"/)?.[1];
  const title = html.match(/<title>([\s\S]*?)<\/title>/)?.[1]?.trim();
  const description = html.match(/<meta name="description" content="([^"]*)"/)?.[1];

  if (!title) issues.push(`${r}: no title`);
  else {
    if (titles.has(title)) issues.push(`${r}: duplicate title with ${titles.get(title)}`);
    titles.set(title, r);
    if (!/Арсений Кузнецов/.test(title)) issues.push(`${r}: title without brand Арсений Кузнецов`);
  }
  if (!description) issues.push(`${r}: no description`);
  else {
    if (descriptions.has(description)) issues.push(`${r}: duplicate description with ${descriptions.get(description)}`);
    descriptions.set(description, r);
    if (!is404 && (description.length < 140 || description.length > 170)) {
      issues.push(`${r}: description length ${description.length} (need 140-170)`);
    }
  }
  const h1Count = (html.match(/<h1[\s>]/g) || []).length;
  if (h1Count !== 1) issues.push(`${r}: ${h1Count} H1 (need exactly 1)`);
  const robots = html.match(/<meta name="robots" content="([^"]*)"/)?.[1] || '';
  if (is404) { if (!/noindex/.test(robots)) issues.push(`${r}: 404 must have meta robots noindex`); }
  else if (!/index/.test(robots) || !/follow/.test(robots)) issues.push(`${r}: meta robots must be index,follow`);
  if (!is404) {
    if (!html.includes('yandex-verification')) issues.push(`${r}: no yandex-verification`);
    if (!html.includes('google-site-verification')) issues.push(`${r}: no google-site-verification`);
  }
  if (!is404 && r !== 'index.html') {
    if (!/class="breadcrumbs"/.test(html)) issues.push(`${r}: no visible breadcrumbs`);
    if (!/"BreadcrumbList"/.test(html)) issues.push(`${r}: no BreadcrumbList JSON-LD`);
  }
  if (/class="faq-item"/.test(html)) {
    if (!/"FAQPage"/.test(html)) issues.push(`${r}: visible FAQ but no FAQPage JSON-LD`);
    for (const m of html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) {
      try {
        const data = JSON.parse(m[1]);
        const questions = [];
        const walk = (node) => {
          if (Array.isArray(node)) node.forEach(walk);
          else if (node && typeof node === 'object') {
            if (node['@type'] === 'FAQPage' && Array.isArray(node.mainEntity)) {
              for (const q of node.mainEntity) if (q && q.name) questions.push(q.name);
            }
            Object.values(node).forEach(walk);
          }
        };
        walk(data);
        for (const q of questions) if (!html.includes(q)) issues.push(`${r}: FAQ question not visible: ${q.slice(0, 40)}`);
      } catch (error) {}
    }
  }

  if (!is404) {
    const expected = expectedUrl(file);
    if (!expected) issues.push(`${r}: page is not in clean-URL folder structure`);
    else {
      if (canonical !== expected) issues.push(`${r}: canonical ${canonical || 'missing'} (expected ${expected})`);
      canonicalSet.add(expected);
    }

    const og = {};
    for (const m of html.matchAll(/<meta property="(og:[^"]+)" content="([^"]*)">/g)) og[m[1]] = m[2];
    for (const key of ['og:title', 'og:description', 'og:type', 'og:url', 'og:image', 'og:image:width', 'og:image:height', 'og:site_name']) {
      if (!og[key]) issues.push(`${r}: missing ${key}`);
    }
    if (og['og:url'] && canonical && og['og:url'] !== canonical) issues.push(`${r}: og:url (${og['og:url']}) != canonical`);
    if (canonical && /localhost|github\.io|http:\/\//.test(canonical)) issues.push(`${r}: bad canonical ${canonical}`);
    if (og['og:url'] && /localhost|github\.io|http:\/\//.test(og['og:url'])) issues.push(`${r}: bad og:url ${og['og:url']}`);
    if (og['og:image'] && /localhost|github\.io|http:\/\//.test(og['og:image'])) issues.push(`${r}: bad og:image ${og['og:image']}`);
    for (const key of ['twitter:card', 'twitter:title', 'twitter:description', 'twitter:image']) {
      if (!new RegExp(`<meta name="${key}" content="[^"]+"`).test(html)) issues.push(`${r}: missing ${key}`);
    }
    if (og['og:image']) {
      const local = urlToLocal(og['og:image']);
      if (!local) issues.push(`${r}: og:image is not on ${BASE}`);
      else if (!fs.existsSync(local)) issues.push(`${r}: og:image missing (${og['og:image']})`);
      else {
        const size = pngSize(local);
        if (!size) issues.push(`${r}: og:image is not PNG (${og['og:image']})`);
        else if (size.width !== 1200 || size.height !== 630) issues.push(`${r}: og:image size ${size.width}x${size.height} (need 1200x630)`);
      }
    }
    if (og['og:image:width'] && og['og:image:width'] !== '1200') issues.push(`${r}: og:image:width != 1200`);
    if (og['og:image:height'] && og['og:image:height'] !== '630') issues.push(`${r}: og:image:height != 630`);

    if (!/<link rel="manifest"/.test(html)) issues.push(`${r}: no manifest link`);
  }

  if (!/mc\.yandex\.ru\/metrika\/tag\.js/.test(html)) issues.push(`${r}: no metrika`);
  if (!/mc\.yandex\.ru\/watch\/114938252/.test(html)) issues.push(`${r}: no metrika noscript`);

  // Иконки
  for (const icon of ['favicon.svg', 'favicon.ico', 'apple-touch-icon.png']) {
    if (!html.includes(icon)) issues.push(`${r}: missing icon link ${icon}`);
    else if (!targetExists((html.match(new RegExp(`href="([^"]*${icon.replace('.', '\\.')})"`)) || [])[1] || '', file)) {
      issues.push(`${r}: icon file not found ${icon}`);
    }
  }
  const manifestHref = html.match(/<link rel="manifest" href="([^"]+)"/)?.[1];
  if (manifestHref && !targetExists(manifestHref, file)) issues.push(`${r}: manifest file not found (${manifestHref})`);

  // Ссылки, картинки, srcset
  const urls = [];
  for (const m of html.matchAll(/(?:href|src)="([^"]+)"/g)) urls.push(m[1]);
  for (const m of html.matchAll(/srcset="([^"]+)"/g)) {
    for (const part of m[1].split(',')) urls.push(part.trim().split(/\s+/)[0]);
  }
  for (const url of urls) {
    if (!url || /^(https?:|mailto:|tel:|#|data:|javascript:)/.test(url)) continue;
    if (!targetExists(url, file)) issues.push(`${r}: missing ${url}`);
  }

  // JSON-LD
  for (const m of html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) {
    try { JSON.parse(m[1]); } catch (error) { issues.push(`${r}: invalid JSON-LD (${error.message})`); }
  }

  if (r.startsWith('articles/') && r.endsWith('/index.html') && r !== 'articles/index.html') {
    if (!/"@type":\s*"Article"/.test(html)) issues.push(`${r}: no Article JSON-LD`);
    if (!/"@type":\s*"BreadcrumbList"/.test(html)) issues.push(`${r}: no BreadcrumbList JSON-LD`);
    if (!/"@type":\s*"FAQPage"/.test(html)) issues.push(`${r}: no FAQPage JSON-LD`);
    const h2 = [...html.matchAll(/<h2[^>]*>([\s\S]*?)<\/h2>/g)];
    if (h2.length >= 6 && !/class="article-toc"/.test(html)) issues.push(`${r}: ${h2.length} H2 but no article-toc`);
    const ids = new Set([...html.matchAll(/\sid="([^"]+)"/g)].map(m => m[1]));
    for (const m of html.matchAll(/class="article-toc-list"[\s\S]*?<\/ol>/g)) {
      for (const a of m[0].matchAll(/href="#([^"]+)"/g)) {
        if (!ids.has(a[1])) issues.push(`${r}: TOC anchor #${a[1]} has no matching id`);
      }
    }
    const body = html.match(/<div class="article-body">([\s\S]*?)<\/div>\s*(?:<section class="article-faq"[\s\S]*?<\/section>\s*)?<nav class="article-related"/s)?.[1] || '';
    const text = body.replace(/<[^>]+>/g, ' ').replace(/&[a-z]+;/g, ' ');
    const words = text.split(/\s+/).filter(Boolean).length;
    console.log(`${r.padEnd(56)} ~${words} слов, ~${Math.round(words / 160)} мин`);
    if (words < 900) issues.push(`${r}: too short (${words} words)`);
  }
}

// sitemap.xml
const sitemap = fs.readFileSync(path.join(root, 'sitemap.xml'), 'utf8');
const locs = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m => m[1]);
const seenLocs = new Set();
for (const loc of locs) {
  if (seenLocs.has(loc)) issues.push(`sitemap.xml: duplicate ${loc}`);
  seenLocs.add(loc);
  if (/[?#]|\.html/.test(loc)) issues.push(`sitemap.xml: non-clean URL ${loc}`);
  const local = urlToLocal(loc);
  if (!local) issues.push(`sitemap.xml: non-site URL ${loc}`);
  else if (!fs.existsSync(local)) issues.push(`sitemap.xml: missing local file for ${loc}`);
  if (!canonicalSet.has(loc)) issues.push(`sitemap.xml: ${loc} has no matching page canonical`);
}
for (const url of canonicalSet) {
  if (!seenLocs.has(url)) issues.push(`sitemap.xml: missing ${url}`);
}
if (!/<lastmod>\d{4}-\d{2}-\d{2}<\/lastmod>/.test(sitemap)) issues.push('sitemap.xml: no valid lastmod');

console.log(`\nHTML-страниц: ${publicPages.length} (+ ${redirectStubs.length} редирект-заглушек)`);
console.log(`URL в sitemap: ${locs.length}`);
console.log(`Проблем: ${issues.length}`);
issues.forEach(issue => console.log(' -', issue));
process.exit(issues.length ? 1 : 0);
