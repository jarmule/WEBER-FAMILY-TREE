"""Rodokmen k tisku: přehledová stránka + jedna stránka na šířku A4 za každého prarodiče (4–7).

python3 -I tools/strom_tisk.py vystupy/rodokmen_tisk.pdf
Každý předek je obdélník (jméno, narození, úmrtí, povolání); kořen vlevo, předci vpravo.
"""
import html, os, re, runpy, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = runpy.run_path(os.path.join(ROOT, "data", "osoby.py"))["P"]

QUAD = {4: ("Pecháčkové", "#9A6B3F"), 5: ("Bělíkovi a Olivovi", "#5E8C4A"),
        6: ("Weberové a Jakubcovi", "#3F6E9A"), 7: ("Ručkovi a Machačíkovi", "#A0524A")}
PAGE_W, PAGE_H, M, TOP = 297, 210, 10, 21          # mm
BOX_H = 13.2


def esc(s):
    return html.escape(s or "")


def short_birth(f):
    f = re.sub(r",?\s*odhad podle zápisů dětí", "", f)
    f = re.sub(r",?\s*(podle věku|pravděpodobně|20 let).*$", "", f)
    f = f.split(",")[0]
    f = f.replace("(datum nejisté)", "(?)")
    return f.strip()


def lines_for(k):
    p = P[k]
    out, occ = [], ""
    facts = p.get("f", [])
    b = next((f for f in facts if f.startswith("*")), None)
    d = next((f for f in facts if f.startswith("†")), None)
    if b:
        out.append(short_birth(b))
    elif p.get("y"):
        out.append(p["y"] if p["y"][0] in "*†" else "* " + p["y"])
    if d:
        out.append(d.split(",")[0].split("(")[0].strip())
    for f in facts:
        if f[0] not in "*†×" and not re.match(r"(dvojče|biřm|celým|domovská|odveden|propuštěn|v Loukově hlášen|původně|při sňatku|z Loukova, dcera|vdova)", f):
            occ = re.sub(r"\s*\(.*?\)", "", f).split(",")[0].strip()
            break
    if occ and len(out) < 3:
        out.append(occ)
    return out[:3]


def box(k, x, y, w, color, gen_label=""):
    p = P[k]
    cls = "box unk" if p.get("st") == "unk" else ("box prob" if p.get("st") == "prob" else "box")
    body = "".join(f"<div class='l'>{esc(t)}</div>" for t in lines_for(k))
    return (f"<div class='{cls}' style='left:{x:.1f}mm;top:{y:.1f}mm;width:{w:.1f}mm;height:{BOX_H}mm;"
            f"border-left-color:{color}'><div class='n'>{esc(p['n'])}</div>{body}</div>")


def quad_page(q):
    title, color = QUAD[q]
    nodes = []

    def walk(k):
        nodes.append(k)
        for c in (2 * k, 2 * k + 1):
            if c in P:
                walk(c)
    walk(q)
    g0 = q.bit_length()
    ngen = max(k.bit_length() for k in nodes) - g0 + 1
    leaves = [k for k in nodes if 2 * k not in P and 2 * k + 1 not in P]
    avail = PAGE_H - TOP - 9
    row = min(avail / len(leaves), 19)
    y = {}
    i = 0
    for k in nodes:                       # DFS order: father first → leaves top to bottom
        if k in leaves:
            y[k] = TOP + 4 + i * row + (row - BOX_H) / 2
            i += 1
    for k in sorted(nodes, key=lambda k: -k.bit_length()):
        if k not in y:
            ps = [y[c] for c in (2 * k, 2 * k + 1) if c in y]
            y[k] = sum(ps) / len(ps)
    colw = (PAGE_W - 2 * M) / ngen
    w = colw - 5
    x = {k: M + (k.bit_length() - g0) * colw for k in nodes}
    parts, lines = [], []
    for k in nodes:
        parts.append(box(k, x[k], y[k], w, color))
        for c in (2 * k, 2 * k + 1):
            if c in P:
                x1, y1 = x[k] + w, y[k] + BOX_H / 2
                x2, y2 = x[c], y[c] + BOX_H / 2
                xm = (x1 + x2) / 2
                lines.append(f"<path d='M{x1:.1f} {y1:.1f} H{xm:.1f} V{y2:.1f} H{x2:.1f}'/>")
    heads = "".join(f"<div class='gh' style='left:{M + i * colw:.1f}mm;width:{w:.1f}mm'>{lbl}</div>"
                    for i, lbl in enumerate(["prarodič", "praprarodiče", "3× pra-", "4× pra-", "5× pra-", "6× pra-"][:ngen]))
    return (f"<section class='page'><h2 style='color:{color}'>{title}</h2>"
            f"<div class='sub'>předci {'dědečka' if q in (4, 6) else 'babičky'}: {esc(P[q]['n'])} ({esc(P[q].get('y') or '')})</div>{heads}"
            f"<svg class='ln' viewBox='0 0 {PAGE_W} {PAGE_H}' style='stroke:{color}'>{''.join(lines)}</svg>"
            f"{''.join(parts)}<div class='foot'>Rodinná kronika Pecháčků a Weberů · přerušovaný rámeček = údaj pravděpodobný, šedý = neznámý · „asi“ = odhad podle zápisů dětí</div></section>")


