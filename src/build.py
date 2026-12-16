#!/usr/bin/env python3
"""Builds harshalisaigal.com. Run from anywhere:  python3 src/build.py
Writes every page into the folder above this script.

The site is a bookcase: navy cubbies in a blue frame, decorated spines, and each
page is a book with its own cover (COVERS). The plain spines are drawn in script.js.

Photo: save a portrait as photo.jpg in the repo root and rebuild. Until then the About me
book stands in the photo cubby on the home page."""
import hashlib
import math
import os

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = "harshalisaigal70@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/harshali-saigal-41b6a723a/"
GITHUB = "https://github.com/harshali0107"
SITE = "https://harshalisaigal.com/"


def v(name):
    """style.css -> style.css?v=1a2b3c4d, so browsers never pair a new page with an old cached file."""
    with open(os.path.join(OUT, name), "rb") as fh:
        return f"{name}?v={hashlib.md5(fh.read()).hexdigest()[:8]}"


HAS_PHOTO = os.path.exists(os.path.join(OUT, "photo.jpg"))

# page registry: file, spine title, short title, cover colour, text on it
PAGES_META = [
    ("about.html",        "About me",         "About me",             "#b8442f", "#fdf3e2"),
    ("arifac.html",       "ARIFAC",           "ARIFAC",               "#2f57c4", "#fdf3e2"),
    ("policy.html",       "Policy &amp; RegTech", "Policy &amp; RegTech", "#7d2b2d", "#fdf3e2"),
    ("departurekit.html", "DepartureKit",     "DepartureKit",         "#a9c3d9", "#15182b"),
    ("xircls.html",       "XIRCLS",           "XIRCLS",               "#efe1c6", "#15182b"),
    ("notebook.html",     "The Notebook",     "The Notebook",         "#5b2231", "#fdf3e2"),
    ("offduty.html",      "Off the clock",    "Off the clock",        "#23594f", "#fdf3e2"),
    ("contact.html",      "Write to me",      "Write to me",          "#e0a045", "#15182b"),
]
IDX = {p[0]: i for i, p in enumerate(PAGES_META)}

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Gloock&family=Albert+Sans:ital,wght@0,400;0,500;0,700;1,400&family=Anton&family=Limelight&family=Unbounded:wght@700&family=Abril+Fatface&family=Rye&display=swap" rel="stylesheet">')
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%2315182b'/%3E"
           "%3Crect x='10' y='12' width='13' height='44' fill='%23f0a63a'/%3E%3Crect x='23' y='20' width='11' height='36' fill='%232f57c4'/%3E"
           "%3Cpath d='M38 22l10-3 9 34-10 3z' fill='%23b8442f'/%3E%3Crect y='56' width='64' height='8' fill='%23465a92'/%3E%3C/svg%3E")


# ------------------------------------------------------------------ covers (212 x 300)
def _t(font, size, y, fill, text, x=106):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{font}" font-size="{size}" fill="{fill}">{text}</text>'


def _ring(n, r, cx, cy, q, fill):
    return "".join(f'<circle cx="{cx + r * math.cos(i / n * math.tau - math.pi / 2):.1f}" cy="{cy + r * math.sin(i / n * math.tau - math.pi / 2):.1f}" r="{q}" fill="{fill}"/>' for i in range(n))


