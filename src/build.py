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
    ("arifac.html", "ARIFAC", "An industry body against money laundering that had no members when it came to us. It has 150+ now."),
    ("policy.html", "Policy &amp; RegTech", "I get companies and regulators talking to each other, and I lead a RegTech committee that’s gone from 28 members to 76."),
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
P["arifac.html"] = page("arifac.html", "IAMAI · February 2025 – now",
    "ARIFAC, <em>from zero members to 150+.</em>",
    "ARIFAC is the industry body for institutions that have to report suspicious transactions to FIU-IND, the government’s financial intelligence unit. That’s banks, NBFCs and payment companies, but also crypto platforms, money changers and dealers in precious metals.",
    [("Role", "Senior Executive, promoted June 2025"), ("Members", "0 to 150+ institutions"), ("Revenue", "₹3 Cr+ since February 2025, with a ₹10 Cr pipeline for <span style=\"white-space:nowrap\">FY 2026–27</span>")],
    f'''
    {h2("01", "What we started with")}
    <p>FIU-IND had set ARIFAC up around India’s last FATF evaluation, which is when the global anti-money laundering body checks how well a country is doing. It came to us at IAMAI in February 2025, because we’d already worked with FIU-IND for a long time. At that point it had a steering committee and had run a few basic virtual sessions. It had no official members, no income and no certifications.</p>
    <p>Our group director for growth and I have run it since. The final go-ahead was his, but we talked everything through, and nobody ever told me something wasn’t my job. The ideas and the execution were mostly my bit.</p>

    {h2("02", "Members first, then training")}
    <p>The plan from the start was that membership would be the way in and training would bring in most of the money. A new body needs its members in the room before anyone will pay for its courses, so we made the first year free for institutions that were already members of IAMAI or the Indian Banks’ Association. That took away the main reason to wait, and it put us in front of the people who’d later nominate their teams for training. We started with the steering committee and the people we already knew, and then went to institutions we had no connection with.</p>
    <p>The hard part was that good AML certifications already existed, so people could fairly ask why they needed ours. What nobody else had was FIU-IND, which backs ARIFAC and sits with us as an observer. Members also get the working groups and the policy work, which a course on its own can’t give them.</p>
    <p>All of the ₹3 Cr+ has come in since we took over, and certification and training is the biggest part of it.</p>

    {h2("03", "Designing the portal and the LMS", "learning")}
    {aside("500+", "people enrolled in certifications so far")}
    <p>The website, the member portal and the LMS were completely mine. We couldn’t let just anybody sign up for a certification. A person has to be nominated by their organisation, and only by the principal officer or whoever heads learning there. So I designed it as two separate journeys.</p>
    <p>The organisation gets a portal, where it can nominate people, use our resources, and join working groups and virtual events. The learner gets the LMS, which takes them from the course to the quizzes to the final exam. I worked out what each step should look like, including the exam itself, and then we built it with a vendor and our tech and content teams.</p>
    <p>I don’t come from a technical background, and this is how I got into product design. I also taught myself some code so we could automate the routine work.</p>

    {h2("04", "FinSight", "finsight")}
    <p>FinSight is a closed-door forum we run for the people who are answerable for compliance and risk at banks, NBFCs and payment system operators. We’ve done 8 editions in 5 cities. At Global Fintech Fest 2026 I hosted it and handled the agenda, the speakers and the attendees, with a team of four to eight people.</p>

    {h2("05", "What I’d do differently")}
    <p>We set up six working groups, on things like sanctions screening, due diligence, transaction monitoring and mule accounts, and I think we did too much at once. If I did it again I’d first ask the industry what it needed the most help with, and then split that into problems that need a regulator and problems that need technology. That way, for each one, we could have had the right regulator, the right experts and the right technology companies in the same room. I think we’d have got more out of it.</p>
    ''',
    "How Harshali took ARIFAC, India's FIU-IND-backed AML/CFT industry body, from zero members to 150+ institutions and ₹3 crore in revenue.")

