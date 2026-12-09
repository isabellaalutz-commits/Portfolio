#!/usr/bin/env python3
"""Tiny static-site builder: assembles pages from shared partials.
Run `python3 build.py` after editing; it writes index.html, contact/index.html and work/*/index.html."""
import json
from pathlib import Path

ROOT = Path(__file__).parent
EMAIL = "isabellaalutz@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/isabellalutz"
BEHANCE = "https://www.behance.net/isabellaalutz"

CASES = [
    dict(slug="ferrum", name="Ferrum", lines=[("Ferrum", 4, 3)], single=True, c="#1f504d", fg="#fbfbfb", side="right",
         sub="A steel store and the CRM<br>its buyers order from", tags=["UX/UI + WordPress", "Industrial B2B", "1.5 months"]),
    dict(slug="interschool", name="InterSchool", lines=[("Inter", 46.5, 0), ("School", 6.5, 20.5)], single=False, c="#33419a", fg="#fbfbfb", side="left",
         sub="One platform for principals,<br>teachers, parents and students", tags=["Product Designer", "B2B SaaS", "~1 year"]),
    dict(slug="casa-aurelia", name="Casa Aurelia", lines=[("Casa", 47.6, 0), ("Aurelia", 6.5, 20.5)], single=False, c="#1e1e1e", fg="#fbfbfb", side="right",
         sub="Selling trust before<br>selling a puppy", tags=["Web &amp; Brand Designer", "Luxury breeder", "1 month"]),
    dict(slug="idric", name="iDric", lines=[("iDric", 35.7, 3)], single=True, c="#e9f2a2", fg="#1e1e1e", side="left",
         sub="A 70-product catalogue,<br>navigable by problem", tags=["PM &amp; Lead Designer", "IT integrator", "4 months"]),
]

TAGS = [  # text, bg, fg, left %, top %
    ("Product Design", "#f08a3c", "#1e1e1e", 49, 13), ("Design Systems &amp; Tokens", "#bfe0ea", "#1e1e1e", 19, 21),
    ("Information Architecture", "#2f3a8f", "#fff", 70, 21), ("B2B SaaS", "#e8f0a0", "#1e1e1e", 44, 33),
    ("E-commerce &amp; Catalogues", "#fbede3", "#1e1e1e", 26, 38), ("Data Dashboards", "#a9d6c3", "#1e1e1e", 58, 48),
    ("UX Audits &amp; QA", "#e9f46a", "#1e1e1e", 3, 58), ("Team Leadership", "#d9806a", "#fff", 81, 56),
    ("Design-to-Code with AI", "#d9534a", "#fff", 43, 64), ("Analytics &amp; A/B Testing", "#f5d3db", "#1e1e1e", 27, 72),
    ("Brand &amp; Web", "#7a3b46", "#fff", 50, 77), ("Stakeholder Management", "#f4b8be", "#1e1e1e", 16, 83),
    ("Process Improvement", "#d7d7de", "#1e1e1e", 66, 84), ("Accessible Colour Contrast", "#1f4d45", "#fff", 35, 90),
    ("Client Workshops", "#f3f06b", "#1e1e1e", 82, 90),
]

STEPS = [
    ("Diagnose", "Start with the evidence. I audit what already exists — the product, the data and the operation — before drawing anything.", "#fcfcfc"),
    ("Structure", "Architecture before pixels. I organise content and flows around how people actually look for things.", "#de5849"),
    ("Align", "Get everyone to the same table. Scope, priorities and trade-offs, agreed and written down with the team and the client.", "#e9f2a2"),
    ("Design", "High-fidelity UI on a real system: tokens, components and every state, ready to build.", "#9ecedd"),
    ("Ship", "I hand off with specs and stay through the build — often building it myself, increasingly with AI.", "#94ccaf"),
    ("Check &amp; Improve", "Quality is a process, not a final check. I review what shipped against what was designed, measure it and iterate.", "#c9b8f0"),
]

SKILLS = ["Product Design", "Interaction Design", "Information Architecture", "Design Systems", "Wireframing &amp; Prototyping", "User Flows",
          "Visual &amp; Brand Design", "UX Audits", "Quality Assurance Processes", "Team Leadership", "Stakeholder Management",
          "Analytics &amp; A/B Testing (GA4)", "WordPress Implementation", "Design-to-Code with AI"]