_bg = '<rect width="212" height="300" fill="{}"/>'.format
COVERS = {
    "about": _bg("#b8442f") + '<path d="M106 112l44 92-30 66H92l-28-66z" fill="#f3ead9"/><path d="M106 112v92" stroke="#b8442f" stroke-width="4"/><circle cx="106" cy="208" r="9" fill="#b8442f"/><path d="M84 270h44v30H84z" fill="#e0a045"/>' + _t("Gloock", 34, 66, "#f3ead9", "About me"),
    "arifac": _bg("#2f57c4") + "".join(f'<path d="M{i * 9.6:.1f} 300Q{i * 9.6:.1f} 190 106 148" stroke="#f3ead9" stroke-width="2.4" fill="none"/>' for i in range(23)) + '<circle cx="106" cy="138" r="30" fill="#f0a63a"/>' + _t("Anton", 62, 84, "#f3ead9", "ARIFAC"),
    "certs": _bg("#e0a045") + '<path d="M0 300V250H53V212H106V174H159V136H212V300Z" fill="#5b2231"/><circle cx="184" cy="112" r="17" fill="#f3ead9"/>' + _t("Abril Fatface", 28, 48, "#5b2231", "Certifications") + _t("Abril Fatface", 22, 76, "#5b2231", "from scratch"),
    "finsight": _bg("#1f5248") + '<circle cx="106" cy="186" r="46" fill="#e5b85c"/>' + _ring(8, 72, 106, 186, 13, "#f3ead9") + _t("Limelight", 39, 70, "#f3ead9", "FinSight"),
    "policy": _bg("#7d2b2d") + _t("Gloock", 250, 262, "#e9a77c", "§") + '<rect y="20" width="212" height="54" fill="#f3ead9"/>' + _t("Gloock", 24, 55, "#7d2b2d", "Policy &amp; RegTech"),
    "departurekit": _bg("#a9c3d9") + '<circle cx="158" cy="112" r="26" fill="#f0a63a"/><path d="M80 168V146h52v22" fill="none" stroke="#3a1a2a" stroke-width="8"/><rect x="30" y="166" width="152" height="104" fill="#b8442f"/><path d="M58 166v104M154 166v104" stroke="#f3d9ae" stroke-width="9"/><rect y="270" width="212" height="30" fill="#1d2b57"/>' + _t("Rye", 25, 56, "#1d2b57", "Departure") + _t("Rye", 25, 86, "#1d2b57", "Kit"),
    "xircls": _bg("#efe1c6") + '<g fill="none" stroke-width="15"><circle cx="78" cy="148" r="50" stroke="#2f57c4"/><circle cx="134" cy="148" r="50" stroke="#b8442f"/><circle cx="106" cy="198" r="50" stroke="#15182b"/></g>' + _t("Unbounded", 28, 58, "#15182b", "XIRCLS"),
    "notebook": _bg("#5b2231") + '<g transform="translate(46 98) scale(.68)"><rect x="20" width="140" height="274" rx="20" fill="#d98a6a"/><rect x="34" y="16" width="42" height="42" rx="12" fill="#5b2231"/><circle cx="55" cy="37" r="11" fill="#f3ead9"/><path d="M98 120l62 34v82H60v-82z" transform="rotate(9 110 180)" fill="#f3ead9"/><circle cx="106" cy="152" r="6" fill="#15182b"/></g>' + _t("Abril Fatface", 33, 62, "#e9a77c", "Notebook"),
    "offduty": _bg("#23594f") + '<path d="M106 132v-12a13 13 0 1 1 13-13" fill="none" stroke="#e5b85c" stroke-width="6"/><path d="M106 130L24 178h164z" fill="none" stroke="#e5b85c" stroke-width="7" stroke-linejoin="round"/><path d="M58 178h96l14 122H44z" fill="#d98a6a"/><path d="M84 178h44l-22 36z" fill="#23594f"/><path d="M106 214v86" stroke="#23594f" stroke-width="4"/>' + _t("Limelight", 27, 60, "#f3ead9", "Off the clock"),
    "contact": _bg("#e0a045") + '<rect x="24" y="128" width="164" height="112" fill="#f3ead9"/><path d="M24 128l82 66 82-66" fill="none" stroke="#b8442f" stroke-width="6"/><circle cx="106" cy="196" r="17" fill="#b8442f"/>' + _t("Gloock", 32, 66, "#15182b", "Write to me"),
}


def cover(key):
    return f'<svg viewBox="0 0 212 300" aria-hidden="true">{COVERS[key]}<rect width="7" height="300" fill="#000" opacity=".18"/></svg>'


