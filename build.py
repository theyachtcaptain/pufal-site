#!/usr/bin/env python3
"""Builds the static pages for aaronpufal.com into ./public.

Naming rules for this site (from the You Are Family book project):
- The Gulf principal Aaron worked for is never named, and his yacht is never named.
  (The Marlow 61 ImmunoLin from the Final Act rescue is fine to name.)
  Say "a member of an Emirati royal family" or "an Emirati sheikh", and "the yacht".
  Working for the royal family is a selling point of the book, so do say it. The words "royal" and "royalty" are fine in general;
  just never name that one boat or specific members of the royal family.
- Only people the book treats as public are named here. When unsure, leave the name out.
- Do not say he was "recruited" at the embassy.


Edit the content below, run `python3 build.py`, commit and push.
Cloudflare publishes whatever is in ./public.
"""
import json
import os
from datetime import date
from html import escape

SITE = "https://aaronpufal.com"
PUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
TODAY = date.today().isoformat()

AMAZON = "https://www.amazon.com/dp/1067377301"
AMAZON_YAF = "https://a.co/d/00m2lfCM"
AUDIBLE = "https://www.audible.com/pd/Chasing-Legends-Audiobook/B0GYQ9BGVC"
SIGNED = "https://www.advcannonball.com/registration/p/chasing-legends-motorcycle-stories-from-the-podcast-trail-book-paperback"
RALLY = "https://www.advcannonball.com/"
PODCAST = "https://www.advcannonball.com/podcast"
INSTAGRAM = "https://www.instagram.com/theyachtcaptain"
FACEBOOK = "https://www.facebook.com/aaron.Hamalam"
GOODREADS = "https://www.goodreads.com/author/show/68762614.Aaron_Pufal"
GOODREADS_CL = "https://www.goodreads.com/book/show/248311308-chasing-legends"

CL_TITLE = "Chasing Legends"
CL_SUB = "Motorcycle Stories from the Podcast Trail"
YAF_TITLE = "You Are Family"
YAF_SUB = "A Yacht Captain, a Fixer, and a CIA Asset Inside the World of the Ultra Rich"

IMAGES = {
    "cl": ("chasing-legends-book-cover", "Cover of Chasing Legends: Motorcycle Stories from the Podcast Trail by Aaron Pufal"),
    "yaf": ("you-are-family-by-aaron-pufal-book-cover", "Cover of You Are Family by Aaron Pufal, showing a motor yacht on fire at sea"),
    "author": ("aaron-pufal-2024", "Aaron Pufal, author of Chasing Legends and You Are Family, in motorcycle riding gear"),
    "podcast": ("aaron-pufal-podcast-recording", "Aaron Pufal at the microphone, wearing headphones, recording a podcast"),
    "ev": ("aaron-pufal-ev-cannonball-finish-portofino", "Aaron Pufal with the Harley-Davidson LiveWire One at the Cannonball finish line marker, Portofino Hotel, Redondo Beach"),
    "tt": ("aaron-pufal-isle-of-man-tt", "Aaron Pufal in an ADV Cannonball jersey, holding a camera, at the Isle of Man TT"),
    "relief": ("aaron-pufal-humanitarian-relief-supplies", "Aaron Pufal standing among boxes of donated relief supplies"),
    "signing": ("aaron-pufal-chasing-legends-book-signing", "Aaron Pufal holding a copy of Chasing Legends in front of a motorcycle"),
    "captain": ("aaron-pufal-yacht-captain", "Aaron Pufal, author of You Are Family, in his yacht captain's uniform"),
    "studio": ("aaron-pufal-adv-cannonball-podcast-studio", "Aaron Pufal in the ADV Cannonball Podcast studio, seated beside the microphone"),
    "podlogo": ("adv-cannonball-podcast-logo", "ADV Cannonball Podcast logo: an adventure motorcycle on a road at sunset"),
}

POD_AWARDS = [
    ("dotCOMM Awards", "Gold Winner", "2025"),
    ("MarCom Awards", "Gold Winner", "2025"),
    ("AVA Digital Awards", "Gold Winner", "2026"),
    ("The Communicator Awards", "Award of Excellence", ""),
]

AWARDS = [
    ("National Indie Excellence Awards", "Winner", "New Non-Fiction"),
    ("The BookFest Awards", "First Place", "Non-Fiction"),
    ("IndieReader Discovery Awards", "Winner", "Sports"),
    ("International Impact Book Awards", "Winner", "Biographies and Memoirs"),
]

PRESS = [
    ("Motorcycle News", "Recommended reading list", "https://www.motorcyclenews.com/bike-kit/accessories/more-motorcycle-book-reviews/"),
    ("ADVrider", "Book feature", "https://advrider.com/new-book-chasing-legends-with-adv-conversations"),
    ("Men's Insider", "Author feature", "https://mensinsider.com/chasing-legends-aaron-pufal-and-the-power-of-persistence"),
    ("Associated Press", "Featured on the AP News wire", "https://apnews.com/press-release/marketersmedia/aaron-pufal-announces-the-release-of-chasing-legends-motorcycle-stories-from-the-podcast-trail-15bc6030544a9c5d48e5278a15969d10"),
]

APPLE_POD = "https://podcasts.apple.com/us/podcast/adv-cannonball/id1785414451"
SPOTIFY_POD = "https://open.spotify.com/show/3izo66mztyulbIMu014LYm"
EP = "https://www.buzzsprout.com/2433704/episodes/"

# (name, note, episode page). Notes come from the episode titles.
PROFILES = [
    ("Ted Simon", "Recorded in France for his 94th birthday", EP + "17104727-ted-simon-live-in-france-94th-birthday-special-adv-cannonball-news"),
    ("Elspeth Beard", "Recorded in Surrey, England", EP + "16831591-elspeth-beard-in-surrey-england-adv-cannonball-news-adventure-motorcycle-talk-with-taylor-and-aaron"),
    ("Charley Boorman", "On Long Way Home", EP + "17135676-charley-boorman-long-way-home-interview-59-club-in-london-and-2025-26-pre-ride-report-with-hunter-wray"),
    ("Austin Vince", "Recorded at Windsor Castle", EP + "17171446-austin-vince-live-in-windsor-castle-adv-cannonball-news"),
    ("Sam Manicom", "Recorded at the Ace Cafe, London", EP + "17243252-sam-manicom-live-from-the-ace-cafe-london-adv-cannonball-news"),
    ("Claudio von Planta", "Motorcycle filmmaker", EP + "17831707-claudio-von-planta-motorcycle-filmmaker-interview"),
    ("Sterling Noren", "Filmmaker interview", EP + "16545947-sterling-noren-interview-electric-motorcycle-exemption-and-adv-cannonball-news"),
    ("Lyndon Poskitt", "Recorded live in Europe", EP + "17135476-lyndon-poskitt-robin-poskitt-interviews-live-in-europe-2025-adv-cannonball-news"),
    ("Robin Poskitt", "Recorded live in Europe", EP + "17135476-lyndon-poskitt-robin-poskitt-interviews-live-in-europe-2025-adv-cannonball-news"),
    ("Joey Evans", "Death Before DNF", EP + "17444216-death-before-dnf-the-joey-evans-interview-adv-cannonball-rally-news"),
    ("Jeremy Kroeker", "Adventure author", EP + "17875856-live-from-the-the-himalayas-and-an-interview-with-jeremy-kroeker-adv-author"),
    ("Mark Richardson", "Author of Zen and Now", EP + "16907275-zen-now-mark-richardson-spring-ride-report-in-sweden-and-adv-cannonball-updates"),
    ("Alex Chalmers", "Chair, Nationwide Association of Blood Bikes", EP + "17212315-blood-bikers-not-what-you-think-live-from-the-uk-and-adv-cannonball-rally-news"),
    ("Beau Earnest", "Motorcycle Cannonball record holder", EP + "16878274-beau-earnest-motorcycle-cannonball-record-holder-interview-adv-cannonball-rally-news"),
    ("Danny McGee", "From SOUTHBOUND", EP + "17618744-danny-mcgee-from-southbound-adv-cannonball-rally-news"),
    ("Jordan Gibbons", "Author of Riding in the Wild", EP + "16786536-jordan-gibbons-author-of-riding-in-the-wild-pr-at-norton-motorcycles-london-uk-interview-adv-cannonball-rally-news"),
    ("Captain Lee Rosbach", "From Below Deck", EP + "16693065-captain-lee-rosbach-from-below-deck-can-am-motorcycles-brand-ambassador-adv-cannonball-news"),
    ("Robert Baldinger", "Live from Stockholm, Sweden", EP + "17289325-robert-baldinger-live-from-stockholm-sweden-adv-cannonball-rally-news"),
    ("The Blood Bikers", "Live from the UK", EP + "17212315-blood-bikers-not-what-you-think-live-from-the-uk-and-adv-cannonball-rally-news"),
    ("The 59 Club", "In East London", EP + "17135676-charley-boorman-long-way-home-interview-59-club-in-london-and-2025-26-pre-ride-report-with-hunter-wray"),
    ("The Ace Cafe", "London", EP + "17243252-sam-manicom-live-from-the-ace-cafe-london-adv-cannonball-news"),
    ("The Dakar Rally", "Dakar chat", EP + "18598366-winter-adv-camping-plus-dakar-chat-and-adv-rally-news"),
    ("Long Way Home", "With Charley Boorman", EP + "17135676-charley-boorman-long-way-home-interview-59-club-in-london-and-2025-26-pre-ride-report-with-hunter-wray"),
]

