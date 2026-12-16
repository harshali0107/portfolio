#!/usr/bin/env python3
"""Builds harshalisaigal.com. Run from anywhere:  python3 src/build.py
Writes every page into the folder above this script.

The idea: one calm shelf on a quiet page. The home page is a sentence, a photo, four
books and a way to write. Two fonts, and one palette: navy, cobalt, pale blue, marigold.

Photo: save a portrait as photo.jpg in the repo root and rebuild. Without it the home page
is text only. `--preview` shows the empty photo space instead: localhost only, never publish it."""
import hashlib
import os
import sys

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = "harshalisaigal70@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/harshali-saigal-41b6a723a/"
GITHUB = "https://github.com/harshali0107"
SITE = "https://harshalisaigal.com/"
HAS_PHOTO = os.path.exists(os.path.join(OUT, "photo.jpg"))
PREVIEW = "--preview" in sys.argv and not HAS_PHOTO


def v(name):
    """style.css -> style.css?v=1a2b3c4d, so browsers never pair a new page with an old cached file."""
    with open(os.path.join(OUT, name), "rb") as fh:
        return f"{name}?v={hashlib.md5(fh.read()).hexdigest()[:8]}"


MENU = [("index.html#work", "Work"), ("about.html", "About"), ("notebook.html", "Notebook"), ("contact.html", "Contact")]
TITLES = {"about.html": "About", "arifac.html": "ARIFAC", "policy.html": "Policy &amp; RegTech", "departurekit.html": "DepartureKit",
          "xircls.html": "XIRCLS", "notebook.html": "Notebook", "contact.html": "Contact"}

# the four books: file, title, one line, when
WORK = [
    ("arifac.html", "ARIFAC", "India’s FIU-IND-backed platform against money laundering. I helped take it from an early idea to 150+ member institutions."),
    ("policy.html", "Policy &amp; RegTech", "Consultations with RBI, FIU-IND and UIDAI, and a RegTech committee I grew from 28 members to 76."),
    ("departurekit.html", "DepartureKit", "My own venture: ready-packed kits for students and professionals moving abroad."),
    ("xircls.html", "XIRCLS", "Market research and growth, working beside the founders of a martech startup."),
]
CASES = [w[0] for w in WORK]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Gloock&family=Albert+Sans:wght@400;500;700&display=swap" rel="stylesheet">')
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%2315182b'/%3E"
           "%3Crect x='12' y='12' width='14' height='42' fill='%23f0a63a'/%3E%3Crect x='26' y='20' width='12' height='34' fill='%232f57c4'/%3E"
           "%3Crect x='38' y='16' width='14' height='38' fill='%23d3def5'/%3E%3C/svg%3E")


# ------------------------------------------------------------------ covers (212 x 300): same font, same palette, one shape each
def _title(text, fill, size=32):
    return f'<text x="22" y="52" font-family="Gloock" font-size="{size}" fill="{fill}">{text}</text>'


COVERS = {
    "arifac.html": '<rect width="212" height="300" fill="#2f57c4"/>' + "".join(f'<path d="M{i * 17.7:.1f} 300Q{i * 17.7:.1f} 205 106 165" stroke="#fff" stroke-width="2" fill="none"/>' for i in range(13)) + '<circle cx="106" cy="158" r="22" fill="#f0a63a"/>' + _title("ARIFAC", "#fff"),
    "policy.html": '<rect width="212" height="300" fill="#d3def5"/><text x="106" y="262" text-anchor="middle" font-family="Gloock" font-size="200" fill="#2f57c4">§</text>' + _title("Policy", "#15182b"),
    "departurekit.html": '<rect width="212" height="300" fill="#f0a63a"/><path d="M82 172v-24h48v24" fill="none" stroke="#15182b" stroke-width="8"/><rect x="34" y="170" width="144" height="98" fill="#15182b"/><path d="M62 170v98M150 170v98" stroke="#f0a63a" stroke-width="7"/>' + _title("DepartureKit", "#15182b", 29),
    "xircls.html": '<rect width="212" height="300" fill="#fff"/><g fill="none" stroke-width="13"><circle cx="82" cy="168" r="42" stroke="#2f57c4"/><circle cx="130" cy="168" r="42" stroke="#15182b"/><circle cx="106" cy="210" r="42" stroke="#f0a63a"/></g>' + _title("XIRCLS", "#15182b"),
}


def cover(f):
    return f'<svg class="cover" viewBox="0 0 212 300" aria-hidden="true">{COVERS[f]}<rect width="6" height="300" fill="#000" opacity=".16"/></svg>'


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
  <meta property="og:image" content="{SITE}{v("share.jpg")}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#ffffff">
  <link rel="icon" href="{FAVICON}">
  {FONTS}
  <link rel="stylesheet" href="{v("style.css")}">
