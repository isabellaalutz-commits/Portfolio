#!/usr/bin/env python3
"""Tiny static-site builder: assembles pages from shared partials.
Run `python3 build.py` after editing; it writes index.html, contact/index.html and work/*/index.html."""
import json
import mobile
from pathlib import Path

ROOT = Path(__file__).parent
EMAIL = "isabellaalutz@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/isabellalutz"
BEHANCE = "https://www.behance.net/isabellaalutz"
WEB3FORMS_KEY = "3e55f474-859c-4a4e-9829-1b45abbe6fc7"   # access key from web3forms.com (sent to Isabella's inbox); empty = falls back to mailto
CALENDLY_URL = "https://calendly.com/isabellaalutz/30min"    # e.g. https://calendly.com/<user>/30min; empty = button hidden
RESUME_URL = ""   # e.g. /isabella-lutz-resume.pdf — empty = resume buttons hidden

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
         ("8", "Products designed for a Business Intelligence unit"), ("15+", "Accounts that bought the diagnostic I designed")]


NOTES = [  # shorter case notes (pages to come)
    ("DIP", "A 90-page diagnostic designed to end in one score. Sold to 15+ accounts.", "Service design · Agency product"),
    ("Escudo", "Brand and website for an armored car rental, from scratch.", "Brand · Web"),
    ("Grupo Anderson’s", "Four restaurant brands, one direct line to the client’s marketing team.", "Web · 4 brands"),
    ("Monkey Digital", "A marketing agency site: five services, case studies and a blog, every graphic drawn by hand.", "Web · Brand", "monkey-digital"),
]

ROLES = [  # years, role, company, one line (from the CV)
    ("2025 — 2026", "Design &amp; Implementation", "Vértice Group · Mexico, remote", "At least ten sites designed and built in eight months — among them Ferrum’s store and CRM and Casa Aurelia — with AI from design to code."),
    ("2025 — now", "Founder, Web Design &amp; Development", "IL Web Studio · independent", "End-to-end product and web work for clients: research, Figma prototypes, build and follow-up."),
    ("2024 — 2025", "UX/UI &amp; SEO Lead", "Octopus SEO Agency", "Led the iDric rescue redesign: 70 products navigable by problem and a three-step form that qualifies leads."),
    ("2022 — 2024", "Deputy Manager, Quality Assurance", "Octopus · Business Intelligence", "Designed the unit’s 8 products, including a diagnostic sold to 15+ accounts. Built the QA area from zero."),
    ("2021 — 2022", "Deputy Manager, Operations", "Octopus SEO Agency", "Led 17 people across design, ads and SEO, delivering daily against client deadlines."),
    ("2021", "Design &amp; Implementation Lead", "Octopus SEO Agency", "Led a team of 7 UX and UI developers and trained the design and dev teams."),
    ("2019 — 2021", "Web Designer", "Octopus SEO Agency", "Redesigned InterSchool end to end: 7 modules, 4 role portals and a native Android app."),
    ("2017 — 2019", "Co-founder", "Sinequix · Tandil", "Design and branding studio."),
]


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
    V = VERSION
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
<link rel="stylesheet" href="/assets/css/main.css?v={V}">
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
    <a href="/work">My Work</a>
    {f'<a class="nav__resume" href="{RESUME_URL}" download>Resume&nbsp;↓</a>' if RESUME_URL else ''}
    <a class="pill pill--ghost nav__book" href="{CALENDLY_URL}" target="_blank" rel="noopener">Book a 30-min call&nbsp;↗</a>
    <a class="pill {pill}" href="/contact">Let’s Talk</a>
  </nav>
</header>
"""


def footer(compact=False):
    V = VERSION
    big = "" if compact else f"""
  <h2 class="display footer__title" data-reveal>[ Design <em>that ships.</em><br>Teams that <em>deliver.</em> ]</h2>
  <div class="footer__row">
    <p data-reveal>Hiring for product design or design leadership? The best conversations start with a short message.</p>
    <a class="cta-circle" href="/contact" data-magnetic>Let’s Talk&nbsp;&nbsp;↗</a>
  </div>"""
    return f"""<footer class="footer{' footer--compact' if compact else ''}" id="contact">{big}
  <div class="footer__links">
    <div><small>Get in touch:</small><a class="footer__email" href="mailto:{EMAIL}">{EMAIL}</a></div>
    <div><small>You can find me here:</small><div class="footer__social"><a class="u-link" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a class="u-link" href="{BEHANCE}" target="_blank" rel="noopener">Behance</a><a class="u-link" href="{CALENDLY_URL}" target="_blank" rel="noopener">Book a call</a></div></div>
  </div>
  <hr class="divider divider--dark">
  <div class="footer__meta"><span>©2026 | Isabella Lutz</span><span data-clock="Time: ">Time: 09:41 AM  ART</span></div>
  <p class="footer__word" aria-hidden="true">isabella lutz</p>
