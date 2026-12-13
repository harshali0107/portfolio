#!/usr/bin/env python3
"""Builds harshalisaigal.com. Run from anywhere:  python3 src/build.py
Writes every page into the folder above this script."""
import os

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = "harshalisaigal70@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/harshali-saigal-41b6a723a/"
GITHUB = "https://github.com/harshali0107"
SITE = "https://harshalisaigal.com/"

# page registry: file, tab label, short title
PAGES_META = [
    ("about.html",        "About",        "About me"),
    ("arifac.html",       "ARIFAC",       "ARIFAC"),
    ("policy.html",       "Policy",       "Policy &amp; RegTech"),
    ("departurekit.html", "DepartureKit", "DepartureKit"),
    ("xircls.html",       "XIRCLS",       "XIRCLS"),
    ("notebook.html",     "Notebook",     "The Notebook"),
    ("offduty.html",      "Off the clock","Off the clock"),
    ("contact.html",      "Write to me",  "Write to me"),
]
IDX = {p[0]: i for i, p in enumerate(PAGES_META)}

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">')
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='10' fill='%232456d6'/%3E"
           "%3Ctext x='32' y='44' font-family='Georgia' font-style='italic' font-size='34' text-anchor='middle' fill='%23fbfaf7'%3Eh%3C/text%3E%3C/svg%3E")

CLIP = ('<svg class="clip" viewBox="0 0 24 64" aria-hidden="true"><path d="M8 46V12a5 5 0 0 1 10 0v38a8 8 0 0 1-16 0V18" '
        'fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>')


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
  <meta name="theme-color" content="#e4e3df">
  <link rel="icon" href="{FAVICON}">
  {FONTS}
  <link rel="stylesheet" href="style.css">
</head>'''


def links_line():
    return f'<a href="mailto:{EMAIL}">Email</a><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a>'


def topbar(home=False):
    w = "#work" if home else "index.html#work"
    return f'''<header class="topbar">
    <a class="name" href="index.html">Harshali Saigal</a>
    <nav aria-label="Main"><a href="{w}">Work</a><a href="notebook.html">Notebook</a><a href="offduty.html">Off the clock</a><a href="about.html">About</a></nav>
    <a class="status" href="contact.html"><span class="dot"></span>Open to roles</a>
  </header>'''


def footer():
    return f'''<footer class="foot">
    <span>© <span id="year">2026</span> Harshali Saigal · Mumbai, open to relocation</span>
    <span class="foot-links">{links_line()}</span>
  </footer>'''


def vt(f):
    return "pg-" + f.replace(".html", "")


def page(f, kicker, h1, standfirst, meta, body, desc):
    i = IDX[f]
    nxt = PAGES_META[(i + 1) % len(PAGES_META)]
    tabs = "".join(
        f'<li><a href="{p}"{" aria-current=page" if p == f else ""}>{lab}</a></li>' for p, lab, _ in PAGES_META)
    meta_html = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in meta)
    return head(f"{PAGES_META[i][2]} · Harshali Saigal", desc, f) + f'''
<body class="inner">
  <a class="skip" href="#main">Skip to content</a>
  {topbar()}
  <div class="desk">
    <nav class="tabs" aria-label="Pages"><ol>{tabs}</ol></nav>
    <main id="main" class="sheet page" style="view-transition-name:{vt(f)}">
      <div class="progress" aria-hidden="true"><i></i></div>
      <p class="kicker">{kicker}</p>
      <h1>{h1}</h1>
      <p class="standfirst">{standfirst}</p>
      {f'<dl class="meta">{meta_html}</dl>' if meta else ""}
      <div class="prose">
        {body}
      </div>
      <nav class="next" aria-label="Next page"><a href="{nxt[0]}"><small>Next</small>{nxt[2]} <span aria-hidden="true">→</span></a></nav>
    </main>
  </div>
  {footer()}
  <script src="script.js"></script>
