"""Mobile reflow for case studies.

Desktop case pages are 1440-wide images exported from Figma. On phones their text shrinks to ~4px, so
below 900px each section is rebuilt from mobile-layout.json (texts + graphic boxes extracted from the
Figma v3 frames): texts become real HTML, screens become full-width crops, diagrams scroll sideways.
Crops are cut from the section's 2880px image; run `python3 build.py` and they are (re)generated."""
import json
from pathlib import Path

ROOT = Path(__file__).parent
LAYOUT = json.loads((ROOT / "assets/cases/mobile-layout.json").read_text(encoding="utf-8"))
HERO_TOP = 100  # the site hero image starts below the Figma nav band


def _regions(items):
    """Merge graphic boxes of the same kind that touch vertically into one region."""
    gs = sorted([list(i) for i in items if i[0] in "GI" and i[3] > 0 and i[4] >= 0], key=lambda i: i[2])
    out = []
    for g in gs:
        k, x, y, w, h = g[:5]
        for r in out:
            if r[0] == k and y <= r[2] + r[4] + 40 and y + h >= r[2] - 40 and not (k == "I" and (x >= r[1] + r[3] or x + w <= r[1])) and k == "G":
                nx, ny = min(r[1], x), min(r[2], y)
                r[3], r[4] = max(r[1] + r[3], x + w) - nx, max(r[2] + r[4], y + h) - ny
                r[1], r[2] = nx, ny
                break
        else:
            out.append([k, x, y, w, h])
    # images side by side (e.g. three phone screens) become one row region
    rows = []
    for r in out:
        for q in rows:
            if r[0] == q[0] == "I" and abs(r[2] - q[2]) < 20 and abs(r[4] - q[4]) < 40:
                nx = min(q[1], r[1]); q[3] = max(q[1] + q[3], r[1] + r[3]) - nx; q[1] = nx; q.append("row")
                break
        else:
            rows.append(r)
    return rows


def _inside(t, r, pad=8):
    cx, cy = t[1] + t[3] / 2, t[2] + t[4] / 2
    return r[1] - pad <= cx <= r[1] + r[3] + pad and r[2] - pad <= cy <= r[2] + r[4] + pad


def _split(items, ax, min_gap):
    """Split along an axis at empty bands; returns (groups, smallest gap used)."""
    o, d = (2, 4) if ax == "y" else (1, 3)
    s = sorted(items, key=lambda i: i[o])
    groups, cur, end, gaps = [], [s[0]], s[0][o] + s[0][d], []
    for i in s[1:]:
        if i[o] >= end + min_gap:
            gaps.append(i[o] - end); groups.append(cur); cur = [i]
        else:
            cur.append(i)
        end = max(end, i[o] + i[d])
    groups.append(cur)
    return groups, (min(gaps) if gaps else 0)


def _xycut(items):
    """Recursive XY-cut: reading order for a 2D layout (columns read top to bottom)."""
    if len(items) <= 1:
        return items
    gy, dy = _split(items, "y", 20)
    gx, dx = _split(items, "x", 12)
    if len(gx) > 1 and (len(gy) == 1 or dx > dy):
        groups = gx
    elif len(gy) > 1:
        groups = gy
    else:
        return sorted(items, key=lambda i: (i[2], i[1]))
    return [x for g in groups for x in _xycut(g)]


def _text(t):
    _, x, y, w, h, size, color, flags, html = t
    weight = {"1": 100, "3": 300, "4": 400, "5": 500, "6": 500}[flags[0]]
    style = f"color:{color};" + (f"font-weight:{weight};" if weight != 400 else "") + ("font-style:italic;" if "i" in flags else "")
    plain = html.replace("&amp;", "&")
    if size >= 100:
        cls, tag = "m-num", "p"
    elif size >= 40:
        cls, tag = "m-h", "h2"
    elif size >= 19:
        cls, tag = "m-lead", "p"
    elif "u" in flags or (size <= 12 and plain.isupper()) or (size <= 14 and plain.startswith("/")):
        cls, tag = "m-eyebrow", "p"
    elif size <= 13:
        cls, tag = "m-small", "p"
    elif weight >= 500 and size <= 17 and len(plain) < 40:
        cls, tag = "m-label", "h3"
    else:
        cls, tag = "m-p", "p"
    return f'<{tag} class="{cls}" style="{style}">{html}</{tag}>'