</footer>
<script src="/assets/js/main.js?v={V}" defer></script>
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
    _unused_tags = "".join(f'<span class="tag" style="background:{b};color:{f};left:{x}%;top:{y}%;--d:{i * 0.07:.2f}s;--r:{(-1) ** i * (6 + i % 4 * 3)}deg">{t}</span>' for i, (t, b, f, x, y) in enumerate(TAGS))
    steps = "".join(f"""    <article class="pcard" style="--c:{c}" data-reveal>
      <div class="pcard__top"><div><span>/0{i + 1}</span><span>Process</span></div><div class="pcard__icon" aria-hidden="true"></div></div>
      <div></div>
      <div class="pcard__bottom"><h3>{t}</h3><p>{d}</p></div>
    </article>
""" for i, (t, d, c) in enumerate(STEPS))
    skills = "".join(f'<li><span>/{i + 1:02d}</span>{s}<i aria-hidden="true"></i></li>' for i, s in enumerate(SKILLS))
    stats = "".join(f'<div class="stat" data-reveal style="--d:{i * .1:.1f}s"><strong>{a}</strong><span>{b}</span></div>' for i, (a, b) in enumerate(STATS))
    notes = "".join((f'    <li class="note note--link" data-reveal style="--d:{i * .06:.2f}s"><a href="/work/{n[3]}"><span class="note__n">/0{i + 5}</span><h3>{n[0]}</h3><p>{n[1]}</p><span class="note__meta">{n[2]}&nbsp;&nbsp;·&nbsp;&nbsp;View case&nbsp;↗</span></a></li>\n' if len(n) > 3 else
                     f'    <li class="note" data-reveal style="--d:{i * .06:.2f}s"><span class="note__n">/0{i + 5}</span><h3>{n[0]}</h3><p>{n[1]}</p><span class="note__meta">{n[2]}</span></li>\n') for i, n in enumerate(NOTES))
    roles = "".join(f"""    <li class="role" data-reveal><div class="role__when"><span>W/{i + 1:03d}</span>{y}</div><div class="role__what"><h3>{r}</h3><span>{c}</span></div><p>{d}</p></li>
""" for i, (y, r, c, d) in enumerate(ROLES))
    resume_btn = f'<a class="pill pill--light hero__btn" href="{RESUME_URL}" download>Download resume&nbsp;↓</a>' if RESUME_URL else f'<a class="pill pill--light hero__btn" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn profile&nbsp;↗</a>'
    resume_full = f'<a class="pill pill--dark roles__cta" href="{RESUME_URL}" download>Download full resume&nbsp;↓</a>' if RESUME_URL else f'<a class="pill pill--dark roles__cta" href="{LINKEDIN}" target="_blank" rel="noopener">Full profile on LinkedIn&nbsp;↗</a>'
    return head("Isabella Lutz — Product Designer & Design Lead", "Designing products that work — and leading the teams that ship them. Product design, design systems and team leadership across B2B SaaS, e-commerce and data products.") + nav("dark") + f"""<main>
<section class="hero">
  <div class="hero__top">
    <h1 class="display hero__title"><span class="line-mask"><span>Designing products</span></span><span class="line-mask" style="--d:.08s"><span><em>that work</em> — and</span></span><span class="line-mask" style="--d:.16s"><span><em>leading</em> the teams</span></span><span class="line-mask" style="--d:.24s"><span>that ship them.</span></span></h1>
    <a class="cta-circle hero__cta" href="/contact" data-magnetic>Let’s Talk&nbsp;&nbsp;↗</a>
  </div>
  <p class="hero__role" data-reveal>Product Designer &amp; Design Lead <i>·</i> 8 years <i>·</i> B2B SaaS, e-commerce and data products <i>·</i> Open to remote roles</p>
  <div class="hero__btns" data-reveal style="--d:.08s">{resume_btn}<a class="pill pill--outline hero__btn" href="#work">See case studies&nbsp;→</a></div>
  <div class="hero__stats">{stats}</div>
  <div class="hero__bottom">
    <hr class="divider divider--dark">
    <div class="hero__bar">
      <div class="hero__brandline"><span class="dots" aria-hidden="true"></span><span>Design that ships.<br>Teams that deliver.</span></div>
      <span>Based in:<br>Tandil, Argentina · GMT-3</span>
    </div>
  </div>
</section>

<section class="cases" id="work">
  <div class="cases__head"><span class="eyebrow eyebrow--dot">My work</span><h2 data-reveal>Case Studies</h2></div>
{''.join(case_row(c, i) for i, c in enumerate(CASES))}
  <div class="notes">
    <div class="notes__head"><span class="eyebrow">More work</span><h2 data-reveal>Shorter case notes</h2></div>
    <ul class="notes__list">
{notes}    </ul>
    <a class="u-link notes__more" href="/work">See more work&nbsp;→</a>
  </div>
</section>

<section class="roles" id="experience">
  <span class="eyebrow">Experience</span>
  <h2 data-reveal>Eight years. One thread:<br><em>making things work.</em></h2>
  <ol class="roles__list">
{roles}  </ol>
  {resume_full}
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
    <ul class="skills__list">{skills}</ul>
  </div>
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
      {f'<a class="book-call" href="{CALENDLY_URL}" target="_blank" rel="noopener"><span class="pill pill--dark">Book a 30-min call</span><span class="round" aria-hidden="true">↗</span></a>' if CALENDLY_URL else ''}
    </aside>
    <form class="form" data-mailto-form data-to="{EMAIL}" data-key="{WEB3FORMS_KEY}" data-reveal>
      <input type="checkbox" name="botcheck" class="sr-only" tabindex="-1" autocomplete="off" aria-hidden="true">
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


import hashlib
VERSION = hashlib.md5(b"".join((ROOT / f).read_bytes() for f in ["assets/css/main.css", "assets/js/main.js"])).hexdigest()[:8]
CASE_META = json.loads((ROOT / "assets/cases/index.json").read_text(encoding="utf-8"))


def _lum(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def _contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


SYSTEM = {
    "ferrum": dict(bg="#151515", tile="#222222", muted="#9A9A9A", accent="#66BB6A", dark="#011122", open=1,
        colors=[("green/700", "#005043", "Logo, brand on light"), ("green/600", "#007F4D", "Primary button, active tab, selected option"),
                ("green/500", "#389C5E", "KPI · active quotes"), ("green/300", "#66BB6A", "Confirmed status, active nav marker"),
                ("navy/950", "#011122", "Site headlines"), ("ink/900", "#151515", "CRM sidebar, footer, dark buttons"),
                ("gray/100", "#F6F6F6", "CRM canvas, fields"), ("sand/100", "#EDEBE8", "Warm surface"),
                ("orange/400", "#FFA767", "Orders · pending"), ("blue/500", "#2A98FF", "Credit · delivered · focus")],
        type_head=("/ Type (1 family · 18 styles)", "One grotesk for the store and the CRM.", "Neue Haas Grotesk Display Pro in 55 Roman, 65 Medium and 75 Bold. Each family opens on click and lists its styles, with the size and where each one is used."),
        stack="'Neue Haas Grotesk Display Pro','Helvetica Neue',Helvetica,Inter,sans-serif",
        families=[dict(name="Neue Haas Grotesk Display Pro", sample="Ferrum", big=True, role="Headlines, body, labels and numbers", meta="55 Roman, 65 Medium, 75 Bold · 10 to 90 px", open=True,
                       text="Calculadora de láminas", styles=[("Display/Hero", 90, 400, "Site hero"), ("Heading/H1", 45, 400, "Page titles"), ("Heading/H2", 30, 400, "Section titles"),
                       ("Title/Bold", 20, 700, "Card and product titles"), ("Body/M", 16, 400, "Body copy"), ("Label/M", 16, 500, "Buttons and tabs"), ("Display/KPI", 45, 700, "CRM figures"), ("Caption", 13, 400, "Captions and metadata")])],
        note="The store and the CRM use Neue Haas Grotesk Display Pro; this page shows it where your device has it, and a close grotesk where it doesn’t."),
    "interschool": dict(bg="#0E1B3D", tile="#18264D", muted="#A9AFC2", accent="#F15D25", dark="#0E1B3D", open=0,
        colors=[("blue/500", "#20439B", "brand/primary · primary actions"), ("blue/700", "#162D69", "text/primary · primary hover"), ("blue/900", "#122450", "text/strong"),
                ("blue/50", "#EAF0F4", "brand/primary-soft"), ("orange/500", "#F15D25", "brand/accent"), ("gray/100", "#F2F2F2", "bg/page"),
                ("green/500", "#4AD991", "status/success"), ("red/500", "#FF7285", "status/error"), ("yellow/500", "#FFCA83", "status/warning"), ("violet/500", "#A4A1FB", "status/info")],
        type_head=("/ Type (1 family · 11 styles)", "Inter, from display to caption.", "Eleven text styles in four weights cover the portals, the back office and the Android app. The family opens on click and lists its styles."),
        stack="Inter,sans-serif",
        families=[dict(name="Inter", sample="InterSchool", big=True, role="Every screen, web and Android", meta="Light, Regular, Medium, Semi Bold · 10 to 50 px", open=True, text="Colegiatura de diciembre",
                       styles=[("Display", 50, 600, "Display"), ("Heading/H1", 28, 600, "Page titles"), ("Heading/H2", 24, 500, "Section titles"), ("Heading/H3", 20, 500, "Card titles"),
                               ("Body/Large", 16, 300, "Lead text"), ("Body/Default", 14, 400, "Body copy"), ("Body/Small", 12, 400, "Secondary text"), ("Label/Default", 12, 500, "Labels and buttons"), ("Caption", 10, 500, "Captions")])],
        note=""),
    "casa-aurelia": dict(bg="#040F2D", tile="#0B1A44", muted="#A9AFC2", accent="#B8AC86", dark="#040F2D", open=3,
        colors=[("Noche 900", "#040F2D", ""), ("Noche 800", "#0B1A44", ""), ("Noche 700", "#1B2A57", ""), ("Latón 500", "#877B59", "Primary buttons and accents"),
                ("Latón 300", "#B8AC86", ""), ("Piedra 100", "#EEF0EE", ""), ("Tinta 300", "#A9AFC2", ""), ("Verde 600", "#2F6B4F", ""), ("Rojo 600", "#9B2C2C", "")],
        type_head=("/ Type (2 families · 70 styles)", "A classic serif for names, a quiet sans for everything else.", "Each family opens on click and lists its styles, with the size and where it is used."),
        stack="Avenir,'Avenir Next','Nunito Sans','Segoe UI',system-ui,sans-serif",
        families=[dict(name="Sabon", sample_img=("sabon", 529), role="Names, titles and numbers", meta="Regular · 24 to 128 px", open=False, img_sizes=[("Regular", 128, 529), ("Regular", 24, 100)]),
                  dict(name="Avenir", sample="Nuestros ejemplares", sample_css="font-size:14px;letter-spacing:2.8px;text-transform:uppercase", role="Body, labels, data and buttons", meta="Light, Roman, Medium, Heavy · 12 to 16 px", open=True,
                       styles_css=[("Texto/Base · 15", "Body copy", "font-weight:400;font-size:15px;max-width:453px", "Casa Aurelia cría doberman, pastor alemán y malinois belga en el campo, en México. Pocas camadas al año, padres a la vista y cada animal con su nombre y su linaje."),
                                   ("Texto/Light · 15", "Long reads", "font-weight:300;font-size:15px;letter-spacing:1px;max-width:333px", "Criamos en el campo, con los padres a la vista. Puedes visitarnos antes de decidir."),
                                   ("Botón/Base · 16", "Buttons", "font-weight:500;font-size:16px", "Explorar ejemplares"),
                                   ("Eyebrow/Sección · 14", "Section labels", "font-weight:500;font-size:14px;letter-spacing:2.8px;text-transform:uppercase", "Nuestras razas"),
                                   ("Dato/Etiqueta · 16", "Data labels in profiles", "font-weight:300;font-size:16px;letter-spacing:.4px", "Tipo"),
                                   ("Dato/Valor · 15", "Data values in profiles", "font-weight:800;font-size:15px;letter-spacing:1px", "Raza principal"),
                                   ("Pestaña/Activa · 16", "Active tab", "font-weight:800;font-size:16px", "Perfil"),
                                   ("Pie/Legal · 12", "Footer and legal", "font-weight:400;font-size:12px", "© 2026 Casa Aurelia. Todos los derechos reservados.")])],
        note=""),
    "idric": dict(bg="#00546B", tile="#0B6379", muted="#A9D3DC", accent="#33D676", dark="#343D41", open=0,
        colors=[("Teal", "#009EB0", "Surfaces and large headings"), ("Deep Teal", "#00546B", "Small text and links (2026 refinement)"), ("Charcoal", "#343D41", ""),
                ("Signal Green", "#33D676", "Every call to action"), ("Lime", "#69D633", ""), ("Sand", "#F9F9F8", "")],
        type_head=("/ Type (1 family · 3 weights)", "SF Pro Display, on a 12-column grid.", "Three weights on the shipped site, set on a 12-column grid at 1366 px. The family opens on click and lists its styles."),
        stack="'SF Pro Display',-apple-system,BlinkMacSystemFont,Inter,sans-serif",
        families=[dict(name="SF Pro Display", sample="iDric", big=True, role="Every page of the site", meta="Regular, Medium, Bold · 18 to 80 px", open=True, text="Make IT simple",
                       styles=[("Display", 80, 700, "Hero"), ("Heading", 50, 700, "Section titles"), ("Lead", 26, 400, "Lead text"), ("Body", 18, 400, "Body copy")])],
        note="The live site uses SF Pro Display; this page shows it on Apple devices and a close sans elsewhere."),
}


def band_html(slug):
    S = SYSTEM[slug]; out = []
    for i, (n, h, role) in enumerate(S["colors"]):
        fg = "#FFFFFF" if _contrast(h, "#FFFFFF") >= _contrast(h, S["dark"]) else S["dark"]
        r = _contrast(h, fg)
        grade = "AAA" if r >= 7 else "AA" if r >= 4.5 else "AA large" if r >= 3 else "Below AA"
        meta = f"{h}&nbsp;&nbsp;·&nbsp;&nbsp;{role}" if role else h
        op = i == S["open"]
        out.append(f"""<button class="swatch{' is-open' if op else ''}" style="--sw:{h};--fg:{fg}" aria-expanded="{'true' if op else 'false'}">
  <span class="swatch__n">{i + 1:02d}</span><span class="swatch__hex">{h}</span>
  <span class="swatch__info"><strong>{n}</strong><span>{meta}</span><em>{grade} · {r:.1f}:1 with {'white' if fg == '#FFFFFF' else 'dark'} text</em></span>