</body>
</html>
'''


def h2(n, t, id_=None):
    a = f' id="{id_}"' if id_ else ""
    return f'<h2{a}><span>{n}</span>{t}</h2>'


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
P["arifac.html"] = page("arifac.html", "Case 01 · IAMAI · 2024 – now",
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
P["policy.html"] = page("policy.html", "Case 02 · Fintech Convergence Council · 2024 – now",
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
P["departurekit.html"] = page("departurekit.html", "Case 03 · My own venture",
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
P["xircls.html"] = page("xircls.html", "Case 04 · XIRCLS · June 2023 – January 2024",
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
    <p class="dropcap">I love stationery: good paper, a pen that writes the way it should, a notebook I’m almost too fond of to start. It’s the reason this site looks like a desk, and why the blue on every page is the colour of fountain-pen ink.</p>

    {h2("02", "Fashion")}
    <div class="swatch-row" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
    <p>Fashion runs in my blood. I style everything I wear, and putting an outfit together feels a lot like building a product: you start with pieces that already exist and keep arranging them until they say something true about the person wearing them.</p>
    <p>If I had the capital, I’d start my own clothing label. I think about what it would be more often than I’d admit.</p>

    {h2("03", "Books")}
    <p>I collect them, which is why there’s a <a href="index.html#shelf-h">shelf on the home page</a>.</p>

    {h2("04", "Things I’ve organised")}
    <ul class="plainlist">
      <li>Marketing &amp; PR Head, campaigns and partnerships <span>TEDxNMIMS</span></li>
      <li>A beach clean-up after Ganesh Visarjan, and a conservation drive at Aarey Forest <span>Millennium Fellowship</span></li>
      <li>A food donation drive for underprivileged children <span>Lions Club</span></li>
    </ul>
    ''',
    "Harshali off the clock: stationery, fashion, books and the things she has organised.")

# ------------------------------------------------------------------ contact
P["contact.html"] = page("contact.html", "Write to me",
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
CARDS = [
    ("arifac.html", "", "Case 01", "ARIFAC", "Took a national AML/CFT initiative from an early idea to a platform with its own members, products and revenue.", "0 → 1 · 2024 – now"),
    ("arifac.html", "#learning", "Case 01b", "Certifications &amp; the LMS", "Set up tiered certifications from scratch: the exams, the LMS vendor and the platform. 500+ have enrolled.", "Built from zero"),
    ("arifac.html", "#finsight", "Case 01c", "FinSight", "A closed-door forum for the people who sign off on compliance at banks and NBFCs. 8 editions in 5 cities.", "Forum · GFF 2026"),
    ("policy.html", "", "Case 02", "Policy &amp; RegTech", "Representations and consultations with RBI, FIU-IND and UIDAI, and a committee I grew from 28 to 76.", "Fintech Convergence Council"),
    ("departurekit.html", "", "Case 03", "DepartureKit", "My own venture. It began with watching my mother pack for my sister’s move to Dubai, trip after trip.", "Founder"),
    ("xircls.html", "", "Case 04", "XIRCLS", "Market research and growth work beside the founders of a martech startup.", "2023 – 24"),
]
cards = "".join(
    f'<li><a class="card" href="{f}{h}"{"" if h else f" style=view-transition-name:{vt(f)}"}><span class="tab">{tab}</span>'
    f'<h3>{t}</h3><p>{d}</p><span class="tag">{tag}</span></a></li>'
    for f, h, tab, t, d, tag in CARDS)

HANDME = [
    ("A new line of business with no playbook yet.", "ARIFAC started as an idea. It now has members, products and revenue."),
    ("A room of people who need to agree.", "Regulators, ministries, banks and fintechs, often around one table."),
    ("A product that needs designing before you have a designer.", "I designed ARIFAC’s website, portals and LMS, and taught myself to code to automate the dull parts."),
    ("A revenue model to work out.", "Membership, certification, learning, events and partnerships all sit in ARIFAC’s."),
    ("An event that has to go right on the day.", "FinSight at Global Fintech Fest 2026, and the WaveX investor track at WAVES 2025."),
]
handme = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in HANDME)