# ------------------------------------------------------------------ policy
P["policy.html"] = page("policy.html", "Fintech Convergence Council · 2024 – now",
    "Policy <em>and RegTech.</em>",
    "This is where I started at IAMAI, in June 2024. I work with the companies that sell KYC, identity, fraud and compliance technology to banks and lenders, and I help them and the regulators understand each other.",
    [("Team", "Fintech Convergence Council, IAMAI"), ("Committees", "RegTech; Credit Bureaus"), ("Years", "June 2024 – now")],
    f'''
    {h2("01", "The RegTech Committee")}
    {aside("28 → 76", "members since I took it on")}
    <p>Most of the growth came from staying in touch with people. I kept talking to companies until they were comfortable telling me what was actually going on, where they were stuck with a regulator, or with their own clients, who are mostly banks, NBFCs and payment companies.</p>
    <p>I also split the committee into smaller groups by what the companies do: identity and privacy, cybersecurity, financial crime, and sanctions screening. After that it was much clearer who needed to be in which conversation. Some members also joined for the access they get at Global Fintech Fest and our regulatory offsites, and that’s a fair reason too.</p>

    {h2("02", "Making audits less painful")}
    <p>Banks and lenders have to audit the technology companies they work with, and it takes a lot of time, people and money on both sides. You can’t go to a regulator and ask for fewer audits, because the audit is there for a good reason. So what we’re working on is a standard: clear guidelines on what to check and how to check it. The audit still happens, and it takes less out of everybody.</p>
    <p>We’re setting up a working committee for this with people from the industry, former bankers and former RBI officials. It’ll go through a few rounds of consultation first, and then we’ll take it to the regulator.</p>
    <p>A lot of my work goes like this. I listen to what the industry wants, and then work out a version of it that also protects the customer, because that’s what a regulator has to care about.</p>

    {h2("03", "Working through the DPDP Rules")}
    <p>When the draft data protection rules came out, and again when they were final, companies had a lot of questions about what applied to them and how to implement it. I went back and forth with them to separate what needed clarifying from what was a real problem. We also ran hands-on workshops by sector, for digital lending, wealthtech, insurtech and regtech, using their own use cases.</p>

    {h2("04", "The rest of the policy work")}
    <p>I’ve drafted and submitted 12+ policy responses, on co-lending, KYC and CKYCR, merchant KYC, mule accounts, Aadhaar and the DPDP Rules 2025. I’ve also facilitated 30+ consultations and roundtables, including an RBI workshop on the Unified Lending Interface and a UIDAI roundtable on offline Aadhaar verification, DigiLocker and mAadhaar.</p>
    <p>With FIU-IND, I’ve run industry working groups on a sandbox for RegTechs, a shared database of bad merchants, red-flag indicators and suspicious transaction reporting. I also manage the Credit Bureaus Committee, which takes up policy issues between the bureaus and lenders.</p>
    <p>These are the regulators, ministries and agencies I’ve worked with:</p>
    <p class="chips"><span>RBI</span><span>FIU-IND</span><span>UIDAI</span><span>CERSAI</span><span>I4C</span><span>MEA</span><span>DFS</span><span>DEA</span><span>MeitY</span><span>DoT</span><span>NeGD</span><span>UNODC</span></p>

    {h2("05", "Global Fintech Fest and WAVES", "events")}
    <p>Our council co-organises Global Fintech Fest. I’ve worked on several editions of its Fintech and Payment Product Showcase, which we do with embassies and the Ministry of External Affairs, and on the invite-only roundtables and international delegations.</p>
    <p>At WAVES 2025 I ran the WaveX investor pitching track with the Ministry of Information and Broadcasting. I found the investors and got them to come, evaluated the startups, and ran it on the ground.</p>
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
    ("A new line of business with no playbook yet", "ARIFAC had no members, products or income when we got it. It has all three now."),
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



# ------------------------------------------------------------------ the yarn: a ball on the first screen, a blanket at the end
def ball():
    def wraps(angle, rows, bulge, step=17):
        out = "".join(f'<path d="M20 {200 + k * step}Q200 {200 + k * step + bulge} 380 {200 + k * step}" stroke="{c}" stroke-width="{w}"/>'
                      for k in rows for c, w in (("#2746a4", 18), ("#2f57c4", 14), ("#4a72de", 4)))
        return f'<g transform="rotate({angle} 200 200)">{out}</g>'
    return ('<svg class="ball" viewBox="0 0 400 400" aria-hidden="true"><defs><clipPath id="round"><circle cx="200" cy="200" r="165"/></clipPath></defs>'
            '<g transform="rotate(38 200 200)"><rect x="191" y="-32" width="18" height="464" rx="9" fill="#f0a63a"/><path d="M191 -8l12 9v12l-12 -5z" fill="#fff"/></g>'
            '<g class="wool"><g clip-path="url(#round)" fill="none"><circle cx="200" cy="200" r="165" fill="#2746a4"/>'
            + wraps(24, range(-12, 13), 60) + wraps(-52, range(-4, 6), -70) + wraps(78, range(-3, 3), 80) + wraps(8, range(1, 6), 50) + '</g></g></svg>')


YARNS = [("cobalt", "#2f57c4"), ("ink", "#15182b"), ("sky", "#a9c0f2"), ("marigold", "#f0a63a"), ("pink", "#e58ba9"), ("green", "#3f7d5a"), ("red", "#cf4632"), ("cream", "#f3dfae")]


def picker(name, chosen):
    dots = "".join(f'<label><input type="radio" name="{name.lower()}" value="{n}" aria-label="{n}"{" checked" if n == chosen else ""}><i style="--y:{c}"></i></label>' for n, c in YARNS)
    return f'<fieldset><legend>{name}</legend><div class="swatches">{dots}</div></fieldset>'


BLANKET = f'''<section class="blanket" id="blanket"><div class="wrap make">
      <div><h2>Don’t leave without adding a square</h2>
        <p class="lead">I’m fond of crochet, stationery and fashion, and I’m usually picking up something new. So this page ends in a blanket. Pick three colours and it’ll crochet itself.</p>
        <form>{picker("Centre", "marigold")}{picker("Middle", "pink")}{picker("Edge", "cobalt")}<button class="btn">Add my square</button><p role="status"></p></form></div>
      <div class="sample"></div></div>
      <div class="wrap"><div class="squares"></div></div></section>'''

HOME = head("Harshali Saigal · Building new things in fintech and BFSI",
            "Harshali Saigal took ARIFAC, India's FIU-IND-backed AML/CFT industry body, from zero members to 150+ and ₹3 crore in revenue. Looking to work with a founder in Mumbai, Bangalore or Dubai.") + f'''
<body class="home">
  {topbar("index.html")}
  <main id="main">
    <section class="wrap hero{"" if PHOTO else " yarn"}">
      <div><h1>I took ARIFAC from zero members to 150+, and ₹3 crore in revenue.</h1>
        <p class="lead">I’m Harshali. ARIFAC is an anti-money laundering body for India’s banks, NBFCs and fintechs, and I’ve run it at IAMAI with our group director for growth since February 2025. Next, I want to do this kind of work directly with a founder, in Mumbai, Bangalore or Dubai.</p>
        <a class="btn" href="contact.html">Write to me</a></div>
      {PHOTO or ball()}
    </section>
    <section class="wrap work" id="work"><h2>What I’ve built</h2><ul class="shelf">{shelf}</ul></section>
    <section class="wrap hand" id="hand"><h2>What you could hand me</h2><ul>{handme}</ul></section>
    <section class="close"><div class="wrap"><h2>Building something new?</h2><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a><p>I’m in Mumbai and open to Bangalore or Dubai.</p></div></section>
    {BLANKET}
  </main>
  {footer()}<script src="{v("yarn.js")}"></script>{'<script src="src/photo-preview.js"></script>' if PREVIEW else ""}
</body>
</html>
'''

with open(os.path.join(OUT, "index.html"), "w") as fh:
    fh.write(HOME)
for f, html_ in P.items():
    with open(os.path.join(OUT, f), "w") as fh:
        fh.write(html_)
print("wrote", 1 + len(P), "pages;", "photo in place" if HAS_PHOTO else "PREVIEW with empty photo space: rebuild without --preview before publishing" if PREVIEW else "no photo.jpg, text-only first screen")