# ------------------------------------------------------------------ things that sit on the shelves
CASE = '<svg width="210" height="170" viewBox="0 0 210 170" aria-hidden="true"><path d="M70 44V14h70v30" fill="none" stroke="#e5b85c" stroke-width="9"/><rect y="42" width="210" height="128" fill="#b8442f"/><path d="M42 42v128M168 42v128" stroke="#f3d9ae" stroke-width="12"/><rect x="82" y="84" width="46" height="30" fill="#f3ead9"/><path d="M90 94h30M90 103h20" stroke="#2f57c4" stroke-width="3"/></svg>'
PHONE = '<svg width="180" height="290" viewBox="0 0 180 290" aria-hidden="true"><rect x="20" width="140" height="274" rx="20" fill="#d98a6a"/><rect x="34" y="16" width="42" height="42" rx="12" fill="#5b2231"/><circle cx="55" cy="37" r="11" fill="#f3ead9"/><path d="M98 120l62 34v82H60v-82z" transform="rotate(9 110 180)" fill="#f3ead9"/><circle cx="106" cy="152" r="6" fill="#15182b"/><text x="106" y="212" transform="rotate(9 110 180)" text-anchor="middle" font-family="Gloock" font-size="44" fill="#b8442f">₹₹₹</text><rect y="274" width="180" height="16" fill="#23594f"/></svg>'
CUP = '<svg width="190" height="260" viewBox="0 0 190 260" aria-hidden="true"><path d="M52 150L34 22l14-18 10 16 20 130z" fill="#e0a045"/><path d="M34 22L48 4l10 16z" fill="#f3d9ae"/><path d="M84 150V30h20v120z" fill="#2f57c4"/><path d="M84 30l10-26 10 26z" fill="#f3ead9"/><path d="M116 150l22-112 18 4-20 108z" fill="#b8442f"/><path d="M138 38l14-24 4 28z" fill="#e5b85c"/><path d="M30 136h130l-12 124H42z" fill="#efe1c6"/><path d="M33 168h124M40 232h110" stroke="#2f57c4" stroke-width="7"/><path d="M42 200q13-16 26 0t26 0 26 0 26 0" stroke="#b8442f" stroke-width="5" fill="none"/></svg>'
CLOTH = '<svg width="220" height="210" viewBox="0 0 220 210" aria-hidden="true"><path d="M8 210v-34q0-12 12-12h180q12 0 12 12v34z" fill="#23594f"/><path d="M14 164v-30q0-12 12-12h172q12 0 12 12v30z" fill="#e0a045"/><path d="M30 122v42M58 122v42M86 122v42M114 122v42M142 122v42M170 122v42M196 122v42" stroke="#5b2231" stroke-width="5"/><path d="M6 122V92q0-12 12-12h178q12 0 12 12v30z" fill="#b8442f"/><path d="M20 101h176" stroke="#f3d9ae" stroke-width="6" stroke-dasharray="6 10"/><path d="M18 80V52q0-12 12-12h164q12 0 12 12v28z" fill="#2f57c4"/><path d="M84 40q28 30 56 0z" fill="#15182b"/></svg>'


def books(fill, cls="", kind="fill"):
    """An empty cubby that script.js fills with spines. fill = share of the width; kind='lean' for two leaning books."""
    return f'<div class="c books {cls}" data-{kind}="{fill}" aria-hidden="true"></div>'


def head(title, desc, path="index.html"):
    url = SITE if path == "index.html" else SITE + path
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}share.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#465a92">
  <link rel="icon" href="{FAVICON}">
  {FONTS}
  <link rel="stylesheet" href="{v("style.css")}">
</head>'''


def links_line():
    return f'<a class="ln" href="{LINKEDIN}">LinkedIn</a><a class="ln" href="{GITHUB}">GitHub</a>'


def topbar(home=False):
    r = "" if home else "index.html"
    return f'''<header class="row top-row">
    {books(1.5, "hide")}
    <div class="c top w"><a class="name" href="index.html">Harshali Saigal</a>
      <nav aria-label="Main"><a href="{r}#work">Work</a><a href="{r}#hand">For founders</a><a href="notebook.html">Notebook</a><a href="offduty.html">Off the clock</a><a href="about.html">About</a><a href="contact.html">Write to me</a></nav></div>
  </header>'''


def footer():
    return f'''<footer class="foot"><span>© <span id="year">2026</span> Harshali Saigal</span><span>Mumbai, open to relocation</span><span class="foot-links"><a href="mailto:{EMAIL}">Email</a><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a></span></footer>'''


def page(f, kicker, h1, standfirst, meta, body, desc):
    """An inner page: a band in the book's cover colour, then the pile of books (nav) beside the open page."""
    i = IDX[f]
    _, _, short, col, on = PAGES_META[i]
    nxt = PAGES_META[(i + 1) % len(PAGES_META)]
    pile = "".join(
        f'<li><a href="{p}" style="--b:{c};--o:{o}"{" aria-current=page" if p == f else ""}>{lab}</a></li>' for p, lab, _, c, o in PAGES_META)
    meta_html = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in meta)
    return head(f"{short} · Harshali Saigal", desc, f) + f'''
