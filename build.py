#!/usr/bin/env python3
"""Generates seththorn.net. Run: python3 build.py <site_dir>"""
import os, sys, html

SITE = sys.argv[1]
E = html.escape

CSS = """html{background:#F7F6F2}
body{margin:0;padding:56px 64px;color:#1E1E1E;font:15px/1.8 "Helvetica Neue",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px;text-decoration-color:#B5B4AE}
a:hover,a:focus-visible{text-decoration-color:currentColor}
header{display:flex;flex-wrap:wrap;align-items:center;gap:12px 36px}
header .name{font-weight:600;margin-right:56px}
header .icon{display:inline-flex;text-decoration:none;color:#1E1E1E}
header .icon:hover{opacity:.55}
main{margin:240px auto 160px;max-width:440px}
h1,h2{font:inherit;font-weight:600;margin:0}
p{margin:16px 0 0}
p.link{margin-top:2px}
ul{list-style:none;margin:0;padding:0}
.quiet{color:#6B6B66}
.recent{margin-top:40px}
.recent li+li{margin-top:32px}
.recent .date{display:block;color:#6B6B66;font-size:13px}
main.wide{max-width:none}
.entry{display:grid;grid-template-columns:minmax(0,1fr) 440px minmax(0,1fr);column-gap:48px;margin-bottom:200px}
.entry figure{grid-column:1;justify-self:end;align-self:start;width:min(280px,100%);margin:0}
.entry figure.portrait{width:min(340px,100%)}
.entry figure img{display:block;width:100%;height:auto;background:#ECEBE6}
.entry .text{grid-column:2;border-top:1px solid #1E1E1E;padding-top:16px}
@media (max-width:900px){
 body{padding:32px 28px}
 header{gap:10px 24px}
 header .name{width:100%;margin:0 0 4px}
 main,main.wide{margin:96px 0 96px}
 .entry{grid-template-columns:minmax(0,1fr);row-gap:24px;max-width:440px;margin-bottom:120px}
 .entry figure,.entry figure.portrait{grid-column:1;justify-self:start;width:100%}
 .entry .text{grid-column:1}
}
"""

