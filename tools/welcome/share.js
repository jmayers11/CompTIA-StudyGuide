  /* SHARE_START */
  /* Result cards: a 1080 x 1350 image drawn on this device. Nothing is uploaded; the person shares or saves the file.
     The optional name is used for the image only and is never stored. */
  const SHARE_URL = ''; /* set to the app's own domain when there is one; empty = no address on the cards */
  function shareData(kind){
    const lv = levelFromXp(Math.max(0, Number(xpState.xp) || 0)), rk = progRank(lv), cert = (nav2Meta().certs[activeTrack] || ['CompTIA exam'])[0];
    if(kind === 'case'){ const m = wfLoad().mission; if(!m) return null;
      return { kind, art: 'images/sections/soc-1400.webp', tag: 'Case closed', title: WF_CASE.title, big: `${m.r} of ${m.n}`, sub: 'decisions right on the first try', lines: ['Found the break-in', 'Contained the account', 'Briefed the business'], color: '#ff935e', alt: `Case closed: ${WF_CASE.title}. ${m.r} of ${m.n} decisions right on the first try.` }; }
    if(kind === 'campaign'){ const c = campaignRegistry().find(cmpAllPassed); if(!c) return null;
      return { kind, art: (c.immersion || {}).hero || c.banner, tag: 'Campaign complete', title: c.title, big: `${c.missions.length} of ${c.missions.length}`, sub: 'missions solved', lines: ['Followed the evidence', 'Contained the intrusion', 'Briefed the executives'], color: '#ff935e', alt: `Campaign complete: ${c.title}. All ${c.missions.length} missions solved.` }; }
    if(!(xpState.xp > 0)) return null;
    const st = Number(xpState.currentStreak) || 0;
    return { kind: 'rank', art: 'images/boot-hawk.webp', tag: 'Study rank', title: rk.name, big: `Level ${lv}`, sub: `${Number(xpState.xp).toLocaleString()} XP earned`, lines: [`Studying for ${cert}`].concat(st > 1 ? [`${st}-day study streak`] : []), tier: rk.tier, color: rk.color, alt: `Study rank: ${rk.name}, level ${lv}.` };
  }
  function shareImg(src){ return new Promise(res => { if(!src){ res(null); return; } const i = new Image(); i.onload = () => res(i); i.onerror = () => res(null); i.src = src; }); }
  function shareWrap(x, text, w){ const out = []; let l = ''; String(text).split(' ').forEach(p => { const t = l ? l + ' ' + p : p; if(l && x.measureText(t).width > w){ out.push(l); l = p; } else l = t; }); if(l) out.push(l); return out; }
  function shareDraw(cv, d, name, art, badge){
    const W = cv.width = 1080, H = cv.height = 1350, x = cv.getContext('2d'), F = (w, s) => { x.font = `${w} ${s}px Inter, "Segoe UI", system-ui, -apple-system, Roboto, sans-serif`; };
    x.fillStyle = '#060b14'; x.fillRect(0, 0, W, H);
    if(art){ const h = 700, s = Math.max(W / art.width, h / art.height), w2 = art.width * s, h2 = art.height * s; x.save(); x.beginPath(); x.rect(0, 0, W, h); x.clip(); x.drawImage(art, (W - w2) / 2, d.kind === 'rank' ? 0 : (h - h2) / 2, w2, h2); x.restore();
      const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, 'rgba(6,11,20,0.45)'); g.addColorStop(0.45, 'rgba(6,11,20,0.3)'); g.addColorStop(1, '#060b14'); x.fillStyle = g; x.fillRect(0, 0, W, h + 2); }
    x.textBaseline = 'alphabetic'; x.fillStyle = '#f7fafd'; F(800, 36); x.fillText('JIRSN CYBERSEC', 72, 104); x.fillStyle = '#4fd1c5'; F(700, 22); x.fillText('CERTIFICATION ACADEMY', 72, 138);
    let y = 640; if(badge) x.drawImage(badge, W - 72 - 210, y - 100, 210, 245);
    x.fillStyle = d.color; F(700, 34); x.fillText(d.tag, 72, y); y += 26;
    x.fillStyle = '#ffffff'; let fs = 92, L; do { F(800, fs); L = shareWrap(x, d.title, badge ? W - 390 : W - 144); fs -= 6; } while((L.length > 2 || L.some(t => x.measureText(t).width > (badge ? W - 390 : W - 144))) && fs > 46);
    L.forEach(t => { y += fs + 12; x.fillText(t, 72, y); });
    y = Math.max(y + 118, 900); x.fillStyle = d.color; F(800, 84); x.fillText(d.big, 72, y); y += 48; x.fillStyle = '#c3d0de'; F(500, 34); x.fillText(d.sub, 72, y);
    y += 34; x.fillStyle = '#e3ebf4'; F(600, 32); d.lines.forEach(t => { y += 48; x.fillStyle = d.color; x.fillRect(72, y - 20, 14, 14); x.fillStyle = '#e3ebf4'; x.fillText(t, 104, y); });
    x.strokeStyle = '#263548'; x.lineWidth = 2; x.beginPath(); x.moveTo(72, 1224); x.lineTo(W - 72, 1224); x.stroke();
    x.fillStyle = '#f7fafd'; F(700, 30); x.fillText(name ? name.slice(0, 32) : (SHARE_URL || 'Don\'t just memorize it. Work the incident.'), 72, 1272); if(name && SHARE_URL){ x.fillStyle = '#9fdcec'; F(500, 24); x.textAlign = 'right'; x.fillText(SHARE_URL, W - 72, 1272); x.textAlign = 'left'; }
    x.fillStyle = '#9fb1c4'; F(500, 22); x.fillText('Practice result from a study app. Not a CompTIA certification or exam score.', 72, 1312);
  }
  let shareSt = null;
  async function shareRender(){
    const s = shareSt, cv = document.getElementById('sc-canvas'); if(!s || !cv) return;
    if(!s.ready){ const svg = s.d.tier ? 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(rankBadgeSvg(s.d.tier, 480).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ')) : ''; [s.art, s.badge] = await Promise.all([shareImg(s.d.art), shareImg(svg)]); s.ready = true; if(shareSt !== s) return; }
    shareDraw(cv, s.d, s.name, s.art, s.badge);
  }
  /* A page opened straight from a file can't export an image that contains a photo, so the photo is left out there. */
  function shareBlob(){ return new Promise((res, rej) => { const cv = document.getElementById('sc-canvas'); const go = () => cv.toBlob(b => b ? res(b) : rej(new Error('no image')), 'image/png');
    try{ go(); }catch(e){ try{ shareDraw(cv, shareSt.d, shareSt.name, null, null); go(); }catch(e2){ rej(e2); } } }); }
  function shareOpen(kind){
    const d = shareData(kind); if(!d){ try{ showToast('Finish something first, then come back for your card.'); }catch(e){} return; }
    shareSt = { d, name: '', back: document.activeElement };
    let o = document.getElementById('share-card'); if(!o){ o = document.createElement('div'); o.id = 'share-card'; document.body.appendChild(o);
      o.addEventListener('click', e => { if(e.target === o || (e.target.closest && e.target.closest('[data-sc="close"]'))) shareClose(); else if(e.target.closest && e.target.closest('[data-sc="share"]')) shareSend(); else if(e.target.closest && e.target.closest('[data-sc="save"]')) shareSave(); });
      o.addEventListener('keydown', e => { if(e.key === 'Escape'){ e.stopPropagation(); shareClose(); } else if(e.key === 'Tab'){ const f = [...o.querySelectorAll('button, input')], i = f.indexOf(document.activeElement); if(e.shiftKey && i <= 0){ e.preventDefault(); f[f.length - 1].focus(); } else if(!e.shiftKey && i === f.length - 1){ e.preventDefault(); f[0].focus(); } } }); }
    const can = !!(navigator.canShare && navigator.share);
    o.innerHTML = `<div class="sc-panel" role="dialog" aria-modal="true" aria-labelledby="sc-h"><div class="sc-head"><h2 id="sc-h">Share your result</h2><button type="button" class="st-x" data-sc="close" aria-label="Close">✕</button></div>
      <canvas id="sc-canvas" role="img" aria-label="${escapeHtml(d.alt)}"></canvas>
      <label class="sc-name">Name on the card (optional)<input type="text" id="sc-name" maxlength="32" autocomplete="off" placeholder="Leave empty to stay anonymous"></label>
      <p class="sc-note">The image is made on this device. Your name isn't saved, and nothing is sent until you share it.</p>
      <div class="sc-acts">${can ? '<button type="button" class="btn primary" data-sc="share">Share</button>' : ''}<button type="button" class="btn${can ? '' : ' primary'}" data-sc="save">Save image</button></div><p class="sc-note" id="sc-msg" aria-live="polite"></p></div>`;
    o.classList.add('open'); const n = document.getElementById('sc-name'); if(n) n.addEventListener('input', () => { if(shareSt){ shareSt.name = n.value.trim(); shareRender(); } });
    shareRender(); const c = o.querySelector('[data-sc="close"]'); if(c && c.focus) c.focus();
  }
  function shareClose(){ const o = document.getElementById('share-card'), b = shareSt && shareSt.back; if(o){ o.classList.remove('open'); o.innerHTML = ''; } shareSt = null; if(b && b.focus) b.focus(); }
  function shareMsg(t){ const m = document.getElementById('sc-msg'); if(m) m.textContent = t; }
  function shareName(){ return 'jirsn-' + shareSt.d.kind + '.png'; }
  async function shareSave(){ try{ const b = await shareBlob(), a = document.createElement('a'), u = URL.createObjectURL(b); a.href = u; a.download = shareName(); document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 4000); shareMsg('Image saved.'); }catch(e){ shareMsg('The image couldn\'t be saved here. A screenshot works too.'); } }
  async function shareSend(){
    try{ const f = new File([await shareBlob()], shareName(), { type: 'image/png' }), p = { files: [f], title: 'JIRSN CyberSec Academy', text: shareSt.d.alt };
      if(!navigator.canShare(p)){ await shareSave(); return; } await navigator.share(p); shareMsg('Shared.'); }
    catch(e){ if(e && e.name === 'AbortError') return; shareMsg('Sharing didn\'t work here. Use Save image instead.'); }
  }
  document.addEventListener('click', e => { const b = e.target && e.target.closest ? e.target.closest('[data-share]') : null; if(b) shareOpen(b.getAttribute('data-share')); });
  /* SHARE_END */