# bookshelf: file, spine title, numeral, cloth, height, width
BOOKS = [
    ("about.html",        "About Me",         "P",   "b-paper",  228, 52),
    ("arifac.html",       "ARIFAC",           "I",   "b-cobalt", 270, 76),
    ("policy.html",       "Policy &amp; RegTech", "II", "b-stone", 246, 60),
    ("departurekit.html", "DepartureKit",     "III", "b-kraft",  236, 62),
    ("xircls.html",       "XIRCLS",           "IV",  "b-paper",  214, 48),
    ("notebook.html",     "The Notebook",     "V",   "b-ink",    252, 58),
    ("offduty.html",      "Off the Clock",    "VI",  "b-cloth",  226, 56),
]
spines = "".join(
    f'<a class="spine {c}" href="{f}" style="--h:{h}px;--w:{w}px"><span class="sp-n">{n}</span>'
    f'<span class="sp-t">{t}</span><span class="sp-m">HS</span></a>'
    for f, t, n, c, h, w in BOOKS)

HOME = head("Harshali Saigal · Building new things in fintech and BFSI",
            "Harshali Saigal helped build ARIFAC, India's FIU-IND-backed AML/CFT platform, from an early idea. Product, strategy and growth. Mumbai, open to relocation.") + f'''
<body class="home">
  <a class="skip" href="#main">Skip to content</a>
  {topbar(home=True)}

  <main id="main">
    <section class="hero" aria-labelledby="hi">
      <article class="sheet letter">
        <p class="dateline">Mumbai, India · open to relocation</p>
        <h1 id="hi">Hi, I’m Harshali.</h1>
        <p class="lede">I build new things inside serious industries, and I care about making them simple for the people who use them.</p>
        <p>For the last two years that has been <a href="arifac.html">ARIFAC</a>, India’s FIU-IND-backed platform against money laundering and terror financing. I helped take it from an early idea to a national platform that banks, NBFCs and fintechs across the country now belong to. Along the way I shaped its revenue model, set up its certifications, designed its portals and spent a lot of time in rooms with regulators.</p>
        <p>I’m looking for my next role in product, strategy or growth, ideally close to a founder and building something that doesn’t exist yet.</p>
        <p class="sign">Harshali</p>
        <p class="actions"><a class="btn" href="#work">See what I’ve built</a><a class="quiet" href="contact.html">Write to me <span aria-hidden="true">→</span></a></p>
      </article>

      <aside class="glance" aria-label="At a glance">
        {CLIP}
        <p class="label">At a glance</p>
        <ul>
          <li><b>ARIFAC</b>early idea → 150+ institutions, ₹3 Cr+ revenue</li>
          <li><b>Certifications</b>built from scratch, 500+ enrolled</li>
          <li><b>FinSight</b>8 editions across 5 cities</li>
          <li><b>RegTech Committee</b>28 → 76 members</li>
          <li><b>Policy</b>12+ representations, 30+ consultations</li>
        </ul>
        <p class="glance-foot">Senior Executive, IAMAI · 2024 – now</p>
      </aside>
    </section>

    <section id="work" class="work" aria-labelledby="work-h">
      <header class="sec-head">
        <p class="label">01 · The work</p>
        <h2 id="work-h">What I’ve built</h2>
        <p>Each card opens the full story.</p>
      </header>
      <ul class="cards">{cards}</ul>
    </section>

    <section class="handme" aria-labelledby="hand-h">
      <div class="pad">
        <p class="label">02 · For founders</p>
        <h2 id="hand-h">What you could hand me</h2>
        <p class="pad-intro">If you’re deciding whether I’d be useful, this is the short version.</p>
        <ul class="checks">{handme}</ul>
      </div>
    </section>

    <section class="drawer" aria-labelledby="drawer-h">
      <header class="sec-head">
        <p class="label">03 · The rest of the desk</p>
        <h2 id="drawer-h">Off the clock</h2>
      </header>
      <div class="drawer-grid">
        <a class="notebook" href="notebook.html">
          <span class="label">The Notebook</span>
          <h3>I analyse, research and write.</h3>
          <p>Mostly about why people choose what they choose. Behavioural economics is the lens I keep coming back to.</p>
          <span class="nb-entry">Why do 16 to 24 year olds buy iPhones? <i>NMIMS Journal</i></span>
        </a>
        <a class="note-card" href="offduty.html">
          <span class="label">Stationery</span>
          <h3>Good paper, the right pen.</h3>
          <p>It’s why this site looks like a desk, and why the blue is fountain-pen ink.</p>
        </a>
        <a class="swatch" href="offduty.html">
          <span class="label">Fashion</span>
          <h3>It runs in my blood.</h3>
          <p>I style everything I wear. Given the capital, I’d start my own label.</p>
        </a>
      </div>
    </section>

    <section class="shelf-sec" aria-labelledby="shelf-h">
      <header class="sec-head">
        <p class="label">04 · The shelf</p>
        <h2 id="shelf-h">Everything here, as books</h2>
        <p>I collect books, so the site has a shelf too.</p>
      </header>
      <div class="shelf">
        <div class="shelf-row">
          <span class="bookend" aria-hidden="true"></span>
          {spines}
          <span class="lean" aria-hidden="true"></span>
          <span class="stack" aria-hidden="true"><i></i><i></i><i></i></span>
          <span class="cup" aria-hidden="true"><i></i><i></i><i></i></span>
        </div>
        <div class="plank" aria-hidden="true"></div>
      </div>
    </section>

    <section class="post" aria-labelledby="post-h">
      <a class="envelope" href="contact.html">
        <span class="flap" aria-hidden="true"></span>
        <span class="seal" aria-hidden="true">h</span>
        <span class="label">05 · Correspondence</span>
        <h2 id="post-h">Write to me</h2>
        <span class="address">Harshali Saigal<br>Mumbai, India<br>{EMAIL}</span>
      </a>
      <p class="post-links">{links_line()}</p>
    </section>
  </main>

  {footer()}
  <script src="script.js"></script>
</body>
</html>
'''

