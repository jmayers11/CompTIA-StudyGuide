/* Sentinel Hawk branding: Home banner, boot background, iOS launch screens, caching. */
const fs = require('fs'), path = require('path');
const APP = path.join(__dirname, '..');
const html = fs.readFileSync(process.argv[2] || path.join(APP, 'index.html'), 'utf8');
const checks = []; const ok = (n, c) => checks.push([n, !!c]);
const exists = f => fs.existsSync(path.join(APP, f));
ok('Home banner sits at the top of the Home panel', /<div id="home-panel"[^>]*>\s*<div id="home-hero" class="home-hero">/.test(html));
ok('banner image has alt text and both sizes exist', /id="home-hero"[\s\S]{0,400}alt="[^"]{10,}"/.test(html) && exists('images/hero-hawk-1254.webp') && exists('images/hero-hawk-720.webp'));
ok('banner falls back to text if the image is missing', /Home banner image fallback/.test(html) && /\.home-hero\.no-img img\{ display:none; \}/.test(html));
ok('no inline event handlers in the banner', !/id="home-hero"[\s\S]{0,600}\son[a-z]+=/.test(html));
ok('boot animation is kept and gets the faded hawk background', /id="boot-sequence"/.test(html) && /#boot-sequence\{\s*background:linear-gradient\([^)]*\)[^;]*images\/boot-hawk\.webp/.test(html) && exists('images/boot-hawk.webp'));
const links = [...html.matchAll(/<link rel="apple-touch-startup-image" media="([^"]+)" href="([^"]+)">/g)];
ok('at least 12 iPhone/iPad launch screens are linked', links.length >= 12);
ok('every launch screen file exists and matches its media query size', links.every(([, media, href]) => {
  const m = /device-width: (\d+)px\) and \(device-height: (\d+)px\) and \(-webkit-device-pixel-ratio: (\d)\)/.exec(media);
  return m && href === `images/splash/splash-${m[1] * m[3]}x${m[2] * m[3]}.jpg` && exists(href);
}));
const sw = fs.readFileSync(path.join(APP, 'sw.js'), 'utf8');
ok('service worker caches banner and boot images best-effort', ['images/hero-hawk-1254.webp', 'images/hero-hawk-720.webp', 'images/boot-hawk.webp'].every(f => sw.includes("'./" + f + "'")) && !/URLS_TO_CACHE = \[[^\]]*images\//.test(sw));
let fail = 0; checks.forEach(([n, c]) => { if(!c){ fail++; console.log('FAIL', n); } });
console.log(`brand-images: ${checks.length - fail} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