STATS = [("8+", "Years in UX and product design"), ("17", "People led across design, ads and SEO"),
         ("8", "Products designed for a Business Intelligence unit"), ("15+", "Accounts that bought the diagnostic I designed, in a few months")]


def words(text):
    """Split a statement into word spans for the scroll-colour effect. *word marks italics."""
    out = []
    for w in text.split():
        if w.startswith("*"):
            out.append(f'<span class="w"><em>{w[1:]}</em></span>')
        else:
            out.append(f'<span class="w">{w}</span>')
    return " ".join(out)


def head(title, desc):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="preload" href="/assets/fonts/Inter-Regular.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="/assets/css/main.css">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#1e1e1e">
</head>
<body>
<script>document.documentElement.classList.add('js')</script>
"""


def nav(theme):
    pill = "pill--light" if theme == "dark" else "pill--dark"
    return f"""<header class="nav nav--{theme}">
  <a class="nav__brand" href="/">Isabella Lutz ®</a>
  <nav class="nav__links" aria-label="Main">
    <a href="/#about">About Me</a>
    <a class="pill {pill}" href="/contact">Let’s Talk</a>
  </nav>
</header>
"""


def footer(compact=False):
    big = "" if compact else f"""
  <h2 class="display footer__title" data-reveal>[ Design <em>that ships.</em><br>Teams that <em>deliver.</em> ]</h2>
  <div class="footer__row">
    <p data-reveal>Hiring for product design or design leadership? The best conversations start with a short message.</p>
    <a class="cta-circle" href="/contact" data-magnetic>Let’s Talk&nbsp;&nbsp;↗</a>
  </div>"""
    return f"""<footer class="footer{' footer--compact' if compact else ''}" id="contact">{big}
  <div class="footer__links">
    <div><small>Get in touch:</small><a class="footer__email" href="mailto:{EMAIL}">{EMAIL}</a></div>
    <div><small>You can find me here:</small><div class="footer__social"><a class="u-link" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a class="u-link" href="{BEHANCE}" target="_blank" rel="noopener">Behance</a></div></div>
  </div>
  <hr class="divider divider--dark">
  <div class="footer__meta"><span>©2026 | Isabella Lutz</span><span data-clock="Time: ">Time: 09:41 AM  ART</span></div>
  <p class="footer__word" aria-hidden="true">isabella lutz</p>
</footer>
<script src="/assets/js/main.js" defer></script>
</body>
</html>
"""


def case_row(c, i):
    spans = "".join(f'<span style="left:{x}%;top:{y}%">{w}</span>' for w, x, y in c["lines"])
    tags = "".join(f"<span>{t}</span>" for t in c["tags"])
    return f"""  <div class="case-row">
    <span class="dots case-row__mark" aria-hidden="true"></span>
    <a class="case-card{' case-card--single' if c['single'] else ''}" href="/work/{c['slug']}" data-side="{c['side']}" style="--c:{c['c']};--fg:{c['fg']}" aria-label="{c['name']} — view case">
      <div class="case-card__title" aria-hidden="true">{spans}</div>
      <p class="case-card__sub">{c['sub']}</p>
      <img class="case-card__img" src="/assets/img/case-{c['slug']}.webp" alt="{c['name']} on a phone" width="600" height="720" loading="lazy">
      <div class="case-card__tags">{tags}</div>
    </a>
  </div>
"""


def home():
    tags = "".join(f'<span class="tag" style="background:{b};color:{f};left:{x}%;top:{y}%;--d:{i * 0.07:.2f}s;--r:{(-1) ** i * (6 + i % 4 * 3)}deg">{t}</span>' for i, (t, b, f, x, y) in enumerate(TAGS))
    steps = "".join(f"""    <article class="pcard" style="--c:{c}" data-reveal>
      <div class="pcard__top"><div><span>/0{i + 1}</span><span>Process</span></div><div class="pcard__icon" aria-hidden="true"></div></div>
      <div></div>
      <div class="pcard__bottom"><h3>{t}</h3><p>{d}</p></div>
    </article>