with open(os.path.join(OUT, "index.html"), "w") as fh:
    fh.write(HOME)
for f, html_ in P.items():
    with open(os.path.join(OUT, f), "w") as fh:
        fh.write(html_)
print("wrote", 1 + len(P), "pages")

# ------------------------------------------------------------------ home layout: shelf as the hero (live)
SHELF_HERO = f'''<div class="hero-side">
        <div class="shelf hero-shelf">
          <p class="label shelf-label">My work, as a shelf</p>
          <div class="shelf-row">
            <span class="bookend" aria-hidden="true"></span>
            {spines}
            <span class="lean" aria-hidden="true"></span>
          </div>
          <div class="plank" aria-hidden="true"></div>
          <p class="shelf-tip label">Pick a book. Each one is a part of my work.</p>
        </div>
        '''
v = HOME
a = v.index('<aside class="glance"')
v = v[:a] + SHELF_HERO + v[a:]
b = v.index('</aside>', a + len(SHELF_HERO)) + len('</aside>')
v = v[:b] + '\n      </div>' + v[b:]
s0 = v.index('    <section class="shelf-sec"')
s1 = v.index('    <section class="post"')
v = v[:s0] + v[s1:]
v = v.replace('<section class="hero"', '<section class="hero hero-v2"', 1)
v = v.replace("05 · Correspondence", "04 · Correspondence")
with open(os.path.join(OUT, "index.html"), "w") as fh:  # shelf-as-hero is the live home page
    fh.write(v)
print("index.html = shelf-as-hero layout")