</button>""")
    return f'<div class="case-sec ca-band" data-band style="background:{S["bg"]}">' + "".join(out) + "</div>"


def type_html(slug):
    S = SYSTEM[slug]; t = f"/assets/cases/{slug}/type/"; e, title, para = S["type_head"]; fams = []
    for fi, f in enumerate(S["families"]):
        if "sample_img" in f:
            k, w = f["sample_img"]; sample = f'<img src="{t}{k}.webp" alt="" style="width:{w}px" loading="lazy">'
            rows = "".join(f'<li><span class="tl__dash"></span><span class="tl__name">{f["name"]} · {wt} · {px}</span><span class="tl__sample"><img src="{t}{k}.webp" alt="" style="width:{iw}px" loading="lazy"></span><span class="tl__role"></span></li>' for wt, px, iw in f["img_sizes"])
        else:
            big = f.get("big"); css = f.get("sample_css", "font-size:64px;letter-spacing:-0.02em;line-height:1" if big else "font-size:15px")
            sample = f'<span class="tl__font" style="font-family:{S["stack"]};{css}">{f["sample"]}</span>'
            if "styles_css" in f:
                rows = "".join(f'<li><span class="tl__dash"></span><span class="tl__name">{lab}</span><span class="tl__sample"><span class="tl__font" style="font-family:{S["stack"]};{c2}">{txt}</span></span><span class="tl__role">{role}</span></li>' for lab, role, c2, txt in f["styles_css"])
            else:
                rows = "".join(f'<li><span class="tl__dash"></span><span class="tl__name">{st} · {px}</span><span class="tl__sample"><span class="tl__font" style="font-family:{S["stack"]};font-weight:{wt};font-size:{min(px, 56)}px;letter-spacing:{"-0.02em" if px > 30 else "0"};line-height:1.15">{f["text"]}</span></span><span class="tl__role">{role}</span></li>' for st, px, wt, role in f["styles"])
        op = f.get("open")
        fams.append(f"""<div class="tl__fam{' is-open' if op else ''}">
      <button class="tl__row" aria-expanded="{'true' if op else 'false'}"><span class="tl__n">{fi + 1:02d}</span><span class="tl__sample">{sample}<b>{f['name']}</b></span><span class="tl__meta">{f['role']}<small>{f['meta']} <i>▾</i></small></span></button>
      <ul class="tl__styles">{rows}</ul>
    </div>""")
    note = f'<p class="sys-note">{S["note"]}</p>' if S["note"] else ""
    return f"""<div class="case-sec ca-type" style="background:{S['bg']};--accent:{S['accent']};--muted:{S['muted']}">
  <div class="sys-head"><span>{e}</span><div><h2>{title}</h2><p>{para}</p></div></div>
  <div class="tl" data-typelist>
    {''.join(fams)}
  </div>{note}