NAV = [("Current Projects", "/projects/"), ("About", "/about/"), ("CV", "/cv/")]
def icon(d): return f'<svg viewBox="17 17 30 30" width="15" height="15" aria-hidden="true"><path fill="currentColor" d="{d}"/></svg>'
SOCIAL = [("Instagram", "https://www.instagram.com/se.thorn/", "M46.91,25.816c-0.073-1.597-0.326-2.687-0.697-3.641c-0.383-0.986-0.896-1.823-1.73-2.657c-0.834-0.834-1.67-1.347-2.657-1.73c-0.954-0.371-2.045-0.624-3.641-0.697C36.585,17.017,36.074,17,32,17s-4.585,0.017-6.184,0.09c-1.597,0.073-2.687,0.326-3.641,0.697c-0.986,0.383-1.823,0.896-2.657,1.73c-0.834,0.834-1.347,1.67-1.73,2.657c-0.371,0.954-0.624,2.045-0.697,3.641C17.017,27.415,17,27.926,17,32c0,4.074,0.017,4.585,0.09,6.184c0.073,1.597,0.326,2.687,0.697,3.641c0.383,0.986,0.896,1.823,1.73,2.657c0.834,0.834,1.67,1.347,2.657,1.73c0.954,0.371,2.045,0.624,3.641,0.697C27.415,46.983,27.926,47,32,47s4.585-0.017,6.184-0.09c1.597-0.073,2.687-0.326,3.641-0.697c0.986-0.383,1.823-0.896,2.657-1.73c0.834-0.834,1.347-1.67,1.73-2.657c0.371-0.954,0.624-2.045,0.697-3.641C46.983,36.585,47,36.074,47,32S46.983,27.415,46.91,25.816z M44.21,38.061c-0.067,1.462-0.311,2.257-0.516,2.785c-0.272,0.7-0.597,1.2-1.122,1.725c-0.525,0.525-1.025,0.85-1.725,1.122c-0.529,0.205-1.323,0.45-2.785,0.516c-1.581,0.072-2.056,0.087-6.061,0.087s-4.48-0.015-6.061-0.087c-1.462-0.067-2.257-0.311-2.785-0.516c-0.7-0.272-1.2-0.597-1.725-1.122c-0.525-0.525-0.85-1.025-1.122-1.725c-0.205-0.529-0.45-1.323-0.516-2.785c-0.072-1.582-0.087-2.056-0.087-6.061s0.015-4.48,0.087-6.061c0.067-1.462,0.311-2.257,0.516-2.785c0.272-0.7,0.597-1.2,1.122-1.725c0.525-0.525,1.025-0.85,1.725-1.122c0.529-0.205,1.323-0.45,2.785-0.516c1.582-0.072,2.056-0.087,6.061-0.087s4.48,0.015,6.061,0.087c1.462,0.067,2.257,0.311,2.785,0.516c0.7,0.272,1.2,0.597,1.725,1.122c0.525,0.525,0.85,1.025,1.122,1.725c0.205,0.529,0.45,1.323,0.516,2.785c0.072,1.582,0.087,2.056,0.087,6.061S44.282,36.48,44.21,38.061z M32,24.297c-4.254,0-7.703,3.449-7.703,7.703c0,4.254,3.449,7.703,7.703,7.703c4.254,0,7.703-3.449,7.703-7.703C39.703,27.746,36.254,24.297,32,24.297z M32,37c-2.761,0-5-2.239-5-5c0-2.761,2.239-5,5-5s5,2.239,5,5C37,34.761,34.761,37,32,37z M40.007,22.193c-0.994,0-1.8,0.806-1.8,1.8c0,0.994,0.806,1.8,1.8,1.8c0.994,0,1.8-0.806,1.8-1.8C41.807,22.999,41.001,22.193,40.007,22.193z"), ("LinkedIn", "https://www.linkedin.com/in/seth-thorn/", "M20.4,44h5.4V26.6h-5.4V44z M23.1,18c-1.7,0-3.1,1.4-3.1,3.1c0,1.7,1.4,3.1,3.1,3.1 c1.7,0,3.1-1.4,3.1-3.1C26.2,19.4,24.8,18,23.1,18z M39.5,26.2c-2.6,0-4.4,1.4-5.1,2.8h-0.1v-2.4h-5.2V44h5.4v-8.6 c0-2.3,0.4-4.5,3.2-4.5c2.8,0,2.8,2.6,2.8,4.6V44H46v-9.5C46,29.8,45,26.2,39.5,26.2z")]

def write(path, title, body, desc, main_class=""):
    d = os.path.join(SITE, path) if path else SITE
    os.makedirs(d, exist_ok=True)
    t = "Seth D. Thorn" if not title else f"{title} — Seth D. Thorn"
    nav = "\n".join(f'<a href="{u}">{n}</a>' for n, u in NAV) + "\n" + "\n".join(f'<a class="icon" href="{u}" aria-label="{n}">{icon(d)}</a>' for n, u, d in SOCIAL)
    mc = f' class="{main_class}"' if main_class else ""
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t)}</title>
<meta name="description" content="{E(desc)}">
<link rel="icon" href="data:,">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header>
<a class="name" href="/">Seth D. Thorn</a>
{nav}
</header>
<main{mc}>
{body}
</main>
</body>
</html>
"""
    open(os.path.join(d, "index.html"), "w").write(doc)

def redirect(path, target):
    d = os.path.join(SITE, path)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Seth D. Thorn</title>
<meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{target}"></head>
<body><a href="{target}">{target}</a></body></html>
""")