ICON_MIC = '<svg viewBox="0 0 48 48" width="44" height="44" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><rect x="18" y="5" width="12" height="22" rx="6"/><path d="M11 22a13 13 0 0 0 26 0"/><path d="M24 35v8"/><path d="M16 43h16"/></svg>'
ICON_PHONES = '<svg viewBox="0 0 48 48" width="44" height="44" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 30v-6a16 16 0 0 1 32 0v6"/><rect x="6" y="28" width="9" height="14" rx="3"/><rect x="33" y="28" width="9" height="14" rx="3"/></svg>'


def find_image(key):
    stem, alt = IMAGES[key]
    for ext in ("webp", "jpg", "png"):
        if os.path.exists(os.path.join(PUB, "images", f"{stem}.{ext}")):
            return f"/images/{stem}.{ext}", alt
    return None, alt


def img_size(src):
    from PIL import Image
    with Image.open(os.path.join(PUB, src.lstrip("/"))) as im:
        return im.size


def cover(key, title, sub, alt_style=False, eager=False):
    src, alt = find_image(key)
    if src:
        w, h = img_size(src)
        load = 'fetchpriority="high"' if eager else 'loading="lazy"'
        return f'<div class="cover has-img"><img src="{src}" alt="{escape(alt)}" width="{w}" height="{h}" {load}></div>'
    cls = "cover alt" if alt_style else "cover"
    return (f'<div class="{cls}" role="img" aria-label="{escape(alt)}">'
            f'<div><div class="c-title">{escape(title)}</div><div class="c-sub">{escape(sub)}</div></div>'
            f'<div class="c-author">Aaron Pufal</div></div>')


def portrait(small=False, key="author", wide=False):
    src, alt = find_image(key)
    if src:
        w, h = img_size(src)
        cls = "portrait has-img small" if small else "portrait has-img"
        if w >= h or wide:
            cls += " wide"
        return f'<div class="{cls}"><img src="{src}" alt="{escape(alt)}" width="{w}" height="{h}" loading="lazy"></div>'
    return '<div class="portrait" role="img" aria-label="Portrait of Aaron Pufal">Author photo to come</div>'


def pod_awards_list():
    items = "".join(
        f'<li><strong>{escape(n)}</strong><span><span class="result">{escape(r)}</span>{", " + escape(y) if y else ""}</span></li>'
        for n, r, y in POD_AWARDS)
    return f'<ul class="awards">{items}</ul>'


def awards_list():
    items = "".join(
        f'<li><strong>{escape(n)}</strong><span><span class="result">{escape(r)}</span>, {escape(c)}</span></li>'
        for n, r, c in AWARDS)
    return f'<ul class="awards">{items}</ul>'


APPEARANCES = [
    ("Chasing the Horizon", "Podcast guest, August 2026: Aaron Pufal, Electric Cannonball Pioneer", "https://open.spotify.com/episode/5knQXskPvKyIqHUMwciamR"),
    ("Motorcycles & Misfits", "Podcast guest, October 2026: Aaron Pufal and the EV and ADV Cannonballs", "https://podcasts.apple.com/us/podcast/motorcycles-misfits/id687516909"),
]


def press_list(items=None):
    items = "".join(
        f'<li><strong><a href="{u}" rel="noopener">{escape(n)}</a></strong><span>{escape(d)}</span></li>'
        for n, d, u in (items or PRESS))
    return f'<ul class="awards">{items}</ul>'


PERSON = {
    "@type": "Person",
    "@id": f"{SITE}/#aaron-pufal",
    "name": "Aaron Pufal",
    "url": f"{SITE}/",
    "jobTitle": "Author",
    "image": f"{SITE}/images/aaron-pufal-2024.jpg",
    "description": "Nonfiction author, former yacht captain, rally master of the ADV Cannonball Rally and co-host of the ADV Cannonball Podcast.",
    "memberOf": {"@type": "Organization", "name": "Canadian Authors Association", "url": "https://canadianauthors.org/"},
    "sameAs": [
        "https://www.advcannonball.com/aaron-pufal",
        AMAZON,
        FACEBOOK,
        INSTAGRAM,
        GOODREADS,
    ],
}

BOOK_CL = {
    "@type": "Book",
    "@id": f"{SITE}/chasing-legends/#book",
    "name": f"{CL_TITLE}: {CL_SUB}",
    "alternateName": CL_TITLE,
    "author": {"@id": f"{SITE}/#aaron-pufal"},
    "url": f"{SITE}/chasing-legends/",
    "sameAs": [GOODREADS_CL],
    "inLanguage": "en",
    "genre": ["Nonfiction", "Motorcycling", "Adventure travel", "Biography"],
    "description": "Award winning nonfiction: profiles of the riders, writers and filmmakers who shaped adventure motorcycling, drawn from four years of conversations on the ADV Cannonball Podcast.",
    "award": [f"{n}: {r}, {c}" for n, r, c in AWARDS],
    "workExample": [
        {"@type": "Book", "bookFormat": "https://schema.org/Paperback", "isbn": "9781067377304", "url": AMAZON},
        {"@type": "Book", "bookFormat": "https://schema.org/Hardcover", "url": AMAZON},
        {"@type": "Book", "bookFormat": "https://schema.org/EBook", "url": AMAZON},
        {"@type": "Audiobook", "bookFormat": "https://schema.org/AudiobookFormat", "url": AUDIBLE},
    ],
}

BOOK_YAF = {
    "@type": "Book",
    "@id": f"{SITE}/you-are-family/#book",
    "name": f"{YAF_TITLE}: {YAF_SUB}",
    "alternateName": YAF_TITLE,
    "author": {"@id": f"{SITE}/#aaron-pufal"},
    "url": f"{SITE}/you-are-family/",
    "inLanguage": "en",
    "genre": ["Memoir", "Nonfiction"],
    "datePublished": "2026-12",
    "sameAs": [AMAZON_YAF],
    "description": "Aaron Pufal's memoir of 25 years as a superyacht captain, fixer, and CIA asset for billionaires and royalty, with a counterintelligence handbook. On Amazon.",
    "image": f"{SITE}/images/you-are-family-by-aaron-pufal-book-cover.jpg",
    "keywords": "CIA memoir, superyacht captain, fixer, kompromat, counterintelligence handbook, Hurricane Otis, Motor Yacht Litos, Northern Marine, Fraser Yachts, Iowa governor",
    "workExample": [
        {"@type": "Book", "bookFormat": "https://schema.org/Paperback", "isbn": "9781067377342"},
        {"@type": "Book", "bookFormat": "https://schema.org/Hardcover", "isbn": "9781067377359"},
    ],
}

NAV = [
    ("/chasing-legends/", "Chasing Legends"),
    ("/you-are-family/", "You Are Family"),
    ("/about/", "About"),
    ("/press/", "Press"),
    ("/contact/", "Contact"),
]


def page(path, title, desc, body, graph, og_type="website", og_image_key=None, og_title=None, og_desc=None):
    og_title = og_title or title
    og_desc = og_desc or desc
    canonical = SITE + path
    cur = ' aria-current="page"'
    nav = "".join(
        f'<li><a href="{h}"{cur if h == path else ""}>{escape(t)}</a></li>'
        for h, t in NAV)
    ld = {"@context": "https://schema.org", "@graph": graph}
    og_img = ""
    if og_image_key:
        src, _ = find_image(og_image_key)
        if src:
            og_img = f'<meta property="og:image" content="{SITE}{src}">\n<meta name="twitter:card" content="summary_large_image">'
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="author" content="Aaron Pufal">
<meta name="msvalidate.01" content="125FBC341826DCA9AE3E2B80E21F60D3">
<link rel="canonical" href="{canonical}">
<meta property="og:site_name" content="Aaron Pufal">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{escape(og_title)}">
<meta property="og:description" content="{escape(og_desc)}">
<meta property="og:url" content="{canonical}">
{og_img}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap">
    <a class="site-name" href="/">Aaron Pufal</a>
    <nav class="site-nav" aria-label="Main"><ul>{nav}</ul></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap">
    <p style="margin:0">&copy; {date.today().year} Aaron Pufal. All rights reserved.</p>
    <ul>
      <li><a href="{RALLY}" rel="noopener">ADV Cannonball Rally</a></li>
      <li><a href="{PODCAST}" rel="noopener">ADV Cannonball Podcast</a></li>
      <li><a href="{FACEBOOK}" rel="noopener">Facebook</a></li>
      <li><a href="{INSTAGRAM}" rel="noopener">Instagram</a></li>
      <li><a href="{GOODREADS}" rel="noopener">Goodreads</a></li>
      <li><a href="/press/">Press</a></li>
      <li><a href="/contact/">Contact</a></li>
    </ul>
  </div>