</div>"""


def case_page(c, nxt):
    secs = CASE_META[c["slug"]]
    hero = secs[0]
    figs = []
    for i, sec in enumerate(secs):
        if "html" in sec:
            figs.append(band_html(c["slug"]) if sec["html"] == "band" else type_html(c["slug"])); continue
        n = sec["file"]
        src = f"/assets/cases/{c['slug']}/{n}"
        eager = 'fetchpriority="high"' if i == 0 else 'loading="lazy" decoding="async"'
        img = (f'<img src="{src}-sm.webp" srcset="{src}-sm.webp 1440w, {src}.webp 2880w" sizes="100vw" '
               f'width="{sec["w"]}" height="{sec["h"]}" alt="{c["name"]} case study — {sec["name"].split("·")[-1].strip()}" {eager}>')
        m = mobile.section(c["slug"], sec, i)
        d = " d-only" if m else ""
        if i == 0:
            top = 40 / sec["h"] * 100
            figs.append(f'<div class="case-sec case-sec--hero{d}">{img}<a class="case-sec__back" href="/#work" style="top:{top:.2f}%" aria-label="Back to all work"></a></div>')
        else:
            figs.append(f'<div class="case-sec{d}" data-reveal>{img}</div>')
        if m:
            figs.append(m)
    return head(f"{c['name']} — Case study · Isabella Lutz", c["sub"].replace("<br>", " ") + ".") + nav("dark") + f"""<main class="case">