<body class="inner" style="--b:{col};--o:{on}">
  <a class="skip" href="#main">Skip to content</a>
  {topbar()}
  <main id="main">
    <div class="row title-row">
      <div class="c say jacket w">
        <p class="kicker">{kicker}</p>
        <h1>{h1}</h1>
        <p class="standfirst">{standfirst}</p>
      </div>
      <div class="c face hide">{cover(f.replace(".html", ""))}</div>
    </div>
    <div class="row read-row">
      <nav class="c pile" aria-label="All the books"><ol>{pile}</ol></nav>
      <article class="c paper">
        {f'<dl class="meta">{meta_html}</dl>' if meta else ""}
        <div class="prose">
        {body}
        </div>
      </article>
    </div>
    <nav class="row next-row" aria-label="Next page">
      {books(.9, "hide")}
      <a class="c say next w" href="{nxt[0]}"><small>Next book</small><span>{nxt[2]}</span></a>
    </nav>
  </main>
  {footer()}
  <script src="{v("script.js")}"></script>
</body>
</html>
'''


def h2(n, t, id_=None):
    a = f' id="{id_}"' if id_ else ""
    return f'<h2{a}>{t}</h2>'


def aside(label, text):
    return f'<aside class="margin"><b>{label}</b>{text}</aside>'


P = {}

# ------------------------------------------------------------------ about
P["about.html"] = page("about.html", "About",
    "Hello, <em>I’m Harshali.</em>",
    "The CV has the jobs. This page is about the person who did them.",
    [("Now", "Senior Executive, IAMAI"), ("Based in", "Mumbai, open to relocation"), ("Looking for", "Product, strategy or growth, close to a founder")],
    f'''
    {h2("01", "What I care about")}
    <p class="dropcap">I like taking something complicated and making it feel simple for the person on the other side. At ARIFAC that meant a certification programme, a learning platform and member portals for compliance teams across India. I designed them myself, and that’s where I fell in love with product design.</p>

    {h2("02", "How I think")}
    <p>I studied liberal arts so I could take economics, marketing and psychology together. Behavioural economics is where they meet, and it’s still the lens I use most: people rarely choose the way the models say they will, and the interesting work is in finding out why. I keep what I write about it in <a href="notebook.html">the notebook</a>.</p>

    {h2("03", "How I work")}
    {aside("Best at", "the stage before anyone has decided what the thing is")}
    <p>I like the early, unclear stage best. At ARIFAC I owned the whole thing: the revenue model, the relationships with regulators and members, the vendors, the events and the screens people log into. When something was slow and repetitive, I taught myself enough code to automate it.</p>
    <p>I work best close to the person making the decisions. At XIRCLS that was the founders. At IAMAI it’s been regulators, ministries and the CXOs of banks and fintechs.</p>

    {h2("04", "Education")}
    <div class="degrees">
      <article><p class="label">NMIMS · 2021 – 2024</p><h3>B.A. Liberal Arts (Hons.)</h3><p>Specialisation in Economics, with Marketing and Psychology</p><b>3.94<small> / 4</small></b></article>
      <article><p class="label">University of Mumbai · 2022 – 2025</p><h3>B.A. Economics</h3><p>Taken alongside the NMIMS degree</p><b>9.84<small> / 10</small></b></article>
    </div>
    <ul class="plainlist">
      <li>Behavioural Economics &amp; Public Policy <span>IIM Bangalore</span></li>
      <li>Ethics in Public Policy <span>O.P. Jindal Global University</span></li>
      <li>Analysing &amp; Visualising Data with Power BI <span>Skill Nation</span></li>
    </ul>

    {h2("05", "The rest")}
    <p>I love stationery, fashion runs in my blood and I collect books. That’s all <a href="offduty.html">off the clock</a>. If you’d like to work together, <a href="contact.html">write to me</a>.</p>
    ''',
    "About Harshali Saigal: builds new programmes and products in Indian fintech and BFSI. Mumbai, open to relocation.")

# ------------------------------------------------------------------ arifac
P["arifac.html"] = page("arifac.html", "IAMAI · 2024 – now",
    "ARIFAC, <em>from an early idea to a national platform.</em>",
    "ARIFAC is the FIU-IND-backed alliance through which India’s banks, NBFCs, payment companies and fintechs work together against money laundering and terror financing. I’ve helped build it from the start.",
    [("Role", "Senior Executive, promoted from Executive"), ("Members", "150+ reporting entities"), ("Revenue", "₹3 Cr+, with a ₹10 Cr pipeline for FY 2026–27")],
    f'''
    {h2("01", "The starting point")}
    <p class="dropcap">The institutions that report financial crime under India’s anti-money-laundering law needed one place to build skills, compare notes and talk to regulators. How well they do that is part of how India is judged against FATF’s global standards. When I picked ARIFAC up it was an early idea with that brief and not much else.</p>

    {h2("02", "A model that pays for itself")}
    <p>I helped shape how ARIFAC earns: membership, certification, learning programmes, events and partnerships. Each one gives a different kind of institution a reason to join. Today ARIFAC has more than 150 member institutions and ₹3 Cr+ in revenue, with a ₹10 Cr pipeline for FY 2026–27.</p>

    {h2("03", "Certifications and the learning platform", "learning")}
    {aside("500+", "professionals enrolled so far")}
    <p>I led ARIFAC’s capacity-building work, including formal, tiered AML/CFT certifications, and set up everything behind them from scratch: designing the exams, choosing the LMS vendor and building the learning platform with our tech and content teams.</p>
    <p>I also designed the ARIFAC website, the member portals and the LMS. The people using them are compliance officers fitting a course into a full working day, so every unnecessary step loses someone. Working on those screens is how I fell for product design, and I taught myself to code along the way to automate the routine work.</p>

    {h2("04", "FinSight", "finsight")}
    <p>FinSight is ARIFAC’s closed-door forum for the people who sign off on compliance: chief compliance officers, chief risk officers, principal officers and designated directors of banks, NBFCs and payment system operators. It has run 8 editions across 5 cities. At Global Fintech Fest 2026 I hosted it, ran the agenda, speakers and attendees, and led a team of four to eight.</p>

    {h2("05", "Regulators and working groups")}
    <p>I built ARIFAC’s regulatory engagement track and six working groups on sanctions screening, due diligence, transaction monitoring and mule-account risk, where institutions work through the hard parts of compliance together.</p>

    <blockquote>Most of the job is getting a regulator, a bank and a fintech to want the same outcome. They rarely start in the same place.</blockquote>
    ''',
    "How Harshali helped build ARIFAC, India's FIU-IND-backed AML/CFT platform, from an early idea to 150+ member institutions.")

# ------------------------------------------------------------------ policy
P["policy.html"] = page("policy.html", "Fintech Convergence Council · 2024 – now",
    "Policy <em>and RegTech.</em>",
    "Alongside ARIFAC, I work on the policy side of Indian fintech. Seeing a regulation while it’s still a draft means I build for where the rules are going.",
    [("Team", "Fintech Convergence Council, IAMAI"), ("Committees", "RegTech; Credit Bureaus"), ("Years", "June 2024 – now")],
    f'''
    {h2("01", "The RegTech Committee")}
    {aside("28 → 76", "members since I took it on")}
    <p class="dropcap">I lead the RegTech Committee of the Fintech Convergence Council. I grew it from 28 members to 76 and split it into sub-groups on identity and privacy, cybersecurity, financial crime and sanctions screening, so members spend their time on the problems they actually share. I also manage the Credit Bureaus Committee, which takes up policy issues between the bureaus and the lending industry.</p>

    {h2("02", "Writing to regulators")}
    <p>I’ve drafted and submitted more than 12 policy representations and consultation responses, on co-lending, KYC and CKYCR, merchant KYC, mule accounts, Aadhaar and the DPDP Rules 2025.</p>

    {h2("03", "In the room")}
    <p>I’ve facilitated more than 30 consultations and roundtables, including an RBI workshop on the Unified Lending Interface, a UIDAI roundtable on OVSE, DigiLocker and mAadhaar, and closed-door sessions between FIU-IND and technology service providers. With FIU-IND I run industry working groups on a RegTech sandbox, the negative merchant database, red-flag indicators, suspicious transaction reporting and audit standards for LSPs and TSPs.</p>
    <p class="chips"><span>RBI</span><span>FIU-IND</span><span>UIDAI</span><span>CERSAI</span><span>I4C</span><span>MEA</span><span>DFS</span><span>DEA</span><span>MeitY</span><span>DoT</span><span>NeGD</span><span>UNODC</span></p>

    {h2("04", "Global Fintech Fest and WAVES", "events")}
    <p>FCC co-organises Global Fintech Fest. I’ve facilitated several editions of its Fintech and Payment Product Showcase with embassies and the Ministry of External Affairs, along with invite-only roundtables and international delegations.</p>
    <p>At WAVES 2025 I ran the WaveX investor pitching track with the Ministry of Information and Broadcasting, from finding and bringing in the investors and evaluating startups to running it on the ground.</p>
    ''',
    "Harshali's policy and RegTech work at IAMAI's Fintech Convergence Council.")

# ------------------------------------------------------------------ departurekit
P["departurekit.html"] = page("departurekit.html", "My own venture",
    "<em>DepartureKit.</em>",
    "A venture I started for university students and working professionals moving abroad: take-along kits to help them set up base in a new country.",
    [("Role", "Founder"), ("For", "Students and professionals moving abroad"), ("What", "Setup kits")],
    f'''
    {h2("01", "Where it started")}
    <p class="dropcap">It started at home. When my sister moved to Dubai, I watched my mother collect things for her and pack them up, the familiar things that are hard to find when you’re setting up somewhere new. Then she did it again every time my sister came home and flew back. The same list, the same packing, every trip.</p>

    {h2("02", "The idea")}
    <p>I figured a lot of families were doing exactly the same thing. DepartureKit turns that list into a ready kit for university students and young professionals moving abroad, so setting up base is one less thing for them to worry about, and one less thing for their mothers to pack.</p>

    {h2("03", "Why it matters to me")}
    <p>Everything else here I built inside someone else’s organisation. DepartureKit is the one that is mine from the idea up.</p>
    ''',
    "DepartureKit, Harshali's venture making setup kits for students and professionals moving abroad.")

# ------------------------------------------------------------------ xircls
P["xircls.html"] = page("xircls.html", "XIRCLS · June 2023 – January 2024",
    "Growth, <em>beside the founders.</em>",
    "My first close look at how a startup finds its customers, as Marketing Research &amp; Development Intern at XIRCLS.",
    [("Role", "Marketing Research &amp; Development Intern"), ("Company", "XIRCLS, a martech startup"), ("Years", "Jun 2023 – Jan 2024")],
    f'''
    {h2("01", "The work")}
    <p class="dropcap">XIRCLS helps businesses find and keep customers through collaborative marketing. I worked closely with its founders on market research and on growth and product strategy, taking what we learned about customers and turning it into positioning and campaigns.</p>
    <p>Client acquisition went up 20% over the six months I was there.</p>

    {h2("02", "The team")}
    <p>I also led a global team of 15 interns across research, content and business development. It was the first time I was responsible for other people’s work as well as my own, and the first time I saw up close how founders make decisions with very little time.</p>
    ''',
    "Harshali's market research, product and growth work with the founders of XIRCLS.")

# ------------------------------------------------------------------ notebook
P["notebook.html"] = page("notebook.html", "The Notebook",
    "I analyse, research <em>and write.</em>",
    "Mostly about why people choose what they choose. This is where I keep the pieces.",
    [],
    f'''
    {h2("01", "Why behavioural economics")}
    <p class="dropcap">Classical economics assumes people weigh their options and pick the best one. In real life we stick with defaults, copy the people around us and sometimes want something more because it costs more. Behavioural economics takes those habits seriously, and I bring it to almost everything, from a sign-up screen to a policy consultation.</p>

    {h2("02", "The pieces")}
    <article class="entry">
      <p class="label">Research paper · NMIMS Journal</p>
      <h3>Why do 16 to 24 year olds buy iPhones?</h3>
      <p><b>Why I picked it.</b> The iPhone breaks the textbook. It is expensive, and for many young buyers the price is part of the appeal. I wanted to see which ideas from behavioural economics explain that, so I ran my own survey and paired it with secondary research. The four I used:</p>
      <dl class="lenses">
        <div><dt>Nudge theory</dt><dd>Small changes in how a choice is presented change what people pick.</dd></div>
        <div><dt>Choice architecture</dt><dd>The way a decision is laid out shapes the result.</dd></div>
        <div><dt>Social identity</dt><dd>We buy things that show which group we belong to.</dd></div>
        <div><dt>The Veblen effect</dt><dd>Demand that rises with price, because the price is part of the appeal.</dd></div>
      </dl>
    </article>
    <p class="entry-more">More pieces are on their way to this page.</p>
    ''',
    "What Harshali analyses, researches and writes, mostly through the lens of behavioural economics.")

# ------------------------------------------------------------------ off duty
P["offduty.html"] = page("offduty.html", "Off the clock",
    "The rest <em>of me.</em>",
    "The parts a CV has no room for.",
    [],
    f'''
    {h2("01", "Stationery")}
    <p class="dropcap">I love stationery: good paper, a pen that writes the way it should, a notebook I’m almost too fond of to start. The blue running through this site is the colour of fountain-pen ink.</p>

    {h2("02", "Fashion")}
    <div class="swatch-row" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
    <p>Fashion runs in my blood. I style everything I wear, and putting an outfit together feels a lot like building a product: you start with pieces that already exist and keep arranging them until they say something true about the person wearing them.</p>
    <p>If I had the capital, I’d start my own clothing label. I think about what it would be more often than I’d admit.</p>

    {h2("03", "Books")}
    <p>I collect them, which is why this whole site is a <a href="index.html">bookcase</a>.</p>

    {h2("04", "Things I’ve organised")}
    <ul class="plainlist">
      <li>Marketing &amp; PR Head, campaigns and partnerships <span>TEDxNMIMS</span></li>
      <li>A beach clean-up after Ganesh Visarjan, and a conservation drive at Aarey Forest <span>Millennium Fellowship</span></li>
      <li>A food donation drive for underprivileged children <span>Lions Club</span></li>
    </ul>
    ''',
    "Harshali off the clock: stationery, fashion, books and the things she has organised.")

# ------------------------------------------------------------------ contact
P["contact.html"] = page("contact.html", "Mumbai, open to relocation",
    "Write <em>to me.</em>",
    "If you’re a founder or leader building something new, especially in fintech or anywhere regulated, I’d like to hear about it.",
    [],
    f'''
    <div class="letters">
      <a href="mailto:{EMAIL}"><span class="label">Email</span>{EMAIL}<i>→</i></a>
      <a href="{LINKEDIN}"><span class="label">LinkedIn</span>Harshali Saigal<i>→</i></a>
      <a href="{GITHUB}"><span class="label">GitHub</span>harshali0107<i>→</i></a>
    </div>
    <p class="muted">I’m in Mumbai, open to relocating, and I usually reply within a day or two.</p>
    ''',
    "Contact Harshali Saigal.")

# ------------------------------------------------------------------ home
# the covers that slide along the shelf: link, cover, title, blurb shown underneath
CARDS = [
    ("arifac.html", "arifac", "ARIFAC", "Took a national AML/CFT initiative from an early idea to a platform with its own members, products and revenue."),
    ("arifac.html#learning", "certs", "Certifications &amp; the LMS", "Set up tiered certifications from scratch: the exams, the LMS vendor and the platform. 500+ have enrolled."),
    ("arifac.html#finsight", "finsight", "FinSight", "A closed-door forum for the people who sign off on compliance at banks and NBFCs. 8 editions in 5 cities."),
    ("policy.html", "policy", "Policy &amp; RegTech", "Representations and consultations with RBI, FIU-IND and UIDAI, and a committee I grew from 28 to 76."),
    ("departurekit.html", "departurekit", "DepartureKit", "My own venture. It began with watching my mother pack for my sister’s move to Dubai, trip after trip."),
    ("xircls.html", "xircls", "XIRCLS", "Market research and growth work beside the founders of a martech startup."),
]


def belt(copy):
    hide = ' tabindex="-1" aria-hidden="true"' if copy else ""
    return "".join(f'<a class="cov" href="{u}" aria-label="{t}" data-t="{t}" data-d="{d}"{hide}>{cover(k)}</a>' for u, k, t, d in CARDS)


HANDME = [
    ("A new line of business with no playbook yet", "ARIFAC started as an idea. It now has members, products and revenue."),
    ("A room of people who need to agree", "Regulators, ministries, banks and fintechs, often around one table."),
    ("A product that needs designing before you have a designer", "I designed ARIFAC’s website, portals and LMS, and taught myself to code to automate the dull parts."),
    ("A revenue model to work out", "Membership, certification, learning, events and partnerships all sit in ARIFAC’s."),
    ("An event that has to go right on the day", "FinSight at Global Fintech Fest 2026, and the WaveX investor track at WAVES 2025."),
]
ask = [f'<div class="c ask w"><h3>{a}</h3><p>{b}</p></div>' for a, b in HANDME]

if HAS_PHOTO:
    PHOTO = '<div class="c photo"><img class="me" src="' + v("photo.jpg") + '" alt="Harshali Saigal"></div>'
else:
    PHOTO = f'<a class="c obj stand" href="about.html" aria-label="About me">{cover("about")}</a>'

HOME = head("Harshali Saigal · Building new things in fintech and BFSI",
            "Harshali Saigal helped build ARIFAC, India's FIU-IND-backed AML/CFT platform, from an early idea. Product, strategy and growth. Mumbai, open to relocation.") + f'''