</footer>
<script src="/js/site.js" defer></script>
</body>
</html>
"""
    out = os.path.join(PUB, path.strip("/"), "index.html") if path != "/404.html" else os.path.join(PUB, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)


def crumbs(name, path):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Aaron Pufal", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": SITE + path},
    ]}


# ---------------------------------------------------------------- Questions (shown on each book page, also as FAQ structured data)
FAQ_CL = [
    ("What is Chasing Legends about?",
     "Chasing Legends: Motorcycle Stories from the Podcast Trail profiles the people who shaped adventure motorcycling. It is drawn from Aaron Pufal's conversations with them on the ADV Cannonball Podcast."),
    ("Who is in the book?",
     "Ted Simon, Elspeth Beard, Charley Boorman, Austin Vince, Sam Manicom, Claudio von Planta, Sterling Noren, Lyndon Poskitt, and many more. The full list, with a link to each podcast conversation, is on this page."),
    ("What formats is Chasing Legends available in?",
     "Paperback, hardcover, eBook, and audiobook. It is sold in stores and on Amazon, and the audiobook is on Audible."),
    ("Can I get a signed copy?",
     "Yes. Signed paperbacks are sold through the ADV Cannonball store at advcannonball.com."),
    ("What awards has Chasing Legends won?",
     "Four: " + "; ".join(f"{n} ({r}, {c})" for n, r, c in AWARDS) + "."),
    ("Can I hear the original conversations?",
     "Yes. Every conversation is an episode of the ADV Cannonball Podcast, free on Apple Podcasts and Spotify."),
]
FAQ_YAF = [
    ("What is You Are Family about?",
     "You Are Family is Aaron Pufal's memoir of twenty-five years as a yacht captain, estate manager, and fixer for billionaires and royalty, including the years he was a CIA asset in the United Arab Emirates. It is two books in one: the memoir, and Kompromat, a counterintelligence handbook on physical security, network security, cybersecurity, and the honeypot."),
    ("Who is Aaron Pufal?",
     "Aaron Pufal is an award-winning author, co-host of the ADV Cannonball Podcast, and founder of the ADV Cannonball Rally. Before that he spent twenty-five years as a yacht captain, estate manager, and fixer. His first book, Chasing Legends: Motorcycle Stories from the Podcast Trail, won the 2026 National Indie Excellence Award for New Non-Fiction."),
    ("Is You Are Family a true story?",
     "Yes. It is a first-person memoir with more than 100 photographs, maps, and drawings. The author calls it a record, not a tell-all, kept by a man who never signed a non-disclosure agreement."),
    ("What happened to the Motor Yacht Litos in Hurricane Otis?",
     "The Litos was a 98-foot motor yacht the author ran from Florida through the Panama Canal to Acapulco. In 2023, years after he left her, she went down in Hurricane Otis with her four crew. The book tells that night hour by hour and follows the search that came after."),
    ("Which yacht capsized at its launch on national television?",
     "The Blood Baron, an 85-foot, ten-million-dollar expedition yacht built at the Northern Marine shipyard and renamed Baaden, capsized at her launch in 2014 on national television. The book covers the build, the handover of its management to Fraser Yachts, the National Transportation Safety Board's findings, and the lawsuit that followed."),
    ("What is the Kompromat handbook?",
     "Kompromat is the second book inside You Are Family: eleven short chapters on protecting a principal, a yacht, and an estate, and on the honeypot, the phone in your pocket, the wrench attack, and the worst hour. It is written for yacht captains, estate managers, private jet crews, and security professionals, with lessons for executives, decision makers, and lawyers."),
    ("Does the book cover Donald Trump, Russia, and kompromat?",
     "Yes. The last chapter, The Long Game, covers the long game of influence and kompromat played by Russia and China. It gives the author's opinion, as a 25-year insider trained to collect compromising material, on the claim that Russia holds kompromat on Donald Trump: a scheme of that kind is not outside the realm of possibility."),
    ("Who is the Iowa family in You Are Family?",
     "The author spent fourteen years working for the Lauridsen family of Iowa. The chapter How to Buy a Governor covers the thirteen million dollars the family put behind the campaign of Rob Sand, elected governor of Iowa in November 2026, and a toast to owning the White House within the decade."),
    ("Where can I buy You Are Family?",
     "You Are Family is available in paperback and hardcover, in stores and on Amazon."),
]


def faq_section(items, hid, extra="", heading="Questions"):
    rows = "".join(f"<h3>{escape(q)}</h3><p>{escape(a)}</p>" for q, a in items)
    return f"""
<section aria-labelledby="{hid}">
  <div class="wrap split">
    <h2 id="{hid}">{escape(heading)}</h2>
    <div class="prose faq">{rows}{extra}</div>
  </div>
</section>
"""


CL_BUY = f'<div class="actions" style="margin-top:1.8rem"><a class="btn buy" href="{AMAZON}" rel="noopener">Buy on Amazon</a><a class="btn ghost" href="{AUDIBLE}" rel="noopener">Listen on Audible</a><a class="btn ghost" href="{SIGNED}" rel="noopener">Get a signed copy</a><a class="btn ghost" href="{GOODREADS_CL}" rel="noopener">Rate it on Goodreads</a></div>'


def faq_graph(items):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


# ---------------------------------------------------------------- Home
home = f"""
<div class="hero has-photo">
  <div class="hero-top">
    <div class="hero-img"><img src="/images/aaron-pufal-chasing-legends-book-signing.jpg" alt="{escape(IMAGES['signing'][1])}" width="871" height="1216" fetchpriority="high"></div>
    <div class="wrap">
      <h1><span>Aaron</span> <span>Pufal</span></h1>
      <p class="lead">Nonfiction author. He wrote the award winning <a href="/chasing-legends/">Chasing Legends</a>, and his memoir <a href="/you-are-family/">You Are Family</a> is out now.</p>
      <div class="actions"><a class="btn on-band" href="{AMAZON_YAF}" rel="noopener">Buy You Are Family on Amazon</a><a class="btn on-band ghost" href="{AMAZON}" rel="noopener">Buy Chasing Legends on Amazon</a></div>
    </div>
  </div>
  <div class="wrap">
    <ul class="hero-facts">
      <li><strong>25 years at sea</strong>Yacht captain and fixer for billionaires and royalty</li>
      <li><strong>ADV Cannonball</strong>Founder and rally master of the coast to coast motorcycle rally</li>
      <li><strong>100 hours, 17 minutes</strong>Electric motorcycle Cannonball record, Manhattan to Redondo Beach</li>
    </ul>
  </div>
</div>

<section class="feature" aria-labelledby="new-h">
  <div class="wrap">
    <h2 id="new-h" class="kicker">New release</h2>
    <article class="book big">
      <a href="/you-are-family/" aria-hidden="true" tabindex="-1">{cover("yaf", YAF_TITLE, YAF_SUB, alt_style=True, eager=True)}</a>
      <div class="body">
        <p class="status">Out now in paperback and hardcover</p>
        <h3 class="book-title"><a href="/you-are-family/">{YAF_TITLE}</a></h3>
        <p class="subtitle">{YAF_SUB}</p>
        <p class="tagline">They call you family. The ending is already written.</p>
        <p>A memoir of 25 years running yachts and estates for billionaires and a Gulf royal family, and of what it costs to be told you are one of them. Inside the American embassy in Abu Dhabi he was given no choice: cooperate with the CIA, or lose his visa.</p>
        <p class="muted small">Two books in one cover: the memoir, and a counterintelligence handbook written from the inside. More than 100 photographs, maps, and drawings.</p>
        <div class="actions">
          <a class="btn buy" href="{AMAZON_YAF}" rel="noopener">Get the book on Amazon</a>
          <a class="btn ghost" href="/you-are-family/">About the book</a>
        </div>
        <p class="news-line"><strong>Press release, December 22, 2026:</strong> <a href="/press/you-are-family-out-worldwide/">You Are Family is out worldwide.</a></p>
      </div>
    </article>
  </div>
</section>

<section aria-labelledby="books-h">
  <div class="wrap">
    <h2 id="books-h" class="kicker">Also by Aaron Pufal</h2>
    <article class="book">
      <a href="/chasing-legends/" aria-hidden="true" tabindex="-1">{cover("cl", CL_TITLE, CL_SUB)}</a>
      <div class="body">
        <p class="status">Out now in paperback, hardcover, eBook, and audiobook</p>
        <h3 class="book-title"><a href="/chasing-legends/">{CL_TITLE}</a></h3>
        <p class="subtitle">{CL_SUB}</p>
        <p>Four years of conversations with the people who defined adventure motorcycling, set down in one volume. Ted Simon, Elspeth Beard, Charley Boorman, Austin Vince and more.</p>
        <p class="muted small">Winner of the National Indie Excellence Award, the IndieReader Discovery Award and the International Impact Book Award.</p>
        <div class="actions">
          <a class="btn buy" href="{AMAZON}" rel="noopener">Buy on Amazon</a>
          <a class="btn ghost" href="{AUDIBLE}" rel="noopener">Listen on Audible</a>
          <a class="btn ghost" href="{SIGNED}" rel="noopener">Get a signed copy</a>
          <a class="btn ghost" href="/chasing-legends/">About the book</a>
        </div>
      </div>
    </article>
  </div>
</section>

<section aria-labelledby="awards-h">
  <div class="wrap">
    <h2 id="awards-h">Awards for Chasing Legends</h2>
    {awards_list()}
  </div>
</section>

<section aria-labelledby="about-h">
  <div class="wrap split">
    <div>
      <h2 id="about-h">About the author</h2>
      {portrait(key="tt")}
    </div>
    <div class="prose">
      <p>Aaron Pufal spent more than two decades as a professional yacht captain before he founded the ADV Cannonball Rally and its podcast. He writes nonfiction about the people he has met along the way, and about the places that work took him.</p>
      <div class="actions"><a class="btn ghost" href="/about/">Read the full biography</a><a class="btn ghost" href="{GOODREADS}" rel="noopener">Follow on Goodreads</a></div>
    </div>
  </div>