""" for i, (t, d, c) in enumerate(STEPS))
    skills = "".join(f'<li data-img="/assets/img/skills/s{i % 10}.webp"><span>/{i + 1:02d}</span>{s}<i aria-hidden="true"></i></li>' for i, s in enumerate(SKILLS))
    stats = "".join(f'<div class="stat" data-reveal style="--d:{i * .1:.1f}s"><strong>{a}</strong><span>{b}</span></div>' for i, (a, b) in enumerate(STATS))
    return head("Isabella Lutz — Product Designer & Design Lead", "Designing products that work — and leading the teams that ship them. Product design, design systems and team leadership across B2B SaaS, e-commerce and data products.") + nav("dark") + f"""<main>
<section class="hero">
  <h1 class="display hero__title"><span class="line-mask"><span>Designing products</span></span><span class="line-mask" style="--d:.08s"><span><em>that work</em> — and</span></span><span class="line-mask" style="--d:.16s"><span><em>leading</em> the teams</span></span><span class="line-mask" style="--d:.24s"><span>that ship them.</span></span></h1>
  <div class="hero__row">
    <a class="cta-circle hero__cta" href="/contact" data-magnetic>Let’s Talk&nbsp;&nbsp;↗</a>
    <div class="hero__notes">
      <p class="bracket" data-reveal>I don’t stop at the screen. I’ve run the team, the QA and the client call.</p>
      <p class="bracket" data-reveal style="--d:.1s">Eight years across B2B SaaS, e-commerce and data products — designing, leading and shipping.</p>
    </div>
  </div>
  <div class="hero__bottom">
    <hr class="divider divider--dark">
    <div class="hero__bar">
      <div class="hero__brandline"><span class="dots" aria-hidden="true"></span><span>Design that ships.<br>Teams that deliver.</span></div>
      <span>Based in:<br>Tandil, Argentina · GMT-3</span>
      <a href="#about">Scroll down&nbsp;&nbsp;↓</a>
    </div>
  </div>
</section>