def overview():
    w, parts, lines = 66, [], []
    pos = {1: (M + 2, 95), 2: (M + 86, 52), 3: (M + 86, 138)}
    for i, q in enumerate((4, 5, 6, 7)):
        pos[q] = (M + 160, 30 + i * 43)
    for k, (x, y) in pos.items():
        col = QUAD[k][1] if k in QUAD else "#6b5a48"
        parts.append(box(k, x, y, w, col))
        if k in QUAD:
            parts.append(f"<div class='tag' style='left:{x + w + 2:.1f}mm;top:{y + 7:.1f}mm;color:{col}'>→ {QUAD[k][0]}</div>")
    for k in (1, 2, 3):
        for c in (2 * k, 2 * k + 1):
            x1, y1 = pos[k][0] + w, pos[k][1] + 10
            x2, y2 = pos[c][0], pos[c][1] + 10
            xm = (x1 + x2) / 2
            lines.append(f"<path d='M{x1:.1f} {y1:.1f} H{xm:.1f} V{y2:.1f} H{x2:.1f}'/>")
    return (f"<section class='page big'><h2>Rodokmen – přehled</h2><div class='sub'>Na dalších čtyřech stranách jsou předci každého z prarodičů.</div>"
            f"<svg class='ln' viewBox='0 0 {PAGE_W} {PAGE_H}' style='stroke:#8a7a68'>{''.join(lines)}</svg>{''.join(parts)}</section>")


CSS = f"""
@page {{ size: A4 landscape; margin: 0 }}
body {{ margin:0; font-family: 'DejaVu Sans', Arial, sans-serif; color:#2b2520 }}
.page {{ position:relative; width:{PAGE_W}mm; height:{PAGE_H}mm; page-break-after:always; overflow:hidden; background:#fff }}
h2 {{ position:absolute; left:{M}mm; top:5mm; margin:0; font: 600 17pt Georgia, 'DejaVu Serif', serif }}
.sub {{ position:absolute; left:{M}mm; top:13mm; font-size:8.5pt; color:#6b5f53 }}
.gh {{ position:absolute; top:18mm; font-size:6.5pt; color:#9a8f84; text-transform:uppercase; letter-spacing:.06em }}
.ln {{ position:absolute; left:0; top:0; width:{PAGE_W}mm; height:{PAGE_H}mm; fill:none; stroke-width:.25 }}
.box {{ position:absolute; box-sizing:border-box; border:0.25mm solid #cfc6bb; border-left:1.6mm solid; border-radius:1mm;
        background:#fbf8f3; padding:0.6mm 1.2mm; overflow:hidden }}
.box.prob {{ border-style:dashed; border-left-style:solid }}
.box.unk {{ background:#eee; color:#888 }}
.n {{ font-weight:700; font-size:8pt; line-height:1.18; white-space:nowrap; overflow:hidden; text-overflow:ellipsis }}
.l {{ font-size:6.8pt; line-height:1.2; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; color:#4a423b }}
.big .box {{ height:20mm !important; padding:1.5mm 2mm }} .big .n {{ font-size:11pt }} .big .l {{ font-size:9pt }}
.tag {{ position:absolute; font-size:9.5pt; line-height:1.3; font-weight:600 }}
.foot {{ position:absolute; left:{M}mm; bottom:4mm; font-size:6.5pt; color:#9a8f84 }}
"""


def main():
    out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "vystupy", "rodokmen_tisk.pdf"))
    doc = f"<!doctype html><html lang=cs><meta charset=utf-8><style>{CSS}</style><body>{overview()}{''.join(quad_page(q) for q in (4, 5, 6, 7))}</body></html>"
    htm = out[:-4] + ".html"
    open(htm, "w", encoding="utf-8").write(doc)
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
          f"await p.goto('file://{htm}');await p.pdf({{path:'{out}',width:'297mm',height:'210mm',printBackground:true}});await b.close();}})();")
    with tempfile.TemporaryDirectory() as t:
        f = os.path.join(t, "r.js")
        open(f, "w").write(js)
        subprocess.run(["node", f], check=True)
    os.remove(htm)
    print(out)


if __name__ == "__main__":
    main()