def _crop(slug, file, sec_h_site, sec_h_fig, r, out_name, max_w, hero=False):
    from PIL import Image
    src = ROOT / f"assets/cases/{slug}/{file}.webp"
    dst = ROOT / f"assets/cases/{slug}/m/{out_name}.webp"
    top = HERO_TOP if hero else 0
    pad = 12
    x0, y0 = max(0, r[1] - pad), max(0, r[2] - top - pad)
    x1, y1 = min(1440, r[1] + r[3] + pad), min(sec_h_site, r[2] - top + r[4] + pad)
    if not dst.exists() or dst.stat().st_mtime < max(src.stat().st_mtime, (ROOT / 'assets/cases/mobile-layout.json').stat().st_mtime, Path(__file__).stat().st_mtime):
        dst.parent.mkdir(exist_ok=True)
        im = Image.open(src)
        k = im.width / 1440
        c = im.crop((round(x0 * k), round(y0 * k), round(x1 * k), round(y1 * k)))
        if c.width > max_w:
            c = c.resize((max_w, round(c.height * max_w / c.width)), Image.LANCZOS)
        c.save(dst, "WEBP", quality=82, method=4)
    return f"/assets/cases/{slug}/m/{out_name}.webp", x1 - x0, y1 - y0


def section(slug, sec, idx):
    """Mobile HTML for one case section, or None when the desktop image works as is."""
    data = next((s for s in LAYOUT.get(slug, []) if s[0] == sec["name"]), None)
    if not data or len(data) < 4:
        return None
    name, fig_h, bg, items = data
    regs = _regions(items)
    texts = [i for i in items if i[0] == "T" and not any(_inside(i, r) for r in regs)]
    hero = idx == 0
    out = []
    for n, it in enumerate(_xycut(texts + regs)):
        if it[0] == "T":
            if hero and "p" in it[7]:
                continue
            if hero and "u" in it[7] and "All work" in it[8]:
                out.append('<a class="m-back" href="/#work">←&nbsp;&nbsp;ALL WORK</a>'); continue
            if hero and it[5] >= 100:
                out.append(f'<p class="m-title">{it[8]}</p>'); continue
            if hero and it[5] >= 28:
                out.append(f'<p class="m-sub">{it[8]}</p>')
                pills = "".join(f"<span>{p[8]}</span>" for p in items if p[0] == "T" and "p" in p[7])
                out.append(f'<div class="m-pills">{pills}</div>'); continue
            out.append(_text(it)); continue
        k, x, y, w, h = it[:5]
        wide = k == "G" and w > 700
        src, cw, ch = _crop(slug, sec["file"], sec["h"], fig_h, it, f"{sec['file']}-{n}", 2400 if wide else 1200, hero)
        if wide:
            scale = .6 if h > 550 else .85
            out.append(f'<div class="m-pan"><img src="{src}" width="{round(cw * scale)}" height="{round(ch * scale)}" alt="" loading="lazy" decoding="async"></div><p class="m-hint">Swipe to see more&nbsp;&nbsp;→</p>')
        elif w < 480 and k == "G":
            out.append(f'<img class="m-chip" src="{src}" width="{round(cw * .7)}" height="{round(ch * .7)}" alt="" loading="lazy" decoding="async">')
        else:
            out.append(f'<img class="m-img{" m-img--bleed" if k == "I" and w >= 1300 else ""}" src="{src}" width="{cw}" height="{ch}" alt="" loading="lazy" decoding="async">')
    return f'<section class="m-sec{" m-sec--hero" if hero else ""}" style="background:{bg}">' + "\n".join(out) + "</section>"