</section>
"""
page("/", "Aaron Pufal | Author of Chasing Legends and You Are Family",
     "Official site of nonfiction author Aaron Pufal: the award winning Chasing Legends: Motorcycle Stories from the Podcast Trail, and the memoir You Are Family, out now on Amazon.",
     home,
     [{"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": "Aaron Pufal", "publisher": {"@id": f"{SITE}/#aaron-pufal"}, "inLanguage": "en"},
      PERSON, BOOK_CL, BOOK_YAF],
     og_image_key="cl")

# ---------------------------------------------------------------- Chasing Legends
names = "".join(
    f'<li><a href="{u}" rel="noopener"><span class="ep-name">{escape(n)}</span><span class="ep-note">{escape(d)}</span><span class="ep-go">Listen</span></a></li>'
    for n, d, u in PROFILES)
cl = f"""
<div class="page-head">
  <div class="wrap">
    <p class="status">Out now in paperback, hardcover, eBook, and audiobook</p>
    <h1>{CL_TITLE}</h1>
    <p class="sub">{CL_SUB}</p>
    <div class="actions"><a class="btn buy" href="{AMAZON}" rel="noopener">Buy on Amazon</a></div>
  </div>
</div>

<section aria-label="About the book">
  <div class="wrap book">
    {cover("cl", CL_TITLE, CL_SUB, eager=True)}
    <div class="body">
      <p>Chasing Legends collects the voices and journeys from the ADV Cannonball Podcast into one volume. It took four years to make.</p>
      <p>Each chapter profiles a rider, writer or filmmaker who helped shape adventure motorcycling: the people who rode around the world before there was a map for it, and the ones still out there now. The stories are drawn from long conversations recorded for the podcast, and they keep the detail that only a long conversation gets you.</p>
      <p>It is written for riders, and for anyone who likes true stories about people who went a long way on purpose.</p>
      <div class="actions">
        <a class="btn buy" href="{AMAZON}" rel="noopener">Buy on Amazon</a>
        <a class="btn ghost" href="{AUDIBLE}" rel="noopener">Listen on Audible</a>
        <a class="btn ghost" href="{SIGNED}" rel="noopener">Get a signed copy</a>
      </div>
    </div>
  </div>
</section>

<section aria-labelledby="inside-h">
  <div class="wrap split">
    <h2 id="inside-h">Inside the book</h2>
    <div class="prose">
      <p>The book opens with the author's own story: the Honda CB750F he rode as a sixteen-year-old in Toronto, the yachting career that took him from Fort Lauderdale to the Middle East, and the firing that forced him to start again. He bought a motorcycle, started a podcast, and went looking for the people whose books and films had put him on the road in the first place.</p>
      <p>What follows is part memoir, part oral history. He rode and flew to meet his guests in person: in France, at Windsor Castle, at the Ace Cafe on London's North Circular, at the 59 Club in East London. The chapters are built from those conversations and from the miles between them.</p>
      <blockquote class="pull">
        <p>"Every legend I chased turned out to be an ordinary person who simply refused to stop."</p>
        <footer>Aaron Pufal, Chasing Legends</footer>
      </blockquote>
      <p>Chasing Legends reached number one in Amazon's motorcycles category on release. A Motorcycle News reviewer called it "a book I can't put down."</p>
    </div>
  </div>
</section>

<section aria-labelledby="pod-h">
  <div class="wrap">
    <h2 id="pod-h">Hear the conversations</h2>
    <p class="prose">Every chapter began as an episode of the ADV Cannonball Podcast, winner of the dotCOMM, MarCom, AVA Digital, and Communicator Awards. Follow the show, or go straight to a guest below.</p>
    <div class="pod-tiles">
      <a class="pod-tile" href="{APPLE_POD}" rel="noopener">
        <span class="pod-icon">{ICON_MIC}</span>
        <span class="pod-text"><span class="pod-small">Listen on</span><span class="pod-big">Apple Podcasts</span></span>
      </a>
      <a class="pod-tile" href="{SPOTIFY_POD}" rel="noopener">
        <span class="pod-icon">{ICON_PHONES}</span>
        <span class="pod-text"><span class="pod-small">Listen on</span><span class="pod-big">Spotify</span></span>
      </a>
    </div>
  </div>
</section>

<section aria-labelledby="who-h">
  <div class="wrap split">
    <div>
      <h2 id="who-h">Who is in the book</h2>
      <p class="muted small">Each name links to its episode of the podcast.</p>
    </div>
    <div>
      <ul class="eps">{names}</ul>
    </div>
  </div>
</section>

<section aria-labelledby="cl-awards-h">
  <div class="wrap">
    <h2 id="cl-awards-h">Awards</h2>
    {awards_list()}
    <h3>Recommended reading</h3>
    {press_list()}
  </div>
</section>

<section aria-labelledby="cl-author-h">
  <div class="wrap split">
    <div>
      <h2 id="cl-author-h">About the author</h2>
      {portrait(key="podcast")}
    </div>
    <div class="prose">
      <p>Aaron Pufal is the founder and rally master of the <a href="{RALLY}" rel="noopener">ADV Cannonball Rally</a> and the co-host and producer of the <a href="{PODCAST}" rel="noopener">ADV Cannonball Podcast</a>, where the conversations in this book began.</p>
      <div class="actions"><a class="btn ghost" href="/about/">Read the full biography</a><a class="btn ghost" href="{GOODREADS}" rel="noopener">Follow on Goodreads</a></div>
    </div>
  </div>
</section>

{faq_section(FAQ_CL, "cl-faq-h", CL_BUY)}
<section aria-labelledby="details-h">
  <div class="wrap split">
    <h2 id="details-h">Book details</h2>
    <div>
      <dl class="specs">
        <dt>Title</dt><dd>{CL_TITLE}: {CL_SUB}</dd>
        <dt>Author</dt><dd><a href="/about/">Aaron Pufal</a></dd>
        <dt>Category</dt><dd>Nonfiction, motorcycling, adventure travel</dd>
        <dt>Formats</dt><dd>Paperback, hardcover, eBook, audiobook</dd>
        <dt>Where to buy</dt><dd>In stores, on <a href="{AMAZON}" rel="noopener">Amazon</a>, on <a href="{AUDIBLE}" rel="noopener">Audible</a>, and <a href="{SIGNED}" rel="noopener">signed from the ADV Cannonball store</a></dd>
      </dl>
      <p class="muted small">Booksellers, libraries and media: <a href="/contact/">get in touch</a>.</p>
    </div>
  </div>
</section>
"""
page("/chasing-legends/", "Chasing Legends: Motorcycle Stories from the Podcast Trail | Aaron Pufal",
     "Chasing Legends by Aaron Pufal: award winning profiles of Ted Simon, Elspeth Beard, Charley Boorman, Austin Vince and the people who shaped adventure motorcycling. Paperback, hardcover, eBook, and audiobook.",
     cl, [PERSON, BOOK_CL, faq_graph(FAQ_CL), crumbs(CL_TITLE, "/chasing-legends/")], og_type="book", og_image_key="cl")

# ---------------------------------------------------------------- You Are Family
yaf = f"""
<div class="page-head">
  <div class="wrap">
    <p class="status">Out now in paperback and hardcover, in stores and on Amazon</p>
    <h1>{YAF_TITLE}</h1>
    <p class="sub">{YAF_SUB}</p>
    <div class="actions"><a class="btn buy" href="{AMAZON_YAF}" rel="noopener">Get the book on Amazon</a></div>
  </div>
</div>

<section aria-label="About the book">
  <div class="wrap book">
    {cover("yaf", YAF_TITLE, YAF_SUB, alt_style=True, eager=True)}
    <div class="body">
      <p class="tagline">They call you family. The ending is already written.</p>
      <p>You Are Family is Aaron Pufal's memoir of twenty-five years as a yacht captain, estate manager, and fixer in the private service of the ultra-wealthy, including his years as a CIA asset.</p>
      <p>It is two books in one: a memoir told in a prologue, twenty chapters in three parts, and an epilogue, and Kompromat, a counterintelligence handbook in eleven chapters.</p>
      <p>It runs from Abu Dhabi and Dubai to Acapulco, Iowa, Lviv, and Aspen, and ends with a severance that came to a fraction of what he had been promised. Its central question is what loyalty is worth when only one side is ever asked to pay for it.</p>
      <p class="muted small">The book includes more than 100 photographs, maps, and drawings. By the award-winning author of <a href="/chasing-legends/">Chasing Legends</a>.</p>
      <div class="actions buy-row">
        <a class="btn buy" href="{AMAZON_YAF}" rel="noopener">Get the book on Amazon</a>
        <span class="buy-note">Paperback and hardcover. In stores and on Amazon.</span>
      </div>
    </div>
  </div>
</section>