</head>'''


def topbar(current=""):
    on = "index.html#work" if current in CASES else current
    links = "".join(f'<a href="{h.replace("index.html", "") if current == "index.html" else h}"{" aria-current=true" if h == on else ""}>{t}</a>' for h, t in MENU)
    return f'''<a class="skip" href="#main">Skip to content</a>
  <header class="wrap top"><a class="name" href="index.html">Harshali Saigal</a><nav aria-label="Main">{links}</nav></header>'''


def footer():
    return f'''<footer class="wrap foot"><span>© <span id="year">2026</span> Harshali Saigal, Mumbai</span><span class="foot-links"><a href="mailto:{EMAIL}">Email</a><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a></span></footer>
  <script src="{v("script.js")}"></script>'''


def page(f, kicker, h1, standfirst, meta, body, desc):
    """An inner page. The four case pages also get their cover, and a link to the next book."""
    case = f in CASES
    meta_html = "".join(f"<div><dt>{k}</dt><dd>{val}</dd></div>" for k, val in meta)
    nxt = ""
    if case:
        n = WORK[(CASES.index(f) + 1) % len(WORK)]
        nxt = f'<nav class="wrap next" aria-label="More work"><a href="{n[0]}"><small>Next</small>{n[1]}</a><a class="all" href="index.html#work">All work</a></nav>'
    return head(f"{TITLES[f]} · Harshali Saigal", desc, f) + f'''
<body class="inner">
  {topbar(f)}
  <main id="main">
    <header class="wrap title{" has-cover" if case else ""}">
      <div><p class="kicker">{kicker}</p><h1>{h1}</h1><p class="lead">{standfirst}</p></div>
      {f'<div class="stand">{cover(f)}</div>' if case else ""}
    </header>
    <div class="wrap read">
      {f'<dl class="meta">{meta_html}</dl>' if meta else ""}
      <article class="prose">
        {body}
      </article>
    </div>
    {nxt}
  </main>
  {footer()}
</body>
</html>
'''


def h2(n, t, id_=None):
    a = f' id="{id_}"' if id_ else ""
    return f'<h2{a}>{t}</h2>'


def aside(label, text):
    return f'<aside class="margin"><b>{label}</b> {text}</aside>'


P = {}

# ------------------------------------------------------------------ about
P["about.html"] = page("about.html", "About",
    "Hello, <em>I’m Harshali.</em>",
    "The CV has the jobs. This page is about the person who did them.",
    [("Now", "Senior Executive, IAMAI"), ("Based in", "Mumbai, open to relocation"), ("Looking for", "Product, strategy or growth, close to a founder")],
    f'''
    {h2("01", "What I care about")}
    <p>I like taking something complicated and making it feel simple for the person on the other side. At ARIFAC that meant a certification programme, a learning platform and member portals for compliance teams across India. I designed them myself, and that’s where I fell in love with product design.</p>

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

    {h2("05", "Stationery", "offclock")}
    <p>I love stationery: good paper, a pen that writes the way it should, a notebook I’m almost too fond of to start. The blue running through this site is the colour of fountain-pen ink.</p>

    {h2("06", "Fashion")}
    <p>Fashion runs in my blood. I style everything I wear, and putting an outfit together feels a lot like building a product: you start with pieces that already exist and keep arranging them until they say something true about the person wearing them.</p>
    <p>If I had the capital, I’d start my own clothing label. I think about what it would be more often than I’d admit.</p>

    {h2("07", "Books")}
    <p>I collect them, which is why my work sits on <a href="index.html#work">a shelf</a>.</p>

    {h2("08", "Things I’ve organised")}
    <ul class="plainlist">
      <li>Marketing &amp; PR Head, campaigns and partnerships <span>TEDxNMIMS</span></li>
      <li>A beach clean-up after Ganesh Visarjan, and a conservation drive at Aarey Forest <span>Millennium Fellowship</span></li>
      <li>A food donation drive for underprivileged children <span>Lions Club</span></li>
    </ul>
    

    <p>If you’d like to work together, <a href="contact.html">write to me</a>.</p>
    ''',
    "About Harshali Saigal: builds new programmes and products in Indian fintech and BFSI. Mumbai, open to relocation.")

# ------------------------------------------------------------------ arifac
P["arifac.html"] = page("arifac.html", "IAMAI · 2024 – now",
    "ARIFAC, <em>from an early idea to a national platform.</em>",
    "ARIFAC is the FIU-IND-backed alliance through which India’s banks, NBFCs, payment companies and fintechs work together against money laundering and terror financing. I’ve helped build it from the start.",
    [("Role", "Senior Executive, promoted from Executive"), ("Members", "150+ reporting entities"), ("Revenue", "₹3 Cr+, with a ₹10 Cr pipeline for <span style=\"white-space:nowrap\">FY 2026–27</span>")],
    f'''
    {h2("01", "The starting point")}
    <p>The institutions that report financial crime under India’s anti-money-laundering law needed one place to build skills, compare notes and talk to regulators. How well they do that is part of how India is judged against FATF’s global standards. When I picked ARIFAC up it was an early idea with that brief and not much else.</p>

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
    <p>I lead the RegTech Committee of the Fintech Convergence Council. I grew it from 28 members to 76 and split it into sub-groups on identity and privacy, cybersecurity, financial crime and sanctions screening, so members spend their time on the problems they actually share. I also manage the Credit Bureaus Committee, which takes up policy issues between the bureaus and the lending industry.</p>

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
    <p>It started at home. When my sister moved to Dubai, I watched my mother collect things for her and pack them up, the familiar things that are hard to find when you’re setting up somewhere new. Then she did it again every time my sister came home and flew back. The same list, the same packing, every trip.</p>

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
    <p>XIRCLS helps businesses find and keep customers through collaborative marketing. I worked closely with its founders on market research and on growth and product strategy, taking what we learned about customers and turning it into positioning and campaigns.</p>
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
    <p>Classical economics assumes people weigh their options and pick the best one. In real life we stick with defaults, copy the people around us and sometimes want something more because it costs more. Behavioural economics takes those habits seriously, and I bring it to almost everything, from a sign-up screen to a policy consultation.</p>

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
shelf = "".join(
    f'<li><a href="{f}"><span class="stand">{cover(f)}</span><span class="txt"><strong>{t}</strong><span>{d}</span></span></a></li>'
    for f, t, d in WORK)