<h1 class="sr-only">{c['name']} — case study</h1>
{chr(10).join(figs)}
<a class="next-case" href="/work/{nxt['slug']}">
  <span class="next-case__label">Next case</span>
  <span class="next-case__title">{nxt['name']}<span class="next-case__arrow" aria-hidden="true">→</span></span>
</a>
</main>
""" + footer(compact=True)


WORK_FILTERS = [("all", "All"), ("product", "Product &amp; UX"), ("web", "Web &amp; Brand"), ("lead", "Leadership")]
WORK_CATS = {"ferrum": "product web", "interschool": "product", "casa-aurelia": "web", "idric": "web lead"}


def work_page():
    pills = "".join(f'<button class="wfilter{" is-on" if k == "all" else ""}" data-filter="{k}">{t}</button>' for k, t in WORK_FILTERS)
    cards = "".join(f"""    <a class="wcard" href="/work/{c['slug']}" data-cat="{WORK_CATS[c['slug']]}" data-reveal style="--d:{(i % 2) * .1:.1f}s">
      <div class="wcard__img"><img src="/assets/img/work/{c['slug']}.webp?v={hashlib.md5((ROOT / f"assets/img/work/{c['slug']}.webp").read_bytes()).hexdigest()[:8]}" alt="{c['name']} mockup" width="1500" height="1000" loading="{'eager' if i < 2 else 'lazy'}"></div>
      <div class="wcard__row"><h2>{c['name']}</h2><span>/{i + 1:02d}</span></div>
      <p>{c['sub'].replace('<br>', ' ')}.</p>
      <div class="wcard__tags">{''.join(f'<span>{t}</span>' for t in c['tags'])}</div>
    </a>