<section aria-labelledby="yaf-one-h">
  <div class="wrap split">
    <div>
      <h2 id="yaf-one-h">Book One: The Memoir</h2>
      {portrait(key="captain")}
    </div>
    <div class="prose">
      <h3 class="first">Prologue: Lock 13</h3>
      <p>The book opens at a lock on the Erie Canal. Sixteen years earlier the author brought a billionaire's yacht up through it. Now he is parked on the gravel above the lock wall in a van, reading one more message from a reader of his first book asking why he never told his own story.</p>

      <h3>Part One: The Asset (chapters 1 to 9)</h3>
      <p>While captaining a large tri-deck yacht for a sheikh of the UAE's ruling family, the author walked into the American embassy in Abu Dhabi to apply for a fiancé visa and was given no choice: cooperate with the CIA, or the visa would never come. From then on he reported on his employer and on the guests who came aboard.</p>
      <p>These nine chapters follow that life: the embassy, the sheikh, the handler, the tradecraft, the court of soldiers and spies around His Highness, and the parties where the intelligence was. They run through the summer of 2006, when Israel and Hezbollah went to war and every room he sat in was talking about it. They also go back to where he started, at the very bottom of the yachting business.</p>
      <p>It tells the blood money story: a fisherman on the payroll of a sheikh's private island, killed in a net fishing accident, left to bleed out on the beach while the security detail watched, and a death that was priced and paid for instead of investigated. It explains why a superyacht is a collection platform and why a fixer, a crew member, or a broker can be collected on as easily as an owner.</p>

      <h3>Part Two: The Apprenticeship (chapters 10 to 13)</h3>
      <p>The Motor Yacht Litos, a 98-foot yacht run from Florida through the Panama Canal to Acapulco. Off Belize a party of stranded VIPs is adrift at night and nobody is coming, so the author and his first officer go out on two jet skis. In Acapulco a gunfight with grenades, a few blocks from his wife, sends them home.</p>
      <p>The part ends in 2023 with Hurricane Otis, told hour by hour: the Litos goes down with her four crew, years after the author left her, and the search that follows runs into the owners and their insurers.</p>

      <h3>Part Three: The Fixer (chapters 14 to 20)</h3>
      <p>Fourteen years with the Lauridsen family of Iowa, each chapter a story told in full and then the lesson in it. It starts with the Motor Yacht Final Act burning off Hilton Head and the five people the author took off her, working from the family's Marlow 61, the Motor Yacht ImmunoLin.</p>
      <p>Then comes the Blood Baron, an 85-foot, ten-million-dollar expedition yacht built at the Northern Marine shipyard: the handover of the build's management to Fraser Yachts, the launch in 2014 when, renamed Baaden, she capsized on national television, the National Transportation Safety Board's findings, and the lawsuit that followed.</p>
      <p>The pandemic chapter covers the family's bubble and the weaponization of religion as it reached the staff. War takes the author into Ukraine in 2022 on the family's budget, and tells the story of the 1940 letter that took his grandmother off a worker transport in Żyrardów, Poland. A recovery job runs from Los Angeles to Tel Aviv.</p>
      <p>The part ends with How to Buy a Governor: the dinner where the family decided who the next governor of Iowa would be, thirteen million dollars behind Rob Sand's campaign, sold to voters as grassroots, a toast to owning the White House within the decade, the Aspen ranch, and the severance envelope.</p>

      <h3>Epilogue: Lock 13</h3>
      <p>The memoir ends where it began, at the lock.</p>
    </div>
  </div>
</section>

<section aria-labelledby="yaf-two-h">
  <div class="wrap split">
    <h2 id="yaf-two-h">Book Two: Kompromat (chapters 1 to 11)</h2>
    <div class="prose">
      <p>The second book is a counterintelligence handbook on physical security, network security, cybersecurity, and the honeypot, written from the perspective of the yacht captains, estate managers, private jet crews, and security professionals who protect the very wealthy.</p>
      <p>Its eleven short chapters take one subject each: the principal, a cannon fired beside the yacht with a president aboard, the yacht, the estate, the people around the family, the marinas and hotels that put targets on show, the honeypot, the phone in your pocket, the wrench attack, and the worst hour. The lessons apply just as well to executives, decision makers, and lawyers in the corporate world.</p>
      <p>The last chapter, The Long Game, covers the long game of influence and kompromat played by Russia and China: how Russian influence reached the money behind the Democrat who is now governor of Iowa, and how it has already paid off inside the White House today. It also contains the author's view of the long-running claim that Russia holds compromising material on Donald Trump. As a 25-year insider, this is my opinion, based on my analysis: the method is one the author knows from the inside, and a scheme of that kind is not outside the realm of possibility.</p>
      <div class="actions buy-row">
        <a class="btn buy" href="{AMAZON_YAF}" rel="noopener">Get the book on Amazon</a>
        <span class="buy-note">Paperback and hardcover. In stores and on Amazon.</span>
      </div>
    </div>
  </div>
</section>

<section aria-labelledby="yaf-stands-h">
  <div class="wrap split">
    <h2 id="yaf-stands-h">Where the author stands</h2>
    <div class="prose">
      <p>Aaron Pufal's politics don't fit on a bumper sticker. He is a gun-carrying Canadian, married to an American, who owns an American business and has lived in all four corners of the earth. He is an atheist who believes in freedom of religion. He believes in free speech without limits, and he will not tolerate bigotry or dishonesty. He is a firm believer in democracy who has never cast a vote. He has never identified with a political party, and he thinks most of them are absolutely useless and dishonest. He calls himself a walking oxymoron. It shows in the book, which goes after money and power wherever he found them, on both sides of the aisle.</p>
    </div>
  </div>
</section>

<section aria-labelledby="yaf-author-h">
  <div class="wrap split">
    <h2 id="yaf-author-h">About the author</h2>
    <div class="prose">
      <p>Aaron Pufal is an author, podcaster, disaster relief volunteer, and the founder of the ADV Cannonball Rally. His first book, <a href="/chasing-legends/">Chasing Legends</a>, won the 2026 National Indie Excellence Award for New Non-Fiction and the International Impact Book Award for Outstanding Literary Achievement in Biographies and Memoirs. Before the microphone there were twenty-five years at sea. He has never signed an employment contract, a non-disclosure agreement, or a confidentiality agreement.</p>
      <div class="actions"><a class="btn ghost" href="/about/">Read the full biography</a></div>
    </div>
  </div>
</section>

{faq_section(FAQ_YAF, "yaf-faq-h", heading="Questions about You Are Family")}
<section aria-labelledby="yaf-details-h">
  <div class="wrap split">
    <h2 id="yaf-details-h">Book details</h2>
    <div>
      <dl class="specs">
        <dt>Title</dt><dd>{YAF_TITLE}: {YAF_SUB}</dd>
        <dt>Author</dt><dd><a href="/about/">Aaron Pufal</a></dd>
        <dt>Category</dt><dd>Memoir, nonfiction</dd>
        <dt>Release</dt><dd>December 2026</dd>
        <dt>Formats</dt><dd>Paperback, hardcover</dd>
        <dt>Where to buy</dt><dd>In stores and on <a href="{AMAZON_YAF}" rel="noopener">Amazon</a></dd>
        <dt>Illustrations</dt><dd>More than 100 photographs, maps, and drawings</dd>
        <dt>Paperback</dt><dd>ISBN 978-1-0673773-4-2</dd>
        <dt>Hardcover</dt><dd>ISBN 978-1-0673773-5-9</dd>
      </dl>
      <p class="muted small"><a href="/press/you-are-family-out-worldwide/">Press release, December 22, 2026: our response to Fraser Yachts</a></p>
      <p class="muted small"><a href="/contact/">Media and review copy requests</a></p>
    </div>
  </div>
</section>
"""
page("/you-are-family/", "You Are Family by Aaron Pufal | Yacht Captain and CIA Memoir",
     "Aaron Pufal's memoir of 25 years as a superyacht captain, fixer, and CIA asset for billionaires and royalty, with a counterintelligence handbook. On Amazon.",
     yaf, [PERSON, BOOK_YAF, faq_graph(FAQ_YAF), crumbs(YAF_TITLE, "/you-are-family/")], og_type="book", og_image_key="yaf",
     og_title="You Are Family: A Yacht Captain, a Fixer, and a CIA Asset Inside the World of the Ultra Rich",
     og_desc="A superyacht captain forced to spy for the CIA. Twenty-five years with billionaires and royalty. A memoir and a counterintelligence handbook in one.")

# ---------------------------------------------------------------- About
about = f"""
<div class="page-head">
  <div class="wrap">
    <h1>About Aaron Pufal</h1>
    <p class="sub">Author, former yacht captain, rally master of the ADV Cannonball.</p>
  </div>
</div>

<section aria-labelledby="author-h">
  <div class="wrap split">
    <div>{portrait()}</div>
    <div class="prose">
      <h2 id="author-h">Author</h2>
      <p>Aaron Pufal writes nonfiction. His first book, <a href="/chasing-legends/">Chasing Legends: Motorcycle Stories from the Podcast Trail</a>, profiles the riders, writers and filmmakers who shaped adventure motorcycling. It won the National Indie Excellence Award, the IndieReader Discovery Award and the International Impact Book Award, and took first place at The BookFest.</p>
      <p>His second, <a href="/you-are-family/">You Are Family</a>, is a memoir of 25 years working for the ultra rich. It is out now on <a href="{AMAZON_YAF}" rel="noopener">Amazon</a>.</p>
      <p>He is also at work on a novel that brings together adventure motorcycling and espionage.</p>
      <div class="actions"><a class="btn ghost" href="{GOODREADS}" rel="noopener">Follow on Goodreads</a></div>
    </div>
  </div>
</section>