<section class="about" id="about">
  <h2 class="about__statement" data-words>{words("Part designer, part team lead, part *quality *obsessive. I turn messy operations into products people can actually use.")}</h2>
  <div class="about__grid">
    <span class="eyebrow">[&nbsp;&nbsp;Info</span>
    <div class="about__copy" data-reveal>
      <p>I’m a product designer and design lead with eight years in B2B products, e-commerce and data tools — from a multi-module SaaS platform to the analytics dashboards clients received.</p>
      <p>I’ve led teams of 7 and 17, built a QA function from zero and designed a diagnostic my agency sold to 15+ accounts. I design — and I make sure it ships.</p>
      <a class="u-link" href="/contact">My story</a>
    </div>
    <div class="photo" data-reveal>Your photo</div>
  </div>
</section>

<section class="work" aria-labelledby="work-title">
  <h2 class="work__title" id="work-title" data-reveal>[The Work That <em>Excites</em> Me]</h2>
  <div class="panel" data-heap><div class="panel__grid"></div>{tags}</div>
</section>

<section class="cases" id="work">
  <div class="cases__head"><span class="eyebrow eyebrow--dot">My work</span><h2 data-reveal>Case Studies</h2></div>
{''.join(case_row(c, i) for i, c in enumerate(CASES))}</section>

<section class="process" aria-label="How I approach design">
  <h2 class="process__heading">How I<br>Approach<br>Design.</h2>
  <div class="process__cards">
{steps}  </div>
</section>

<section class="skills" data-skills>
  <div class="skills__head">
    <span class="eyebrow eyebrow--dot">Skills</span>
    <h2 class="skills__title"><span class="line-mask"><span>My skills help</span></span><span class="line-mask" style="--d:.08s"><span>me with this</span></span></h2>
  </div>
  <div class="skills__body">
    <div class="skills__media" aria-hidden="true"><img alt="" src="/assets/img/skills/s0.webp" width="800" height="600"></div>
    <ul class="skills__list">{skills}</ul>
  </div>
</section>

<section class="experience">
  <span class="eyebrow">Experience</span>
  <h2 data-reveal>Eight years. <em>Seven</em> roles.<br>One thread: making things work.</h2>
  <div class="stats">{stats}</div>
</section>
</main>
""" + footer()


def contact():
    return head("Contact — Isabella Lutz", "Hiring for product design or design leadership? Send me a short message.") + nav("light") + f"""<main class="contact">
  <h1 class="contact__title"><span class="line-mask"><span>Let’s see what</span></span><span class="line-mask" style="--d:.08s"><span>we can <em>build</em></span></span><span class="line-mask" style="--d:.16s"><span>together.</span></span></h1>
  <div class="contact__grid">
    <aside class="contact__side" data-reveal>
      <div class="photo">Photo</div>
      <p>Hiring for product design or design leadership? The best conversations start with a short message.</p>
      <ul>
        <li><a class="u-link" href="{LINKEDIN}" target="_blank" rel="noopener">LINKEDIN&nbsp;&nbsp;↗</a></li>
        <li><a class="u-link" href="{BEHANCE}" target="_blank" rel="noopener">BEHANCE&nbsp;&nbsp;↗</a></li>
      </ul>
    </aside>
    <form class="form" data-mailto-form data-to="{EMAIL}" data-reveal>
      <div class="field"><label for="f-name">Your Name*</label><input id="f-name" name="name" placeholder="Jane Smith" autocomplete="name" required></div>
      <div class="field"><label for="f-email">Email*</label><input id="f-email" name="email" type="email" placeholder="jane@company.com" autocomplete="email" required></div>
      <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" placeholder="What’s on your mind…"></textarea></div>
      <button class="form__send" type="submit"><span class="pill pill--dark">Send a Message</span><span class="round" aria-hidden="true">↗</span></button>
      <p class="form__note" aria-live="polite"></p>
    </form>
  </div>
</main>
""" + footer(compact=True)


def soon(c):
    return head(f"{c['name']} — Isabella Lutz", f"{c['name']} case study — coming soon.") + nav("dark" if c["fg"] != "#1e1e1e" else "light") + f"""<main class="soon" style="--c:{c['c']};--fg:{c['fg']}">
  <h1>{c['name']}</h1>
  <p>The full case study is being published this week.</p>
  <a class="pill {'pill--light' if c['fg'] != '#1e1e1e' else 'pill--dark'}" href="/#work">← Back to all work</a>
</main>
""" + footer(compact=True)


CASE_META = json.loads((ROOT / "assets/cases/index.json").read_text(encoding="utf-8"))


def case_page(c, nxt):
    secs = CASE_META[c["slug"]]
    hero = secs[0]
    figs = []
    for i, sec in enumerate(secs):
        n = f"{i:02d}"
        src = f"/assets/cases/{c['slug']}/{n}"
        eager = 'fetchpriority="high"' if i == 0 else 'loading="lazy" decoding="async"'
        img = (f'<img src="{src}-sm.webp" srcset="{src}-sm.webp 1440w, {src}.webp 2880w" sizes="100vw" '
               f'width="{sec["w"]}" height="{sec["h"]}" alt="{c["name"]} case study — {sec["name"].split("·")[-1].strip()}" {eager}>')
        if i == 0:
            top = 40 / sec["h"] * 100
            figs.append(f'<div class="case-sec case-sec--hero">{img}<a class="case-sec__back" href="/#work" style="top:{top:.2f}%" aria-label="Back to all work"></a></div>')
        else:
            figs.append(f'<div class="case-sec" data-reveal>{img}</div>')
    return head(f"{c['name']} — Case study · Isabella Lutz", c["sub"].replace("<br>", " ") + ".") + nav("dark") + f"""<main class="case">
<h1 class="sr-only">{c['name']} — case study</h1>
{chr(10).join(figs)}
<a class="next-case" href="/work/{nxt['slug']}" style="--c:{nxt['c']};--fg:{nxt['fg']}">
  <span class="eyebrow">Next case</span>
  <span class="next-case__title">{nxt['name']}</span>
  <span class="next-case__sub">{nxt['sub'].replace('<br>', ' ')}&nbsp;&nbsp;→</span>
</a>
</main>
""" + footer(compact=True)


def write(path, html):
    p = ROOT / path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(html, encoding="utf-8"); print("wrote", path)


if __name__ == "__main__":
    write("index.html", home())
    write("contact/index.html", contact())
    for i, c in enumerate(CASES):
        write(f"work/{c['slug']}/index.html", case_page(c, CASES[(i + 1) % len(CASES)]))