""" for i, c in enumerate(CASES))
    return head("My Work — Isabella Lutz", "Case studies by Isabella Lutz: product design, design systems and web across B2B SaaS, e-commerce and data products.") + nav("dark") + f"""<main class="workpage">
  <section class="workpage__hero">
    <h1 class="workpage__title"><span class="line-mask"><span>My <em>Work</em></span></span></h1>
    <p data-reveal>Product, web and brand work from eight years in agencies and my own studio — plus the operations, QA and team leadership behind it.</p>
    <div class="wfilters" role="group" aria-label="Filter case studies">{pills}</div>
  </section>
  <section class="workpage__grid" id="work">
    <span class="eyebrow">Case studies · <span data-count>{len(CASES):02d}</span></span>
    <div class="wgrid">
{cards}    </div>
  </section>
  <section class="workpage__cta">
    <h2>Like what you see? <em>Let’s talk.</em></h2>
    <a class="cta-circle" href="/contact" data-magnetic>Let’s Talk&nbsp;&nbsp;↗</a>
  </section>
</main>
""" + footer(compact=True)


SHORT = [dict(
    slug="monkey-digital", n=8, name="Monkey Digital", c="#3F19AC",
    sub="A website for a digital marketing agency — five services, case studies and a blog, on one system.",
    pills=["Web &amp; Brand Designer", "Marketing agency", "2026"],
    lead="One site for five services that had to read as one agency.",
    cols=[("The problem", "[What the agency had before and what it asked for — confirm.]"),
          ("What I did", "The brand and the whole site: home, five service pages, case studies, blog and contact, on desktop and mobile, with its design system and a graphic drawn for each service."),
          ("What shipped", "[Live date and anything measurable — confirm.]")],
    meta="Role&nbsp; Web &amp; brand designer &nbsp;·&nbsp; Year&nbsp; 2026 &nbsp;·&nbsp; Timeline&nbsp; [confirm] &nbsp;·&nbsp; Platforms&nbsp; Desktop + mobile &nbsp;·&nbsp; Tools&nbsp; Figma, [confirm]",
    url="monkeydigital.com",
    pages=[("performance", "Performance marketing", 3717), ("seo", "SEO &amp; content", 3623), ("web", "Websites built for SEO", 3799),
           ("multimedia", "Multimedia", 3831), ("branding", "Branding &amp; identity", 3725)],
    graphics=[("g1", "Performance marketing"), ("g2", "SEO &amp; content"), ("g3", "Websites built for SEO"), ("g4", "Multimedia"), ("g5", "Branding &amp; identity")],
    kd=("Two decisions that let five services read as one agency.", "One structure every service page shares, and one graphic drawn for each service."),
    decisions=[
        ("One template for five services.", "Each service — performance, SEO, web, multimedia, branding — needed its own pitch, without designing five different sites.",
         "One service template: a hero with its own graphic, the benefits, an accordion with the approach, the channels and an FAQ. A new service is assembly, not design.",
         [("phones", "Performance marketing and contact pages on two phones", 1860, 8)]),
        ("One graphic per service, drawn by hand.", "Marketing services are abstract; stock images make every agency look the same.",
         "Each service hero explains the work with its own drawing — campaign terms falling into place, a traffic curve, a layout grid — in the brand colours.",
         [("g1", "Performance marketing graphic", 1416, 0), ("g2", "SEO and content graphic", 1416, 0)]),
    ],
    colors=[("Dark Gray", "#232324", "Text, dark cards"), ("Night", "#271A54", "Header, footer, dark sections"), ("Blue", "#2561D9", "Primary call to action"),
            ("Orange", "#DC4924", "Hover and send buttons"), ("Violet", "#3F19AC", "Brand symbol"), ("Lilac", "#9473F2", "Brand accent"), ("White", "#FFFFFF", "Surfaces")],
    color_head="Night violet for the brand, blue to act, orange on hover.",
    outcome="[One line on what happened after launch — confirm.]",
    next=("ferrum", "Ferrum"),
)]


def _img(slug, k, alt, w, h, cls="", eager=False):
    src = f"/assets/cases/{slug}/{k}"
    return (f'<img class="{cls}" src="{src}-sm.webp" srcset="{src}-sm.webp 1200w, {src}.webp 2400w" sizes="(max-width: 900px) 100vw, 1376px" '
            f'width="{w}" height="{h}" alt="{alt}" {"fetchpriority=high" if eager else "loading=lazy decoding=async"}>')


MONKEY_COMPONENTS = """<div class="mk" data-reveal>
  <div class="mk-tile mk-w100"><span class="mk-lab">Header · desktop</span>
    <div class="mk-hdr"><img src="/assets/cases/monkey-digital/logo-white.webp" width="160" height="46" alt="Monkey Digital logo"><nav><span>Servicios</span><span>Casos de éxito</span><span>Empresa</span></nav><span class="mk-btn mk-blue">GO&nbsp;→</span></div></div>
  <div class="mk-tile mk-w66"><span class="mk-lab">Button · type × state</span>
    <div class="mk-row"><span class="mk-st">Default</span><span class="mk-btn mk-blue">Solicitar diagnóstico&nbsp;→</span><span class="mk-link">Agenda una consultoría&nbsp;→</span><span class="mk-chip">Estrategia de Contenidos</span><span class="mk-btn mk-ghost">Casos de éxito&nbsp;→</span></div>
    <div class="mk-row"><span class="mk-st">Hover</span><span class="mk-btn mk-orange">Solicitar diagnóstico&nbsp;→</span><span class="mk-link mk-link--hover">Agenda una consultoría&nbsp;→</span><span class="mk-chip mk-chip--on">Estrategia de Contenidos</span><span class="mk-btn mk-blue">Casos de éxito&nbsp;→</span></div></div>
  <div class="mk-tile mk-w33"><span class="mk-lab">Interest chips · selected / default</span>
    <div class="mk-dark mk-chips"><span class="mk-chip mk-chip--on">SEO</span><span class="mk-chip">Estrategia de Contenidos</span><span class="mk-chip">Branding</span><span class="mk-chip">Creación de sitio web</span><span class="mk-chip">Edición de Video</span><span class="mk-chip">Otro</span></div></div>
  <div class="mk-tile mk-w66"><span class="mk-lab">Growth-system stage · four states</span>
    <div class="mk-stages"><span class="mk-s1">Diagnóstico</span><span class="mk-s2">Estrategia</span><span class="mk-s3">Ejecución</span><span class="mk-s4">Escalamiento</span></div>
    <div class="mk-cards"><div class="mk-s1"><b>Diagnóstico estratégico</b>Entendemos dónde estás para definir hacia dónde ir.</div><div class="mk-s2"><b>Definición del roadmap</b>Convertimos el análisis en un plan accionable.</div><div class="mk-s3"><b>Implementación</b>Ejecutamos con foco en resultados, no en tareas.</div><div class="mk-s4"><b>Medición y evolución</b>Transformamos datos en decisiones de crecimiento.</div></div></div>
  <div class="mk-tile mk-w33"><span class="mk-lab">Result card · default / hover</span>
    <div class="mk-results"><div class="mk-res"><strong>+400%</strong>Retorno promedio en campañas de performance marketing.</div><div class="mk-res mk-res--hover"><strong>+400%</strong>Retorno promedio en campañas de performance marketing.</div></div></div>
  <div class="mk-tile mk-w66"><span class="mk-lab">FAQ accordion · closed / open</span>
    <div class="mk-faq"><div><b>¿El contenido se adapta a redes sociales?</b><i>+</i></div><div><b>¿Se pueden producir contenidos educativos o corporativos?</b><i>—</i><p>Sí. También trabajamos con contenido institucional, educativo y de posicionamiento profesional.</p></div></div></div>
  <div class="mk-tile mk-w33"><span class="mk-lab">Form field · default / focus</span>
    <div class="mk-dark mk-form"><label>Nombre<span></span></label><label class="is-focus">Email<em>jane@empresa.com</em><span></span></label><span class="mk-btn mk-orange mk-full">Enviar</span></div></div>
  <div class="mk-tile mk-w66"><span class="mk-lab">Approach accordion · numbered</span>
    <div class="mk-num"><div><b><u>03.</u> Rendimiento y velocidad</b><i>+</i></div><div><b><u>04.</u> Escalabilidad digital</b><i>—</i><p>El sitio se desarrolla pensando en su evolución futura: SEO, campañas, contenido multimedia y nuevas secciones.</p><p class="mk-blue-t">De esta forma el sitio se convierte en una base sólida para el crecimiento.</p></div></div></div>
  <div class="mk-tile mk-w33"><span class="mk-lab">Blog card</span>
    <div class="mk-blog"><div class="mk-meta"><span><i></i>Autor</span><span>10 Agosto 24</span></div><div class="mk-ph"></div><b>Tendencias clave en marketing digital para 2025</b></div></div>