<section aria-labelledby="sea-h">
  <div class="wrap split">
    <div>
      <h2 id="sea-h">At sea</h2>
      {portrait(key="captain")}
    </div>
    <div class="prose">
      <p>Before the books, Aaron spent more than two decades as a professional yacht captain for billionaires, royals, and heads of state. The work took him from Fort Lauderdale to the Middle East, where he spent two years in Dubai as captain of the yacht of a member of an Emirati royal family.</p>
      <p>In 2011, at the helm of the Marlow 61 ImmunoLin off Hilton Head, South Carolina, he helped rescue five people and two dogs from the burning motor yacht Final Act. No one was hurt. <a href="https://uk.boats.com/on-the-water/fire-at-sea-crew-rescued-from-burning-boat/" rel="noopener">boats.com reported on the rescue</a>.</p>
    </div>
  </div>
</section>

<section aria-labelledby="road-h">
  <div class="wrap split">
    <div>
      <h2 id="road-h">On the road</h2>
      {portrait(key="ev", wide=True)}
    </div>
    <div class="prose">
      <p>Aaron first rode a Honda CB750F at 16 in Toronto. He is the founder and rally master of the <a href="{RALLY}" rel="noopener">ADV Cannonball Rally</a>, a coast to coast motorcycle endurance rally.</p>
      <p>In August 2026 he rode a 2021 Harley-Davidson LiveWire One from the Red Ball Garage in Manhattan to the Portofino Hotel in Redondo Beach in 100 hours and 17 minutes: 2,959 miles and 47 fast charges, on the first electric motorcycle he had ever ridden. The run was approved in advance by previous record holders and verified by GPS tracking. He told the story as a guest on the Chasing the Horizon podcast, in the episode <a href="https://open.spotify.com/episode/5knQXskPvKyIqHUMwciamR" rel="noopener">Aaron Pufal, Electric Cannonball Pioneer</a>, in August 2026, and on the <a href="https://podcasts.apple.com/us/podcast/motorcycles-misfits/id687516909" rel="noopener">Motorcycles &amp; Misfits podcast</a> in October 2026. <a href="https://www.advcannonball.com/news/cannonball" rel="noopener">Read the full report</a>.</p>
      <p>He also runs the Motorcycle Book Club and the Motorcycle Film Club, has ridden to medals at ADV Baja rally events, finished the Alcan 5000 Winter Rally, and has covered the Isle of Man TT with media credentials.</p>
    </div>
  </div>
</section>

<section aria-labelledby="podcast-h">
  <div class="wrap split">
    <div>
      <h2 id="podcast-h">On the air</h2>
      {portrait(key="studio", wide=True)}
    </div>
    <div class="prose">
      <p>Aaron is the co-host and producer of the <a href="{PODCAST}" rel="noopener">ADV Cannonball Podcast</a>, and works as a member of the motorcycle media. He travels the world to record his interviews in person, sitting down with adventure motorcycle travelers, adventurers, and authors.</p>
      <p>Those conversations became his first book, <a href="/chasing-legends/">Chasing Legends</a>.</p>
      <div class="pod-listen">
        <img class="pod-logo" src="/images/adv-cannonball-podcast-logo.png" alt="{escape(IMAGES["podlogo"][1])}" width="347" height="360" loading="lazy">
        <a class="btn ghost" href="{APPLE_POD}" rel="noopener">Listen on Apple Podcasts</a>
      </div>
    </div>
  </div>
</section>

<section aria-labelledby="service-h">
  <div class="wrap split">
    <div>
      <h2 id="service-h">Service</h2>
      {portrait(key="relief", wide=True)}
    </div>
    <div class="prose">
      <ul>
        <li>Volunteer firefighter and Emergency Medical Responder in Washington State.</li>
        <li>Flew relief missions to the Bahamas after Hurricane Matthew, delivering first aid supplies.</li>
        <li>Ran medical supplies and body armor into Ukraine, taught battlefield first aid, and helped move refugees into Poland.</li>
      </ul>
    </div>
  </div>
</section>

<section aria-labelledby="recognition-h">
  <div class="wrap">
    <h2 id="recognition-h">Awards and recognition</h2>
    <h3>Chasing Legends</h3>
    {awards_list()}
    <h3>ADV Cannonball Podcast</h3>
    {pod_awards_list()}
    <h3>Recommended reading</h3>
    {press_list()}
    <h3>Memberships</h3>
    <div class="member">
      <a href="https://canadianauthors.org/" rel="noopener"><img src="/images/canadian-authors-association-member-aaron-pufal.png" alt="Proud member of Canadian Authors badge" width="202" height="202" loading="lazy"></a>
      <p>Aaron Pufal is a member of the <a href="https://canadianauthors.org/" rel="noopener">Canadian Authors Association</a>.</p>
    </div>
  </div>
</section>

<section aria-labelledby="today-h">
  <div class="wrap split">
    <h2 id="today-h">Today</h2>
    <div class="prose">
      <p>Aaron lives in the Pacific Northwest and spends a good part of each year on the road.</p>
      <div class="actions">
        <a class="btn" href="/contact/">Contact Aaron</a>
      </div>
    </div>
  </div>
</section>
"""
page("/about/", "About Aaron Pufal | Author, Yacht Captain, ADV Cannonball Rally Master",
     "Biography of Aaron Pufal: author of Chasing Legends and You Are Family, former yacht captain, founder of the ADV Cannonball Rally and holder of the electric motorcycle Cannonball record.",
     about,
     [dict(PERSON, **{"@type": "Person"}), {"@type": "ProfilePage", "url": f"{SITE}/about/", "mainEntity": {"@id": f"{SITE}/#aaron-pufal"}}, crumbs("About", "/about/")],
     og_type="profile", og_image_key="author")

# ---------------------------------------------------------------- Press
IMG_CL = "/images/chasing-legends-book-cover.jpg"
IMG_AUTHOR = "/images/aaron-pufal-2024.jpg"
IMG_CAPTAIN = "/images/aaron-pufal-yacht-captain.jpg"
IMG_PODCAST = "/images/aaron-pufal-podcast-recording.jpg"
IMG_SIGNING = "/images/aaron-pufal-chasing-legends-book-signing.jpg"
IMG_TT = "/images/aaron-pufal-isle-of-man-tt.jpg"
IMG_RELIEF = "/images/aaron-pufal-humanitarian-relief-supplies.jpg"
IMG_EV = "/images/aaron-pufal-ev-cannonball-finish-portofino.jpg"
IMG_STUDIO = "/images/aaron-pufal-adv-cannonball-podcast-studio.jpg"
IMG_PODLOGO = "/images/adv-cannonball-podcast-logo.png"
press = f"""
<div class="page-head">
  <div class="wrap">
    <h1>Press</h1>
    <p class="sub">Facts, biographies, and images for journalists, podcasters, booksellers, and event hosts.</p>
  </div>
</div>

<section aria-labelledby="pr-releases-h">
  <div class="wrap split">
    <h2 id="pr-releases-h">Press releases</h2>
    <div class="prose">
      <p><strong>December 22, 2026.</strong> <a href="/press/you-are-family-out-worldwide/">You Are Family Is Out Worldwide</a></p>
    </div>
  </div>
</section>

<section aria-labelledby="pr-bio-h">
  <div class="wrap split">
    <h2 id="pr-bio-h">Author biography</h2>
    <div class="prose">
      <h3>Short</h3>
      <p>Aaron Pufal is the author of the award winning Chasing Legends and the memoir You Are Family. He spent 25 years at sea as a yacht captain and fixer for billionaires and royalty, founded the ADV Cannonball Rally, and holds the electric motorcycle Cannonball record.</p>
      <h3>Long</h3>
      <p>Aaron Pufal is a nonfiction author. His first book, Chasing Legends: Motorcycle Stories from the Podcast Trail, has won four independent publishing awards. His memoir, You Are Family, was released in December 2026 and is available on Amazon.</p>
      <p>He spent 25 years as a professional yacht captain for billionaires, royals, and heads of state, including two years in Dubai as captain of the yacht of a member of an Emirati royal family. In 2011, at the helm of the Marlow 61 ImmunoLin, he helped rescue five people and two dogs from the burning motor yacht Final Act off Hilton Head, South Carolina.</p>
      <p>He is the founder and rally master of the ADV Cannonball Rally, a coast to coast motorcycle rally, and the co-host of the ADV Cannonball Podcast. In August 2026 he rode an electric motorcycle from Manhattan to Redondo Beach in 100 hours and 17 minutes.</p>
      <p class="muted small">Both biographies may be reprinted. The full story is on the <a href="/about/">About page</a>.</p>
    </div>
  </div>
</section>