HANDME = [
    ("A new line of business with no playbook yet", "ARIFAC started as an idea. It now has members, products and revenue."),
    ("A room of people who need to agree", "Regulators, ministries, banks and fintechs, often around one table."),
    ("A product that needs designing before you have a designer", "I designed ARIFAC’s website, portals and LMS."),
    ("A revenue model to work out", "Membership, certification, learning, events and partnerships all sit in ARIFAC’s."),
    ("An event that has to go right on the day", "FinSight at Global Fintech Fest 2026, and the WaveX investor track at WAVES 2025."),
]
handme = "".join(f"<li><strong>{a}</strong><span>{b}</span></li>" for a, b in HANDME)

if HAS_PHOTO:
    PHOTO = f'<div class="photo"><img src="{v("photo.jpg")}" alt="Harshali Saigal"></div>'
elif PREVIEW:
    PHOTO = '<button class="photo" data-photo>Your photo goes here<small>Click to try one</small></button>'
else:
    PHOTO = ""

HOME = head("Harshali Saigal · Building new things in fintech and BFSI",
            "Harshali Saigal helped build ARIFAC, India's FIU-IND-backed AML/CFT platform, from an early idea. Product, strategy and growth. Mumbai, open to relocation.") + f'''
<body class="home">
  {topbar("index.html")}
  <main id="main">
    <section class="wrap hero{"" if PHOTO else " solo"}">
      <div><h1>I build new things in serious industries.</h1>
        <p class="lead">I’m Harshali. I work in fintech at IAMAI, and I’m looking for my next role in product, strategy or growth.</p>
        <a class="btn" href="contact.html">Write to me</a></div>
      {PHOTO}
    </section>
    <section class="wrap work" id="work"><h2>What I’ve built</h2><ul class="shelf">{shelf}</ul></section>
    <section class="wrap hand" id="hand"><h2>What you could hand me</h2><ul>{handme}</ul></section>
    <section class="close"><div class="wrap"><h2>Building something new?</h2><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a><p>I’m in Mumbai and open to relocating.</p></div></section>
  </main>
  {footer()}{'<script src="src/photo-preview.js"></script>' if PREVIEW else ""}
</body>
</html>
'''

with open(os.path.join(OUT, "index.html"), "w") as fh:
    fh.write(HOME)
for f, html_ in P.items():
    with open(os.path.join(OUT, f), "w") as fh:
        fh.write(html_)
print("wrote", 1 + len(P), "pages;", "photo in place" if HAS_PHOTO else "PREVIEW with empty photo space: rebuild without --preview before publishing" if PREVIEW else "no photo.jpg, text-only first screen")