</div>"""


def short_page(c):
    sl = c["slug"]
    pills = "".join(f"<span>{p}</span>" for p in c["pills"])
    cols = "".join(f'<div><h3>{h}</h3><p>{b}</p></div>' for h, b in c["cols"])
    sw = []
    for i, (n, h, role) in enumerate(c["colors"]):
        fg = "#FFFFFF" if _contrast(h, "#FFFFFF") >= _contrast(h, "#111111") else "#111111"
        r = _contrast(h, fg); grade = "AAA" if r >= 7 else "AA" if r >= 4.5 else "AA large" if r >= 3 else "Below AA"
        sw.append(f'<button class="swatch{" is-open" if i == 2 else ""}" style="--sw:{h};--fg:{fg}" aria-expanded="{"true" if i == 2 else "false"}"><span class="swatch__n">{i + 1:02d}</span><span class="swatch__hex">{h}</span>'
                  f'<span class="swatch__info"><strong>{n}</strong><span>{h}&nbsp;&nbsp;·&nbsp;&nbsp;{role}</span><em>{grade} · {r:.1f}:1 with {"white" if fg == "#FFFFFF" else "dark"} text</em></span></button>')
    decs = []
    for i, (t, ten, dec, imgs) in enumerate(c["decisions"]):
        figs = "".join(f'<figure class="sc-dimg" style="--r:{r}px" data-reveal>{_img(sl, k, alt, 2480, h)}</figure>' for k, alt, h, r in imgs)
        decs.append(f"""<section class="sc-dec{' sc-dec--alt' if i % 2 == 0 else ''}">
  <div class="sc-dec__head"><span class="sc-dec__n">{i + 1:02d}</span><div><h2 data-reveal>{t}</h2>
    <div class="sc-dec__cols"><div><span>The tension</span><p>{ten}</p></div><div><span>The decision</span><p class="is-ink">{dec}</p></div></div></div></div>
  {figs}
