# Small builders so lesson files stay readable.
def S(id, kind, title, blocks, notes): return {"id": id, "kind": kind, "title": title, "blocks": blocks, "notes": notes}
def P(x): return {"t": "p", "x": x}
def UL(*x): return {"t": "ul", "x": list(x)}
def C(k, x, why): return {"t": "callout", "k": k, "x": x, "why": why}
def T(head, *rows): return {"t": "table", "head": head, "rows": [list(r) for r in rows]}
def LOG(*lines):
    if len(lines) == 1 and isinstance(lines[0], (list, tuple)): lines = tuple(lines[0])   # accept LOG([..]) too
    return {"t": "log", "lines": list(lines)}
def DEMO(*steps): return {"t": "demo", "steps": [{"title": a, "x": b} for a, b in steps]}
def CHK(id, q, opts, ans, why, hint, variants=()):
    return {"t": "check", "id": id, "q": q, "opts": opts, "ans": ans, "why": why, "hint": hint,
            "variants": [{"q": v[0], "opts": v[1], "ans": v[2], "why": v[3]} for v in variants]}
def ORD(id, prompt, items, ans, why, hint): return {"t": "order", "id": id, "prompt": prompt, "items": items, "ans": ans, "why": why, "hint": hint}
def AQ(q, opts, ans, why): return {"q": q, "opts": opts, "ans": ans, "why": why}
def AS(*items): return {"t": "assess", "items": list(items)}

def SVG(label, w, h, nodes, lines="", texts=()):
    """nodes: (part, x, y, w, h, title, sub, key?)  lines: SVG path data  texts: (x, y, text)"""
    out = [f'<svg viewBox="0 0 {w} {h}" class="ac-svg" role="img" aria-label="{label}">']
    for n in nodes:
        part, x, y, bw, bh, t, sub = n[:7]; key = len(n) > 7 and n[7]
        esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        t, sub = esc(t), esc(sub)
        cy = y + bh / 2
        kc = ' class="ac-key"' if key else ''
        out.append(f'<g class="ac-part" data-part="{part}" tabindex="0"><rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="10"{kc}/>'
                   f'<text x="{x + bw / 2:g}" y="{cy - (4 if sub else -5):g}">{t}</text>' + (f'<text x="{x + bw / 2:g}" y="{cy + 16:g}" class="ac-sm">{sub}</text>' if sub else '') + '</g>')
    if lines: out.append(f'<path d="{lines}" class="ac-line"/>')
    for x, y, t in texts: out.append(f'<text x="{x}" y="{y}" class="ac-sm">{t}</text>')
    out.append('</svg>')
    return "".join(out)
def DIAG(svg, parts): return {"t": "svg", "svg": svg, "parts": parts}