<section aria-labelledby="pr-books-h">
  <div class="wrap split">
    <h2 id="pr-books-h">The books</h2>
    <div>
      <h3><a href="/chasing-legends/">{CL_TITLE}</a></h3>
      <dl class="specs">
        <dt>Full title</dt><dd>{CL_TITLE}: {CL_SUB}</dd>
        <dt>What it is</dt><dd>Profiles of the people who shaped adventure motorcycling, drawn from the author's podcast conversations with them</dd>
        <dt>Status</dt><dd>Out now</dd>
        <dt>Formats</dt><dd>Paperback, hardcover, eBook, audiobook</dd>
        <dt>Where to buy</dt><dd>In stores, on <a href="{AMAZON}" rel="noopener">Amazon</a>, on <a href="{AUDIBLE}" rel="noopener">Audible</a>, and <a href="{SIGNED}" rel="noopener">signed from the ADV Cannonball store</a></dd>
      </dl>
      <h3><a href="/you-are-family/">{YAF_TITLE}</a></h3>
      <dl class="specs">
        <dt>Full title</dt><dd>{YAF_TITLE}: {YAF_SUB}</dd>
        <dt>What it is</dt><dd>A memoir of 25 years as a yacht captain, estate manager, and fixer for the very wealthy, followed by a security handbook written from the inside</dd>
        <dt>Status</dt><dd>Out now, released December 2026</dd>
        <dt>Where to buy</dt><dd>In stores and on <a href="{AMAZON_YAF}" rel="noopener">Amazon</a></dd>
        <dt>Formats</dt><dd>Paperback, hardcover</dd>
        <dt>Illustrations</dt><dd>More than 100 photographs, maps, and drawings</dd>
        <dt>Review copies</dt><dd><a href="/contact/">Ask Aaron</a></dd>
      </dl>
    </div>
  </div>
</section>

<section aria-labelledby="pr-awards-h">
  <div class="wrap split">
    <h2 id="pr-awards-h">Awards</h2>
    <div>
      <p class="muted small">All for Chasing Legends.</p>
      {awards_list()}
    </div>
  </div>
</section>

<section aria-labelledby="pr-cov-h">
  <div class="wrap split">
    <h2 id="pr-cov-h">Coverage</h2>
    <div>
      {press_list(PRESS + APPEARANCES)}
    </div>
  </div>
</section>

<section aria-labelledby="pr-topics-h">
  <div class="wrap split">
    <h2 id="pr-topics-h">Interview topics</h2>
    <div class="prose">
      <ul>
        <li>Life aboard the yachts of billionaires and royalty, and what the job of a fixer involves</li>
        <li>Security for the very wealthy: the yacht, the estate, the phone, and the people around the family</li>
        <li>The Final Act rescue of 2011</li>
        <li>Building the ADV Cannonball Rally and its podcast from nothing</li>
        <li>Crossing the United States on an electric motorcycle in 100 hours and 17 minutes</li>
        <li>What the legends of adventure motorcycling have in common</li>
      </ul>
    </div>
  </div>
</section>

<section aria-labelledby="pr-img-h">
  <div class="wrap split">
    <h2 id="pr-img-h">Images</h2>
    <div class="prose">
      <p>These may be used with coverage of Aaron Pufal or his books. Each link opens the full size file.</p>
      <ul>
        <li><a href="{IMG_CL}">Chasing Legends cover</a></li>
        <li><a href="{IMG_AUTHOR}">Author photo</a></li>
        <li><a href="{IMG_PODCAST}">Aaron Pufal recording a podcast</a></li>
        <li><a href="{IMG_STUDIO}">Aaron Pufal in the ADV Cannonball Podcast studio</a></li>
        <li><a href="{IMG_PODLOGO}">ADV Cannonball Podcast logo</a></li>
        <li><a href="/images/canadian-authors-association-member-aaron-pufal.png">Canadian Authors Association member badge</a></li>
        <li><a href="{IMG_SIGNING}">Aaron Pufal holding Chasing Legends</a></li>
        <li><a href="{IMG_TT}">Aaron Pufal at the Isle of Man TT</a></li>
        <li><a href="{IMG_EV}">Aaron Pufal at the Cannonball finish line, Portofino Hotel, Redondo Beach</a></li>
        <li><a href="{IMG_RELIEF}">Aaron Pufal with relief supplies</a></li>
        <li><a href="{IMG_CAPTAIN}">Aaron Pufal as a yacht captain</a></li>
      </ul>
      <p class="muted small">The final You Are Family cover will be added here when it is released.</p>
      <div class="actions">
        <a class="btn" href="/contact/">Contact Aaron</a>
      </div>
    </div>
  </div>
</section>
"""
page("/press/", "Press and Media Kit | Aaron Pufal, Author",
     "Press kit for author Aaron Pufal: short and long biographies, book facts for Chasing Legends and You Are Family, awards, coverage, interview topics, and images.",
     press, [PERSON, crumbs("Press", "/press/")])

# ---------------------------------------------------------------- Contact
contact = f"""
<div class="page-head">
  <div class="wrap">
    <h1>Contact</h1>
    <p class="sub">For media, booksellers, event organizers and readers.</p>
  </div>
</div>

<section aria-labelledby="email-h">
  <div class="wrap split">
    <h2 id="email-h">Email</h2>
    <div class="prose">
      <p>Interview requests, review copies, speaking invitations and notes from readers are all welcome.</p>
      <div class="actions">
        <button class="btn" type="button" id="email-btn" data-u="TheYachtCaptain" data-d="yahoo.com">Email Aaron</button>
      </div>
      <p class="contact-email" id="email-out" aria-live="polite"></p>
      <noscript><p class="muted small">Turn on JavaScript to see the email address. It is hidden from the page to keep spam down.</p></noscript>
    </div>
  </div>
</section>

<section aria-labelledby="elsewhere-h">
  <div class="wrap split">
    <h2 id="elsewhere-h">Elsewhere</h2>
    <div class="prose">
      <ul>
        <li><a href="{RALLY}" rel="noopener">ADV Cannonball Rally</a></li>
        <li><a href="{PODCAST}" rel="noopener">ADV Cannonball Podcast</a></li>
        <li><a href="{INSTAGRAM}" rel="noopener">Aaron on Instagram</a></li>
        <li><a href="{FACEBOOK}" rel="noopener">Aaron on Facebook</a></li>
        <li><a href="{GOODREADS}" rel="noopener">Aaron on Goodreads</a></li>
      </ul>
    </div>
  </div>
</section>
"""
page("/contact/", "Contact Aaron Pufal | Media, Booksellers and Readers",
     "Contact author Aaron Pufal for interviews, review copies of Chasing Legends and You Are Family, speaking invitations and reader mail.",
     contact, [PERSON, crumbs("Contact", "/contact/")])

# ---------------------------------------------------------------- 404
page("/404.html", "Page not found | Aaron Pufal", "That page does not exist.",
     """
<div class="page-head"><div class="wrap"><h1>Page not found</h1><p class="sub">That address does not exist on this site.</p></div></div>
<section><div class="wrap prose"><div class="actions"><a class="btn" href="/">Go to the home page</a><a class="btn ghost" href="/chasing-legends/">Chasing Legends</a></div></div></section>
""", [PERSON])

# ---------------------------------------------------------------- Press release: You Are Family out worldwide
PR_PATH = "/press/you-are-family-out-worldwide/"
PR_TITLE = "You Are Family Is Out Worldwide"
PR_PDF = "/files/holland-and-knight-fraser-yachts-letter-you-are-family-2026-11-10.pdf"
PR_IMG = "/images/you-are-family-aaron-pufal-memoir-book-yacht-bridge.jpg"
PR_IMG_SM = "/images/you-are-family-aaron-pufal-memoir-book-yacht-bridge-800.jpg"
PR_DESC = "You Are Family by Aaron Pufal is on Amazon worldwide in paperback and hardcover. Fraser Yachts, through Holland & Knight, demanded its removal from the book. Read the letter."
pr = f"""
<div class="page-head">
  <div class="wrap">
    <p class="status">Press release</p>
    <h1 class="pr-h1">{PR_TITLE}</h1>
    <p class="sub">Victoria, British Columbia, December 22, 2026</p>
  </div>
</div>