<body class="home">
  <a class="skip" href="#main">Skip to content</a>
  {topbar(home=True)}
  <main id="main">
    <section class="row hero">
      <div class="c say w">
        <h1>I build new things in <b>serious industries.</b></h1>
        <p>Hi, I’m Harshali. I helped take ARIFAC, India’s FIU-IND-backed platform against money laundering, from an early idea to a platform with 150+ member institutions.</p>
        <div class="acts"><a class="btn" href="contact.html">Write to me</a><a class="ln" href="about.html">Read about me</a></div>
      </div>
      {PHOTO}
      {books(.86, "r")}
    </section>

    <section id="work" aria-labelledby="work-h">
      <div class="row r-run">
        {books(1, "hide", "lean")}
        <div class="c run w"><button class="stop" aria-pressed="false">Pause</button><div class="belt">{belt(0)}{belt(1)}</div></div>
      </div>
      <div class="row r-blurb">
        <div class="c say w" id="blurb"><h2 id="work-h">Pick a book to read the full story.</h2><p>ARIFAC is big enough to need three volumes. DepartureKit is the one that’s mine from the idea up.</p></div>
        {books(.9, "w")}
      </div>
    </section>

    <section id="hand" aria-labelledby="hand-h">
      <div class="row r-hand1"><div class="c obj">{CASE}</div><div class="c say"><h2 id="hand-h">What you could hand me</h2></div>{ask[0]}</div>
      <div class="row r-hand2">{ask[1]}{ask[2]}{books(1, "hide", "lean")}</div>
      <div class="row r-hand3">{books(.85, "hide")}{ask[3]}{ask[4]}</div>
    </section>

    <section class="row r-note" id="notebook">
      <div class="c say w"><h2>Why do 16 to 24 year olds buy iPhones?</h2><p>For many young buyers the price is part of the appeal. I ran my own survey to find out why, and the paper was published in the NMIMS Journal. Behavioural economics is the lens I keep coming back to.</p><div class="acts"><a class="ln" href="notebook.html">Open the notebook</a></div></div>
      <div class="c obj">{PHONE}</div>{books(.8)}
    </section>

    <section class="row r-off" id="off">
      <div class="c obj">{CUP}</div><div class="c say"><h2>Stationery</h2><p>Good paper, and a pen that writes the way it should.</p></div>
      <div class="c obj">{CLOTH}</div><div class="c say"><h2>Fashion</h2><p>It runs in my blood. Given the capital, I’d <a href="offduty.html">start my own label</a>.</p></div>
    </section>

    <section class="row r-write" id="write">
      <div class="c say w"><h2>Building something new? <b>Write to me.</b></h2><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a><div class="acts">{links_line()}</div></div>{books(.7, "w")}
    </section>
  </main>
  {footer()}
  <script src="{v("script.js")}"></script>
</body>
</html>
'''

with open(os.path.join(OUT, "index.html"), "w") as fh:
    fh.write(HOME)
for f, html_ in P.items():
    with open(os.path.join(OUT, f), "w") as fh:
        fh.write(html_)
print("wrote", 1 + len(P), "pages;", "photo.jpg in place" if HAS_PHOTO else "no photo.jpg yet, the About me book stands in")