# ---------------- Home: Recently ----------------
RECENT = [
    ("Dec 2026", "$59,082 NSF supplement for Glitch’n AI: teens hand-tune the Glitch’n Neuron, a circuit board that listens to the music their circuits make."),
    ("Oct 2026", "Haze, a Glitch Cloud Audio pedal, shown by Gizmo Music at Tokyo Pedal Summit 2026."),
    ("Aug 2026", "U.S. patent allowed: <i>Acoustic Augmentation of Musical Instruments with an End-Pin</i>."),
    ("Aug 2026", '<a href="https://cdm.link/glitch-n-free-online/">Create Digital Music</a> on Glitch’n: “A $5 modular drum circuit, a free online course, and how it grows into more.”'),
    ("Aug 2026", "The Audio Shoulder Rest is the “Featured Product” in <i>The Strad</i>, August issue."),
    ("May 2026", "Qualcomm Foundation funding for Glitch’n."),
    ("Sep 2025", '“Metaphysics,” from Thorn’s debut album <a href="https://ab-seththorn.bandcamp.com/album/a-curious-doubling-of-terms"><i>A Curious Doubling of Terms</i></a> (Audiobulb Records), on BBC Radio 3’s <a href="https://www.bbc.co.uk/programmes/m002jfr9"><i>Night Tracks</i></a>.'),
    ("Jun 2025", "NIME Highly Commended Paper Award."),
]
items = "\n".join(f'<li><span class="date">{d}</span>{t}</li>' for d, t in RECENT)
write("", "", f'<h1>Recently</h1>\n<ul class="recent">\n{items}\n</ul>',
      "Seth D. Thorn: violinist and Assistant Professor of Interactive Media, Arizona State University.")

# ---------------- Projects ----------------
PROJECTS = [
    ("glitchn", "Glitch’n", ("glitchn.net", "https://www.glitchn.net"), "glitchn_poster.jpg", "Glitch’n poster",
     ["A community program that introduces teens and young adults to electronics through circuit bending. A weeklong summer course leads into paid internships as public facilitators and instructors.",
      "Nearly sixty students finished the 2025 course; fourteen went on to paid internships.",
      "Glitch’n AI adds the Glitch’n Neuron: a board with three weighted inputs, a leaky integrator and a spike output. Students tune its weights by hand until it detects a feature of their circuit’s sound, such as a burst of glitches or a change in rhythm, and changes how the circuit plays."],
     '<a href="https://www.nsf.gov/awardsearch/showAward?AWD_ID=2432637">NSF AISL EAGER</a>, $296,239, with a $59,082 supplement for Glitch’n AI, 2026–27. Principal Investigator.'),
    ("audiobulb", "A Curious Doubling of Terms", ("Bandcamp", "https://ab-seththorn.bandcamp.com/album/a-curious-doubling-of-terms"), "album.jpg", "A Curious Doubling of Terms album cover",
     ["Violin and experimental code, Audiobulb Records, September 2025.",
      "“Metaphysics” was played on BBC Radio 3’s <i>Night Tracks</i>. The album made Best of 2025 lists from Igloo Magazine and others."],
     None),
    ("matter2", "Matter Squared", ("mattersquared.com", "https://mattersquared.com"), "asr.jpg", "Audio Shoulder Rest",
     ["The Audio Shoulder Rest: a Bluetooth shoulder rest for violin and viola with a speaker and a haptic actuator, so players hear and feel rhythm through the instrument.",
      "An ASU spinout, protected by issued and pending patents."],
     None),
    ("glitch-cloud", "Glitch Cloud Audio", ("glitchcloud.us", "https://glitchcloud.us"), "haze.jpg", "Haze pedal",
     ["Experimental, boutique pedals: generative instruments for asymmetry, pattern and process, rooted in the virtual patching of computer music circa Y2K. The artwork for each is made with an invited Arizona artist.",
      "“It’s fantastic. A simple unlock to a sprawling garden.” — Taylor Deupree, 12K"],
     None),
    ("newmt", "NEWMT", ("NEWMT app", "https://playnewmt.github.io/app/"), "newmt.jpg", "NEWMT",
     ["Movement-based computational thinking for teachers and neurodiverse middle school students, designed to work in hybrid and remote classrooms.",
      "It grew out of earlier research into wearable music: collectively playable instruments and playful, body-centric interaction."],
     '<a href="https://www.nsf.gov/awardsearch/showAward?AWD_ID=2122924">NSF CS4All</a>, $998,712, 2021–2025. Co-PI.'),
    ("modular", "Modular", ("Instagram", "https://www.instagram.com/se.thorn/"), "modular-1.jpg", "Violin and modular system",
     ["Generative instruments and effects written for Bela, Daisy, and Versio hardware, driven by live violin improvisation."],
     None),
]
entries = []
for slug, name, link, image, alt, paras, fact in PROJECTS:
    lk = f'<p class="link"><a href="{link[1]}">{link[0]}</a></p>' if link else ""
    ps = "".join(f"<p>{p}</p>" for p in paras)
    fc = f'<p class="quiet">{fact}</p>' if fact else ""
    entries.append(f"""<article class="entry" id="{slug}">
<figure><img src="/media/{image}" alt="{E(alt)}" loading="lazy"></figure>
<div class="text">
<h2>{name}</h2>{lk}
{ps}{fc}
</div>
</article>""")
write("projects", "Current Projects", "\n".join(entries), "Current projects by Seth D. Thorn.", "wide")
for slug, *_ in PROJECTS:
    redirect(slug, f"/projects/#{slug}")

