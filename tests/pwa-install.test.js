/* Installable app: manifest, icons, head tags and service-worker caching. */
const fs = require('fs'), path = require('path');
const APP = path.join(__dirname, '..');
const html = fs.readFileSync(process.argv[2] || path.join(APP, 'index.html'), 'utf8');
const checks = []; const ok = (n, c) => checks.push([n, !!c]);
const pngSize = f => { const b = fs.readFileSync(path.join(APP, f)); return b.toString('ascii', 1, 4) === 'PNG' ? [b.readUInt32BE(16), b.readUInt32BE(20)] : null; };
let m = null; try{ m = JSON.parse(fs.readFileSync(path.join(APP, 'manifest.webmanifest'), 'utf8')); }catch(e){}
ok('manifest is valid JSON', m);
ok('manifest has name, short name, standalone display and relative start/scope', m && m.name && m.short_name && m.display === 'standalone' && m.start_url === './' && m.scope === './');
ok('manifest colours match the dark theme', m && /^#0/.test(m.background_color) && /^#0/.test(m.theme_color));
ok('manifest has 192 and 512 icons plus a maskable 512', m && ['192x192', '512x512'].every(s => m.icons.some(i => i.sizes === s && i.purpose === 'any')) && m.icons.some(i => i.purpose === 'maskable' && i.sizes === '512x512'));
const sizes = { 'icons/icon-192.png': 192, 'icons/icon-512.png': 512, 'icons/icon-maskable-512.png': 512, 'icons/apple-touch-icon.png': 180, 'icons/favicon-32.png': 32 };
ok('every icon file exists at its stated pixel size', Object.entries(sizes).every(([f, n]) => { try{ const s = pngSize(f); return s && s[0] === n && s[1] === n; }catch(e){ return false; } }));
ok('SVG icon exists', fs.existsSync(path.join(APP, 'icons/icon.svg')) && /<svg/.test(fs.readFileSync(path.join(APP, 'icons/icon.svg'), 'utf8')));
ok('every manifest icon points at a real file', m && m.icons.every(i => fs.existsSync(path.join(APP, i.src))));
const head = html.slice(0, html.indexOf('</head>'));
ok('page links the manifest', /<link rel="manifest" href="manifest.webmanifest">/.test(head));
ok('page links favicon and apple-touch icon', /rel="icon"[^>]*icons\/icon\.svg/.test(head) && /rel="icon"[^>]*favicon-32\.png/.test(head) && /rel="apple-touch-icon" href="icons\/apple-touch-icon\.png"/.test(head));
ok('page keeps theme colour and iOS standalone tags', /name="theme-color"/.test(head) && /apple-mobile-web-app-capable/.test(head));
const sw = fs.readFileSync(path.join(APP, 'sw.js'), 'utf8');
ok('service worker parses', (() => { try{ new Function(sw); return true; }catch(e){ return false; } })());
ok('service worker caches the manifest and every icon (best-effort list)', ['manifest.webmanifest'].concat(Object.keys(sizes), ['icons/icon.svg']).every(f => sw.includes("'./" + f + "'")) && /OPTIONAL_URLS\.map\([^)]*\)[\s\S]{0,80}\.catch\(/.test(sw));
ok('a missing icon cannot block the core offline cache', /cache\.addAll\(URLS_TO_CACHE/.test(sw) && !/URLS_TO_CACHE = \[[^\]]*icons\//.test(sw));
let fail = 0; checks.forEach(([n, c]) => { if(!c){ fail++; console.log('FAIL', n); } });
console.log(`pwa-install: ${checks.length - fail} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
