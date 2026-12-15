const fs = require('fs');
const path = require('path');

const ID = '114938252';
const root = path.join(__dirname, '..');

const snippet = `  <!-- Yandex.Metrika counter -->
  <script type="text/javascript">
    (function(m,e,t,r,i,k,a){m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
    m[i].l=1*new Date();
    for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
    k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)})
    (window, document, "script", "https://mc.yandex.ru/metrika/tag.js", "ym");

    ym(${ID}, "init", {
      clickmap:true,
      trackLinks:true,
      accurateTrackBounce:true,
      webvisor:true
    });
  </script>
  <noscript><div><img src="https://mc.yandex.ru/watch/${ID}" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
  <!-- /Yandex.Metrika counter -->
`;

const files = [];
function walk(dir) {
  for (const name of fs.readdirSync(dir)) {
    if (name === '.git' || name === 'tools' || name === 'node_modules') continue;
    const p = path.join(dir, name);
    const st = fs.statSync(p);
    if (st.isDirectory()) walk(p);
    else if (name.endsWith('.html')) files.push(p);
  }
}
walk(root);

for (const file of files) {
  const rel = path.relative(root, file);
  let html = fs.readFileSync(file, 'utf8');
  if (html.includes('mc.yandex.ru/metrika/tag.js')) {
    console.log('skip:', rel);
    continue;
  }
  if (!html.includes('</head>')) {
    console.log('no head:', rel);
    continue;
  }
  html = html.replace('</head>', snippet + '</head>');
  fs.writeFileSync(file, html, 'utf8');
  console.log('metrika:', rel);
}