</section>""")
    pages = "".join(f'<figure class="sc-page"><div class="sc-page__win"><div class="sc-browser__bar"><i></i><i></i><i></i></div><div class="sc-page__view"><img src="/assets/cases/{sl}/p-{k}.webp" width="800" height="{h}" alt="{n} page" loading="lazy" decoding="async" style="--h:{h}"></div></div><figcaption>{n}</figcaption></figure>' for k, n, h in c["pages"])
    gfx = "".join(f'<figure class="sc-gfx__item">{_img(sl, k, n + " graphic", 2480, 1416)}<figcaption>{n}</figcaption></figure>' for k, n in c["graphics"])
    nx_slug, nx_name = c["next"]
    return head(f"{c['name']} — Short case · Isabella Lutz", c["sub"]) + nav("dark") + f"""<main class="sc" style="--accent:{c['c']}">
<section class="sc-hero">
  <a class="sc-back" href="/#work">←&nbsp;&nbsp;ALL WORK</a>
  <span class="sc-kicker">/{c['n']:02d} — Short case</span>
  <h1 class="sc-title"><span class="line-mask"><span>{c['name']}</span></span></h1>
  <p class="sc-sub" data-reveal>{c['sub']}</p>
  <div class="sc-pills" data-reveal>{pills}</div>
  <div class="sc-cover" data-reveal>{_img(sl, "hero", c['name'] + " home page on a laptop", 2480, 1860, eager=True)}</div>
</section>
<section class="sc-over">
  <span class="sc-eyebrow">/ Overview</span>
  <h2 data-reveal>{c['lead']}</h2>
  <div class="sc-cols" data-reveal>{cols}</div>
  <p class="sc-meta">{c['meta']}</p>
</section>
<section class="sc-block sc-block--dark">
  <div class="sc-head"><span class="sc-eyebrow">/ The site</span><h2 data-reveal>One template for five services.</h2><p>Each service needed its own pitch without designing five sites: a hero with its own graphic, the benefits, an accordion with the approach, the channels and an FAQ. Hover a page to scroll it.</p></div>
  <div class="sc-pages" data-reveal>{pages}</div>
  <p class="sc-hint">Swipe to see all five&nbsp;&nbsp;→</p>
</section>
<section class="sc-full" data-reveal>{_img(sl, "phones", "Performance marketing and contact pages on two phones", 2480, 1860)}</section>
<section class="sc-block sc-block--light">
  <div class="sc-head"><span class="sc-eyebrow">/ Drawn by hand</span><h2 data-reveal>One graphic per service, drawn for it.</h2><p>Marketing services are abstract, and stock images make every agency look the same. Each service hero explains the work with its own drawing, in the brand colours.</p></div>
  <div class="sc-gfx" data-reveal>{gfx}</div>
  <p class="sc-hint">Swipe to see all five&nbsp;&nbsp;→</p>
</section>
<section class="sc-block sc-block--night">
  <div class="sc-head"><span class="sc-eyebrow">/ Color ({len(c['colors'])})</span><h2 data-reveal>{c['color_head']}</h2><p>Each swatch opens on hover.</p></div>
</section>
<div class="ca-band sc-band2" data-band style="background:#271A54">{"".join(sw)}</div>
<section class="sc-block sc-block--night">
  <div class="sc-head"><span class="sc-eyebrow">/ Components</span><h2 data-reveal>Built once, shared by every service page.</h2></div>
  {MONKEY_COMPONENTS}
</section>
<a class="next-case" href="/work/{nx_slug}">
  <span class="next-case__label">Next case</span>
  <span class="next-case__title">{nx_name}<span class="next-case__arrow" aria-hidden="true">→</span></span>
</a>
</main>
""" + footer(compact=True)


def write(path, html):
    p = ROOT / path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(html, encoding="utf-8"); print("wrote", path)


if __name__ == "__main__":
    write("index.html", home())
    write("contact/index.html", contact())
    write("work/index.html", work_page())
    for i, c in enumerate(CASES):
        write(f"work/{c['slug']}/index.html", case_page(c, CASES[(i + 1) % len(CASES)]))
    for c in SHORT:
        write(f"work/{c['slug']}/index.html", short_page(c))