# ---------------- About ----------------
BIO = [
    "Seth Thorn is Assistant Professor of Interactive Media in <i>The School of Games, Arts, Media, and Engineering</i> at Arizona State University. His research explores sound- and music-informed computational tools and theoretical perspectives that challenge normativity and cognitivism in HCI. Thorn is also an accomplished professional violinist and is active in arts entrepreneurship.",
    "Thorn has served as Principal Investigator and Co-Principal Investigator for the National Science Foundation’s AISL and CS4All programs. He is creator and director of <a href=\"https://www.glitchn.net\">Glitch’n</a>; founder and principal of the ASU ed-tech spinout <a href=\"https://mattersquared.com\">Matter Squared LLC</a>; and owner of <a href=\"https://glitchcloud.us\">Glitch Cloud Audio LLC</a>, a studio for his DSP designs, released as small-run effects pedals.",
    "Publications appear in leading venues in philosophy, music, and HCI, including <i>Leonardo Music Journal</i> (MIT Press), <i>Qui Parle</i> (UC Berkeley), <i>Wearable Technologies</i> (Cambridge University Press), <i>Organised Sound</i> (Cambridge University Press), ACM conferences (TEI, C&amp;C, MOCO, Audio Mostly), NIME, ICMC, IEEE RESPECT, and xCoax. Thorn has received paper and performance awards from NIME, ISMIR, and ACM Audio Mostly.",
    "Dr. Thorn received the inaugural peer-nominated Teaching Innovation Award from The GAME School at ASU in 2025. His creative work has been recognized twice at the Guthman Competition at Georgia Tech, featured in <i>Electronic Sound Magazine</i>, and broadcast on BBC Radio 3. Thorn is also the recipient of funding from the Qualcomm Foundation. Thorn earned his PhD at Brown University and was a Fulbright research fellow in Frankfurt am Main, Germany in philosophy.",
]
bio = "".join(f"<p>{p}</p>" for p in BIO)
contact = ""
write("about", "About", f"""<article class="entry">
<figure class="portrait"><img src="/media/thorn_violin.jpg" alt="Seth Thorn playing violin"><figcaption class="quiet" style="font-size:13px;margin-top:6px">Photo: Brandon Sullivan / ASU</figcaption></figure>
<div class="text">
<h2>About</h2>
{bio}
{contact}
</div>
</article>""", "About Seth D. Thorn.", "wide")

# ---------------- 404 + CSS ----------------
write("_404", "Not found", '<p style="margin-top:0">Nothing here.</p>', "Not found.")
os.replace(os.path.join(SITE, "_404", "index.html"), os.path.join(SITE, "404.html"))
os.rmdir(os.path.join(SITE, "_404"))
open(os.path.join(SITE, "style.css"), "w").write(CSS)
print("built")