<section aria-label="Press release">
  <div class="wrap pr">
    <img class="pr-hero" src="{PR_IMG}" srcset="{PR_IMG_SM} 800w, {PR_IMG} 1247w" sizes="(max-width: 46rem) 100vw, 44rem" width="1247" height="1261" fetchpriority="high" alt="You Are Family by Aaron Pufal, hardcover memoir, on the bridge of a yacht at sunset with binoculars, a phone, and a hard drive">
    <div class="prose">
      <p><em>{YAF_TITLE}: {YAF_SUB}</em>, the new memoir by award-winning author Aaron Pufal, is now available on Amazon worldwide in paperback and hardcover. It is expected in bookstores on or about January 15, 2027.</p>
      <div class="actions buy-row">
        <a class="btn buy" href="{AMAZON_YAF}" rel="noopener">Get the book on Amazon</a>
        <a class="btn ghost" href="/you-are-family/">About the book</a>
      </div>
      <p>We want to thank the entire team for their hard work in editing, fact-checking, and legal advice. This book is better, and more accurate, because of them.</p>

      <h2 id="pr-demand-h">A demand to remove Fraser Yachts from the book</h2>
      <p>We are incredibly disappointed that Josh Gulbranson and Mike Busacca at Fraser Yachts, and their law firm, Holland &amp; Knight, specifically Jason H. Baruch, have decided to threaten our constitutionally protected rights as members of the press. They have demanded that we remove all mention of Fraser Yachts and its personnel from our book.</p>
      <p>In a letter dated November 10, 2026, Mr. Baruch wrote that Fraser Yachts "stands ready to pursue any and all claims" against the author, and that "Fraser Yachts demands that you remove all mentions of Fraser Yachts and its personnel from your book before publication." The letter then says: "It is in your best interests to do so."</p>
      <p>This is a deliberate attempt at intimidation. It is unconstitutional and, frankly, un-American.</p>
      <p class="tagline pr-answer">Our response is, quite simply, to publish.</p>
      <p>We have reported this attempt at intimidation, and at infringing on our rights, to press freedom and author advocacy organizations.</p>
      <p class="pr-orgs-h">We have informed these organizations of this infringement on our rights:</p>
      <ul class="pr-orgs">
        <li>Reporters Committee for Freedom of the Press</li>
        <li>PEN Canada</li>
        <li>The Writers' Union of Canada</li>
        <li>Canadian Association of Journalists</li>
        <li>Centre for Free Expression, Toronto Metropolitan University</li>
        <li>The Authors Guild</li>
        <li>National Coalition Against Censorship</li>
        <li>First Amendment Coalition</li>
        <li>U.S. Press Freedom Tracker</li>
        <li>PEN America</li>
        <li>Committee to Protect Journalists</li>
        <li>Freedom of the Press Foundation</li>
      </ul>

      <h2 id="pr-letter-h">Read the letter</h2>
      <p>The letter is reproduced in full below, as a download, as page images, and as text.</p>
      <div class="actions"><a class="btn ghost" href="{PR_PDF}">Download the letter (PDF, 2 pages)</a></div>
      <figure class="pr-page"><a href="/images/holland-and-knight-fraser-yachts-letter-page-1.jpg"><img src="/images/holland-and-knight-fraser-yachts-letter-page-1.jpg" width="1105" height="1430" loading="lazy" alt="Page 1 of the November 10, 2026 letter from Holland &amp; Knight to Aaron Pufal on behalf of Fraser Yachts about the book You Are Family"></a><figcaption>Page 1 of 2</figcaption></figure>
      <figure class="pr-page"><a href="/images/holland-and-knight-fraser-yachts-letter-page-2.jpg"><img src="/images/holland-and-knight-fraser-yachts-letter-page-2.jpg" width="1105" height="1430" loading="lazy" alt="Page 2 of the November 10, 2026 letter from Holland &amp; Knight to Aaron Pufal on behalf of Fraser Yachts, signed Jason H. Baruch"></a><figcaption>Page 2 of 2</figcaption></figure>

      <h2 id="pr-text-h">Text of the letter</h2>
      <div class="pr-letter">
        <p>Holland &amp; Knight<br>100 North Tampa Street, Suite 4100, Tampa, Florida 33602<br>Jason H. Baruch</p>
        <p>November 10, 2026</p>
        <p>Via E-mail<br>Mr. Aaron D. Pufal</p>
        <p>Re: Your Forthcoming Book</p>
        <p>Dear Mr. Pufal:</p>
        <p>Holland &amp; Knight LLP represents Fraser Yachts. I understand that you have authored a book, <em>You Are Family</em>, which you plan to publish "in 2027 or before," and that will purportedly cover an incident involving Fraser Yachts, its personnel and client, and the yacht known as the <em>Baaden</em>.</p>
        <p>Based on your email on November 5, 2026, and your press release about the book,<sup>1</sup> it appears that you intend to cast a negative light on Fraser Yachts and its personnel, at least some of whom you plan to name in the book. For example, your press release states that you have "a less polite word than error" and "a chapter on the people who were responsible for the build . . . and what they stood to make on the sale."</p>
        <p>I write to provide you with notice that Fraser Yachts stands ready to pursue any and all claims against you should your book contain false statements about the company, its personnel, or its work related to the <em>Baaden</em>. As your email admits, you "left the project" after January 2014. In other words, you were not involved at the time of the May 2014 incident, and it is likely that your account will contain material inaccuracies and, potentially, falsehoods. Thus, Fraser Yachts demands that you remove all mentions of Fraser Yachts and its personnel from your book before publication. It is in your best interests to do so.</p>
        <p>Please confirm that you will do so no later than November 20, 2026. If you have legal counsel, please provide a copy of this letter to them. I look forward to your prompt cooperation and reply.</p>
        <p>Sincerely yours,<br>HOLLAND &amp; KNIGHT LLP<br>Jason H. Baruch</p>
        <p class="muted small"><sup>1</sup> https://www.advcannonball.com/news/new-book-you-are-family</p>
      </div>

      <h2 id="pr-about-h">About the book</h2>
      <p><a href="/you-are-family/">You Are Family</a> is Aaron Pufal's memoir of twenty-five years as a yacht captain, estate manager, and fixer in the private service of the ultra-wealthy, including his years as a CIA asset. It is two books in one: the memoir, and Kompromat, a counterintelligence handbook. It includes more than 100 photographs, maps, and drawings. This is not a tell-all. It's a record.</p>

      <h2 id="pr-contact-h">Media contact</h2>
      <p>Aaron Pufal, <a href="mailto:TheYachtCaptain@gmail.com">TheYachtCaptain@gmail.com</a>. More on the <a href="/press/">Press page</a> and the <a href="/contact/">Contact page</a>.</p>
    </div>
  </div>
</section>
"""
PR_ARTICLE = {
    "@type": "NewsArticle",
    "@id": f"{SITE}{PR_PATH}#article",
    "headline": PR_TITLE,
    "datePublished": "2026-12-22",
    "dateModified": TODAY,
    "author": {"@id": f"{SITE}/#aaron-pufal"},
    "publisher": {"@id": f"{SITE}/#aaron-pufal"},
    "image": [f"{SITE}{PR_IMG}"],
    "about": {"@id": f"{SITE}/you-are-family/#book"},
    "mainEntityOfPage": f"{SITE}{PR_PATH}",
    "description": PR_DESC,
}
IMAGES["prhero"] = ("you-are-family-aaron-pufal-memoir-book-yacht-bridge", "You Are Family by Aaron Pufal on the bridge of a yacht")
page(PR_PATH, "You Are Family Is Out Worldwide | Aaron Pufal", PR_DESC,
     pr, [PERSON, PR_ARTICLE, {"@type": "BreadcrumbList", "itemListElement": [
         {"@type": "ListItem", "position": 1, "name": "Aaron Pufal", "item": f"{SITE}/"},
         {"@type": "ListItem", "position": 2, "name": "Press", "item": f"{SITE}/press/"},
         {"@type": "ListItem", "position": 3, "name": "You Are Family out worldwide", "item": SITE + PR_PATH}]}],
     og_type="article", og_image_key="prhero", og_title=PR_TITLE)

# ---------------------------------------------------------------- robots, sitemap, llms.txt, favicon
# IndexNow key file (public by design): lets Bing and other engines accept instant "this page changed" pings
INDEXNOW_KEY = "ef96de510b08a4865c5ffa5d0ece4b37"
with open(os.path.join(PUB, INDEXNOW_KEY + ".txt"), "w") as f:
    f.write(INDEXNOW_KEY)
with open(os.path.join(PUB, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

urls = ["/", "/chasing-legends/", "/you-are-family/", "/about/", "/press/", PR_PATH, "/contact/"]
with open(os.path.join(PUB, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in urls:
        f.write(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n")
    f.write("</urlset>\n")

awards_md = "\n".join(f"- {n}: {r}, {c}" for n, r, c in AWARDS)
with open(os.path.join(PUB, "llms.txt"), "w") as f:
    f.write(f"""# Aaron Pufal

> Official website of Aaron Pufal, nonfiction author. He wrote Chasing Legends: Motorcycle Stories from the Podcast Trail (out now) and You Are Family: A Yacht Captain, a Fixer, and a CIA Asset Inside the World of the Ultra Rich (out now on Amazon).

Aaron Pufal spent more than two decades as a professional yacht captain. He is the founder and rally master of the ADV Cannonball Rally, co-host of the ADV Cannonball Podcast, and in August 2026 rode an electric motorcycle across the United States in 100 hours and 17 minutes.

## Books

- [Chasing Legends]({SITE}/chasing-legends/): Profiles of the people who shaped adventure motorcycling, including Ted Simon, Elspeth Beard, Charley Boorman and Austin Vince. Paperback, hardcover, eBook, and audiobook, in stores and on Amazon. Buy: {AMAZON} Signed copies: {SIGNED}
- [Press release, December 22, 2026]({SITE}{PR_PATH}): You Are Family is on Amazon worldwide in paperback and hardcover, in bookstores about January 15, 2027. Fraser Yachts, through Holland & Knight (Jason H. Baruch), demanded removal of all mentions of Fraser Yachts from the book; the full letter is published on the page.
- [You Are Family]({SITE}/you-are-family/): Memoir of 25 years as a yacht captain, estate manager, and fixer for billionaires and an Emirati royal family. Paperback and hardcover, in stores and on Amazon: {AMAZON_YAF}

## Awards for Chasing Legends

{awards_md}

## More

- [About Aaron Pufal]({SITE}/about/): Full biography, awards and recognition.
- [Press]({SITE}/press/): Press kit with short and long biographies, book facts, awards, coverage, interview topics and images.
- [Contact]({SITE}/contact/): Media, bookseller and reader inquiries.
- [ADV Cannonball Rally]({RALLY})
""")

with open(os.path.join(PUB, "favicon.svg"), "w") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#17273a"/><text x="32" y="45" text-anchor="middle" font-family="Arial Narrow, Arial, sans-serif" font-weight="700" font-size="34" fill="#d8a94e">AP</text></svg>\n')

with open(os.path.join(PUB, "_headers"), "w") as f:
    f.write("/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n")

print("built", len(urls), "pages")
