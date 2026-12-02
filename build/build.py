#!/usr/bin/env python3
"""Hickory Springs Farm — static site generator (MWDS 3.0).
All business facts live in this file so every page stays consistent.
Sources: hickoryspringsfarm.com (Dec 2, 2026), HSF Rate Letter 6.25 PDF,
Boarding Enrollment forms (Dogs 2026-08-11, Cats 2025-10-28), Google Business Profile (Dec 2, 2026).
"""
import json, os, shutil, html, sys
from datetime import date

OUT = sys.argv[1] if len(sys.argv) > 1 else "site-out"
HERE = os.path.dirname(os.path.abspath(__file__))  # build/ folder holds site.css, site.js, scene.svg
BASE = "https://hickoryspringsfarm.com/"   # production domain for canonical/sitemap
TODAY = "2026-12-02"
E = html.escape

B = dict(
    name="Hickory Springs Farm Kennel",
    phone="610-933-9584", tel="+16109339584", fax="610-935-1098",
    email="info@hickoryspringsfarm.com",
    street="1095 Pike Springs Rd", city="Phoenixville", region="PA", zip="19460",
    lat=40.114584, lng=-75.5876284,
    gmaps="https://maps.google.com/?cid=9989804213744911316",
    gdir="https://www.google.com/maps/dir/?api=1&destination=Hickory+Springs+Farm+Kennel+1095+Pike+Springs+Rd+Phoenixville+PA+19460",
    gembed="https://www.google.com/maps?q=Hickory+Springs+Farm+Kennel,+1095+Pike+Springs+Rd,+Phoenixville,+PA+19460&output=embed",
    fb="https://www.facebook.com/hickoryspringsfarmkennel",
    fbrev="https://www.facebook.com/hickoryspringsfarmkennel/reviews",
    ig="https://instagram.com/hsfpets",
    rating="4.6", reviews=137, dist=[(5,110),(4,15),(3,3),(2,3),(1,6)],
    rates_pdf="https://hickoryspringsfarm.com/wp-content/uploads/2025/06/HSF-Rate-Increase-Letter-6.25_pg1.pdf",
    enroll_dog="https://hickoryspringsfarm.com/wp-content/uploads/2026/08/Boarding-Enrollment-Dogs-20260811.pdf",
    enroll_cat="https://hickoryspringsfarm.com/wp-content/uploads/2025/10/Boarding-Enrollment-Cats-20251028.pdf",
)
WP = "https://hickoryspringsfarm.com/wp-content/uploads/"
IMG = dict(
    cot=(WP+"2015/02/11006399_933712773328434_1060939491749050783_n.jpg", "Dog lying on a raised training cot on the lawn beside its handler", "Training on the lawn"),
    farm=(WP+"2015/02/HSF-Farm-3-300x225.jpg", "Lawn and shade trees on the farm grounds", "The farm grounds"),
    runs=(WP+"2015/02/b-out.jpg", "Covered walkway alongside the outdoor sections of the kennel runs", "Outdoor kennel runs"),
    pool=(WP+"2015/02/10310523_784157814950598_6759434811741543941_n-300x262.jpg", "Dog playing with an orange ball in a splash pool at daycare", "Daycare splash pool"),
    groom=(WP+"2015/02/photo-11-300x283.jpg", "Freshly groomed doodle with a red bandana on the grooming table", "Fresh from the groomer"),
    cat=(WP+"2018/03/2017-02-Cat-Grooming-Pics-3-1024x682.jpg", "Tabby cat wrapped in a towel after a bath", "Cat grooming"),
    della=("img/staff-della.webp", "Della Frazier, Operations Manager", "Della Frazier"),
    gordon=("img/staff-gordon.webp", "Gordon Yeo, Certified Professional Dog Trainer", "Gordon Yeo"),
    amy=("img/staff-amy.webp", "Amy Guldin, Certified Groomer", "Amy Guldin"),
)
FB = "img/fb/"   # photos from the farm's Facebook page (posted Sep-Dec 2026), resized to 1600px + 800px
FBP = [
 ("sign","The Hickory Springs Kennel sign decorated with fall mums, pumpkins and corn stalks","Welcome to the farm"),
 ("golden","Smiling golden retriever, close up","Happy guest"),
 ("pack1","Group of dogs playing together in the indoor daycare area","Daycare playgroup"),
 ("rainbow","Rainbow over the kennel buildings and fall trees","Rainbow over the kennel"),
 ("cuddle","Dog rolling over for a belly rub","Cuddle time"),
 ("doodle","Doodle with its tongue out, close up","Fresh and fluffy"),
 ("walk","Shepherd mix on a leash walk across the farm lawn","Farm walk"),
 ("labs","Chocolate and black Labradors looking up at the camera","Boarding buddies"),
 ("sunrise","Sunrise through fog over the kennel grounds and flagpole","Morning on the farm"),
 ("husky","Husky and golden retriever side by side at daycare","Daycare friends"),
 ("pool","Doodles playing in a splash pool at daycare","Splash pool"),
 ("lawn","White dog on the lawn under a blue sky with fall trees","Lawn time"),
 ("pack2","Daycare dogs gathered around the camera indoors","Daycare crew"),
 ("senior","Gray-muzzled senior dog licking its nose","Senior guest"),
 ("shepherd","German shepherd relaxing indoors","Relaxing indoors"),
 ("playroom","Two dogs resting in the indoor play area","Play area"),
 ("sunset","Orange sunset over the farm fields and tree line","Sunset over the fields"),
 ("mums","Fall welcome display with a paw-print sign, mums and a pumpkin","Fall at the front door"),
 ("thanks","Staff member in camouflage holding a white fluffy dog, with the words Thank you veterans","Thank you, veterans"),
]
IGREEL = "https://www.instagram.com/reel/Df4xByUzYhx/"
FBP2 = [  # older posts from the farm's Facebook photo archive
 ("springsign","Roadside sign reading Hickory Springs Farm Kennel, Boarding and Grooming, Day Care and Training, with a large tree behind","Our roadside sign","farm"),
 ("kennelbldg","Main kennel barn with the office entrance and flower boxes","Main kennel barn","farm"),
 ("barn","Kennel office entrance with barn-wood siding, the red Hickory Springs Farm Kennel sign and a flower planter","Office entrance","farm"),
 ("office","Inside the kennel office: reception counter with a gated entry","Front desk","farm"),
 ("grounds","Kennel barn, dome building and parking lot under a cloudy sky","The grounds","farm"),
 ("dome","White dome building with red shutters on the kennel grounds","The dome building","farm"),
 ("snowfarm","Kennel barn and dome building with bare winter trees","Winter on the farm","farm"),
 ("snowbarn","Kennel barn covered in fresh snow","Snow day","farm"),
 ("maple","Red maple and a big shade tree on the farm lawn in fall","Fall colors","farm"),
 ("field","Handler walking two white dogs across the big lawn under tall trees","Walk on the lawn","farm"),
 ("doodlewalk","Goldendoodle walking through the indoor play area past climbing equipment","Indoor play area","daycare"),
 ("slide","Puppy standing at the top of a play-structure slide","Daycare play structure","daycare"),
 ("playhouse","Dog peeking out of a playhouse door","Playhouse peek","daycare"),
 ("cavapoo","Fluffy cavapoo sitting on a play structure","Daycare climber","daycare"),
 ("toys","Senior dachshund surrounded by plush toys","Toy time","daycare"),
 ("blacklab","Black Labrador standing in a splash pool with a golden retriever lying in the water behind","Pool party","daycare"),
 ("tub","Golden retriever standing in a stainless steel grooming tub","Bath time","grooming"),
 ("groomtable","Doodle on the grooming table, waiting for a trim","Grooming room","grooming"),
 ("playhouse2","Large dark dog lying inside a blue-roofed playhouse on the lawn","Outdoor playhouse","guests"),
 ("hotdog","Dachshund in a hot dog costume","Costume day","guests"),
 ("golden2","Golden retriever looking up at the sky","Sky gazer","guests"),
 ("ball","Boxer lying on the grass with a red ball","Ball break","guests"),
 ("collie","Rough collie lying on the grass with an orange ball","Lawn lounging","guests"),
 ("goldens","Two golden retrievers sitting side by side","Golden pair","guests"),
 ("puppy","Senior golden retriever smiling up at the camera","Happy senior","guests"),
 ("husky2","Blue-eyed husky sitting on a mat","Blue eyes","guests"),
 ("goldengrass","Golden retriever grinning on the grass","All smiles","guests"),
 ("snowgolden","Golden retriever smiling in the snow","First snow","guests"),
 ("snowdog2","Gray-muzzled black dog standing in the snow","Snow walk","guests"),
]
TEAM = [  # staff photos from the farm's Facebook page (original files, saved Dec 2, 2026); 4th field = extra figure class
 ("team-dogwood-parade","Hickory Springs Farm staff in matching red shirts with dogs at the Phoenixville Dogwood Parade","Dogwood Parade crew",""),
 ("team-holiday-party","Hickory Springs Farm staff gathered together at the holiday party","Holiday party",""),
 ("team-groomer-amy","Groomer Amy smiling behind a freshly groomed golden retriever","Amy, groomer",""),
 ("team-groomer-annel","Groomer Annel holding a pizza with a pepperoni 40 for her birthday","Annel, groomer",""),
 ("team-trainer-jessie","Trainer Jessie kneeling beside a Rottweiler","Jessie, trainer","fit"),
 ("team-training-marissa-linda-dahlia","Two members of the training team with a German shepherd on a training cot","Training team: Marissa & Linda","fit"),
 ("team-dwan-mitchell","Welcome card for new team member DWan Mitchell","Welcome, DWan","fit"),
 ("team-new-hires-mikayla-connie-becca","Welcome card for new team members Mikayla, Connie and Becca","Welcome, Mikayla, Connie & Becca",""),
]
TEAMCLS = {k:c for k,_,_,c in TEAM}
for k,alt,lab,_ in TEAM: IMG[k]=(FB+k+".jpg",alt,lab)
for k,alt,lab in FBP: IMG[k]=(FB+k+".jpg",alt,lab)
for k,alt,lab,_ in FBP2: IMG[k]=(FB+k+".jpg",alt,lab)
GROUP = {k:"guests" for k,_,_ in FBP}
GROUP.update({"sign":"farm","rainbow":"farm","sunrise":"farm","sunset":"farm","lawn":"farm","mums":"farm","pack1":"daycare","pack2":"daycare","husky":"daycare","pool":"daycare","playroom":"daycare","doodle":"grooming"})
GROUP.update({k:g for k,_,_,g in FBP2})
GROUP.update({k:"team" for k,_,_,_ in TEAM})

def fig(key, cls="", cap=False, eager=False):
    src, alt, label = IMG[key]
    c = f"<figcaption>{E(label)}</figcaption>" if cap else ""
    has800 = src.startswith(FB) and os.path.exists(os.path.join(HERE, "..", src[:-4]+"-800.jpg"))
    ss = f' srcset="{src[:-4]}-800.jpg 800w, {src} 1600w" sizes="(max-width:620px) 100vw, (max-width:980px) 50vw, 33vw"' if has800 else ""
    cls = (cls+" "+TEAMCLS.get(key,"")).strip()
    ld = "eager" if eager else "lazy"
    return f'<figure class="ph {cls}" data-label="{E(label)}"><img src="{src}"{ss} alt="{E(alt)}" loading="{ld}" decoding="async" referrerpolicy="no-referrer">{c}</figure>'

# ---------- Google reviews (copied from the Google Business Profile on 2026-12-02; excerpts marked …) ----------
R = dict(
 moleski=("Kelly Moleski",5,"about a year ago","We have been boarding our dogs here for a few years now… The staff at Hickory Springs is the best… One of the more affordable kennels in the area. We know when we drop our dogs off they are well cared for and loved."),
 cary=("Roz Cary",5,"about 2 years ago","Best decision ever to move to Hickory Springs Farm over 20 years ago… The groomer, Amy, exceptional… Della has always been a treasure to my family… Now they are taking care of my daughter's dogs: the exact same treatment."),
 purdy=("Jillian Purdy",5,"4 months ago","Hickory Springs Farms were compassionate and kind when I reached out with an odd request, and were willing to discuss other options with me."),
 nkelly=("Nicole Kelly",5,"about 2 years ago","We just picked up our German Shepherd, Odin, after a week-long stay… he is a very anxious dog… he ate, took his meds, played and got along well with the staff. We also received an update mid-week from his trainer, Gordon."),
 kowzun=("Joe Kowzun",5,"about a year ago","Della helped me get organized with all the paperwork (licensing, vaccines, etc.) when registering him for daycare after adopting him… Staff gives me good feedback on how he does throughout the day."),
 toy=("Julie Toy",5,"about 2 years ago","My dog has changed dramatically in the most positive way since coming here. The staff is amazing, kind and so knowledgeable. I recommend anyone looking for doggy daycare to give them a shot."),
 jasonb=("Jason B",5,"about 2 years ago","Been taking our dog for grooming to this place for years. The staff really enjoy being with the dogs and do a great job — flexible to whatever you need."),
 zern=("Nicholas Zernhelt",5,"4 years ago","The haircut is the best he's ever had… When picking him up, the groomer had me take a good look at the haircut and make sure everything was good… The cost of the full grooming was much less than I was expecting."),
 sansone=("Ron Sansone",5,"8 years ago","We sent our 4-year-old retriever mix and 1-year-old yellow lab to the 2-week Boarding School program… our trainer Gordon was extremely attentive, making house calls and follow-up visits… Now, walking the dogs is a treat with no pulling involved."),
 gonzalez=("Greg Gonzalez",5,"4 years ago","My dog does NOT like getting her nails done… you can see the amount of care they put in to make sure she was calm and still do a good job on her nails… It was reasonably priced."),
 lawson=("Kari Lawson",5,"4 years ago","Our dog is always safe here. At home he is pretty reactive and he gets anxious outside, but we never have a problem dropping him off. I recommend this facility for boarding!"),
 gariti=("Katherine Gariti",5,"7 years ago","We have taken three previous dogs and our current German Shepherd to Hickory Springs Farm Kennel over the past 25 years… When we have had special requests for their care, they have gladly accommodated our needs."),
)
def rev(k):
    n, s, when, t = R[k]
    return (f'<figure class="rev"><div class="st" aria-label="{s} out of 5 stars">{"★"*s}</div>'
            f'<blockquote><p>{E(t)}</p></blockquote>'
            f'<figcaption><b>{E(n)}</b> · Google review · {E(when)}</figcaption></figure>')

# ---------- Pricing data (HSF Rate Letter 6.25; confirmed current Dec 2026) ----------
PEAK = "May 15 – Sep 15, Nov 22 – Dec 2, and Dec 20 – Jan 2"
BOARD = [("Dogs","$60","$55"),("Cats","$35","$32")]
ACT = [("Exercise","Leash walk, or free roam in a fenced yard while the run is cleaned"),("Cuddle Time","One-on-one time with a handler"),("Group Playtime","Supervised free time in a fenced area (temperament test required)"),("Yard Time","Off-leash play in the secure play yard, supervised by a handler (boarding guests only, weather permitting)")]
TREATS = [("Frozen peanut-butter Kong","$5"),("Frozen ice-cream cup","$5"),("Biscuits 'n Gravy","$5"),("Catnip with toy (cats)","$3"),("Churu, chicken or tuna (cats)","$3")]
EXTRA = [("Medications","$3 / day"),("Injections (non-insulin)","$5 / day"),("Meals from home (dogs, unless pre-bagged by meal)","$2 / day"),("Vet transportation","$50"),("Delivery service","$50 + $2 / mile")]
DAY = [("Half day (up to 5 hours)","$20","$20","—"),("Full day","$34","$34","—"),("5-day pass","$31","$155","$15"),("10-day pass","$29","$290","$50"),("20-day pass","$27","$540","$140"),("30-day pass","$25","$750","$270")]
GROOM = [("Suds 'n Go Bath — lather, rinse, blow dry (no brush-out)","from $40"),("Professional Groomer's Bath — bath, blow dry, brush-out","Quote"),("Full Groom — trim, bath, brush-out, nails, ears","Quote"),("Nail trim","$20"),("Dremel nails","$25")]
SCHOOL = [("Week 1","$900","$825"),("Week 2","$875","$800"),("Week 3","$825","$750"),("Week 4","$775","$700"),("Week 5 and beyond","$725","$650")]
TUTOR = [("On-site lesson","$100"),("Off-site lesson (your home)","$120"),("On-site 4-pack","$300"),("Off-site 4-pack","$350")]

def table(cap, heads, rows, num_from=1, stack=False):
    th = "".join(f'<th scope="col" class="{"n" if i>=num_from else ""}">{E(h)}</th>' for i,h in enumerate(heads))
    tr = "".join("<tr>"+"".join((f'<th scope="row">{E(c)}</th>' if i==0 else f'<td class="{"n" if i>=num_from else ""}">{E(c)}</td>') for i,c in enumerate(r))+"</tr>" for r in rows)
    return f'<div class="scroll"><table{" class=stack" if stack else ""}><caption>{E(cap)}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

# ---------- Shared chrome ----------
LEAF = '''<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="#1d4a2c"/><path d="M20 31V12" stroke="#e3a62a" stroke-width="2.2" stroke-linecap="round"/><path d="M20 14c-6-1-9 3-9 7 5 1 8-2 9-7zm0 0c6-1 9 3 9 7-5 1-8-2-9-7zm0 7c-5-.5-7 3-7 6 4 .5 6.5-2 7-6zm0 0c5-.5 7 3 7 6-4 .5-6.5-2-7-6z" fill="#7fbf6a"/></svg>'''

NAV = [("boarding.html","Boarding"),("daycare.html","Daycare"),("grooming.html","Grooming"),("training.html","Training"),("pricing.html","Pricing")]
ABOUT = [("about.html","Our story & staff"),("gallery.html","Photos"),("reviews.html","Reviews"),("policies.html","Policies & requirements"),("faq.html","FAQs"),("about.html#careers","Careers")]

def header(cur):
    def a(h,t):
        return f'<li><a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a></li>'
    items = "".join(a(h,t) for h,t in NAV)
    sub = "".join(f'<li><a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a></li>' for h,t in ABOUT)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap">
<a class="brand" href="index.html" aria-label="Hickory Springs Farm Kennel home">{LEAF}<span><b>Hickory Springs Farm</b><small>Pet kennel · Phoenixville, PA · Since 1962</small></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main"><ul>{items}
<li><button class="dd" aria-expanded="false" aria-controls="sub-about">About</button><ul class="sub" id="sub-about">{sub}</ul></li>
{a("contact.html","Contact")}</ul>
<a class="btn gold call" href="tel:{B["tel"]}">Call {B["phone"]}</a></nav>
</div></header>'''

def footer():
    return f'''<footer class="ftr"><div class="wrap"><div class="grid">
<div><h2>Hickory Springs Farm Kennel</h2><p>Family-owned since 1962 on 16 acres in northern Chester County.</p>
<p>{B["street"]}<br>{B["city"]}, {B["region"]} {B["zip"]}<br><a href="{B["gdir"]}">Get directions</a></p></div>
<div><h2>Contact</h2><ul><li>Phone: <a href="tel:{B["tel"]}">{B["phone"]}</a></li><li>Fax: {B["fax"]}</li><li>Email: <a href="mailto:{B["email"]}">{B["email"]}</a></li><li><a href="contact.html#tour">Schedule a tour</a></li></ul></div>
<div><h2>Kennel hours</h2><ul><li>Mon–Sat: 8 a.m. – 5 p.m.</li><li>Sun: boarding pick-up and drop-off only</li><li>Daycare: Mon–Fri 7:30 a.m. – 5:30 p.m.</li><li>Closed major holidays</li></ul></div>
<div><h2>More</h2><ul><li><a href="pricing.html">Pricing</a></li><li><a href="policies.html#forms">Enrollment forms</a></li><li><a href="faq.html">FAQs</a></li><li><a href="about.html#careers">Careers</a></li><li><a href="{B["fb"]}">Facebook</a> · <a href="{B["ig"]}">Instagram</a></li></ul></div>
</div><p class="legal">© 2026 Hickory Springs Farm Kennel. All rights reserved. · <a href="privacy.html">Privacy</a> · <a href="sitemap.html">Site map</a></p></div></footer>
<div class="callbar"><a class="btn gold" href="tel:{B["tel"]}">Call now</a><a class="btn ghost" href="contact.html#tour">Book a tour</a></div>
<button class="totop" aria-label="Back to top">↑</button>'''

ORG = {
 "@context":"https://schema.org","@type":"LocalBusiness","@id":BASE+"#business",
 "name":B["name"],"alternateName":["Hickory Springs Farm","Hickory Springs Farm Boarding Kennel"],
 "description":"Family-owned dog and cat kennel on 16 acres near Phoenixville, PA, offering boarding, doggy daycare, grooming and dog training since 1962.",
 "url":BASE,"telephone":"+1-610-933-9584","faxNumber":"+1-610-935-1098","email":B["email"],"foundingDate":"1962",
 "image":BASE+"img/fb/sign.jpg",
 "address":{"@type":"PostalAddress","streetAddress":B["street"],"addressLocality":B["city"],"addressRegion":B["region"],"postalCode":B["zip"],"addressCountry":"US"},
 "geo":{"@type":"GeoCoordinates","latitude":B["lat"],"longitude":B["lng"]},
 "hasMap":B["gmaps"],"sameAs":[B["fb"],B["ig"]],
 "areaServed":["Phoenixville","Chester Springs","Kimberton","Exton","Malvern","Frazer","West Chester","Spring City","Royersford","Collegeville","Paoli","Main Line","Chester County, PA"],
 "openingHoursSpecification":[
   {"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"08:00","closes":"17:00"},
   {"@type":"OpeningHoursSpecification","dayOfWeek":"Sunday","opens":"08:00","closes":"14:00"}],
 "paymentAccepted":"Cash, Check, Credit Card","priceRange":"$$"}

def page(fn, title, desc, body, crumbs=None, h1=None, lead=None, schema=None, ogimg=None):
    ld = [ORG] if fn=="index.html" else []
    if crumbs is not None:
        items=[{"@type":"ListItem","position":1,"name":"Home","item":BASE}]
        items.append({"@type":"ListItem","position":2,"name":crumbs,"item":BASE+fn})
        ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items})
    if schema: ld += schema
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in ld)
    hero = ""
    if h1:
        cr = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> › <span aria-current="page">{E(crumbs)}</span></nav>' if crumbs else ""
        hero = f'<section class="page-hero"><div class="wrap">{cr}<h1>{h1}</h1>{f"<p class=lead>{lead}</p>" if lead else ""}</div></section>'
    canon = BASE + ("" if fn=="index.html" else fn)
    og = ogimg or (BASE+"img/fb/sign.jpg")
    doc = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Hickory Springs Farm Kennel"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{og}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1d4a2c">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Zilla+Slab:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">{lds}</head>
<body>{header(fn)}<main id="main">{hero}{body}</main>{footer()}<script src="assets/site.js"></script></body></html>'''
    with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f: f.write(doc)
    PAGES.append((fn, title))

PAGES = []
SCENE = open(os.path.join(HERE,"scene.svg"),encoding="utf-8").read()
stars = "★★★★★"

def cta_band(h="Plan your pet's first stay", p="Tours run Monday–Saturday, 11:30 a.m. – 2:30 p.m. Call or email and the office will get back to you within 24–48 hours."):
    return f'''<section class="band green"><div class="wrap split"><div><h2>{h}</h2><p class="lead">{p}</p></div>
<div class="cta" style="margin:0"><a class="btn gold" href="tel:{B["tel"]}">Call {B["phone"]}</a><a class="btn ghost" href="mailto:{B["email"]}?subject=Tour%20request">Email the office</a></div></div></section>'''

def build():
    os.makedirs(OUT+"/assets", exist_ok=True)  # overwrites in place; never deletes
    shutil.copy(os.path.join(HERE,"site.css"), OUT+"/assets/site.css")
    shutil.copy(os.path.join(HERE,"site.js"), OUT+"/assets/site.js")
    with open(OUT+"/favicon.svg","w") as f: f.write(LEAF.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" '))

    # ---------------- HOME ----------------
    svc = [
     ("boarding.html","Boarding","labs","Indoor-outdoor runs for dogs, private feline runs for cats, and a home-style menu.","Dogs from $55/night · Cats from $32/night"),
     ("daycare.html","Doggy daycare","pack1","Supervised off-leash play in a heated, ventilated indoor play area, grouped by size and temperament.","From $20 half day · passes to $25/day"),
     ("grooming.html","Grooming","doodle","Full-service dog and cat grooming with a HydroSurge® massage bath.","Baths from $40 · nails $20"),
     ("training.html","Training","walk","Boarding School and private lessons with a Certified Professional Dog Trainer.","Private lessons from $100"),
    ]
    cards = "".join(f'<article class="card svc">{fig(k)}<div class="body"><h3><a href="{h}">{t}</a></h3><p class="from">{fr}</p><p>{d}</p><a class="more" href="{h}">{t} details →</a></div></article>' for h,t,k,d,fr in svc)
    home = f'''<section class="hero"><div class="wrap">
<div><h1>Phoenixville's family-run dog &amp; cat kennel, on a 16-acre farm</h1>
<p class="lead">Boarding, doggy daycare, grooming and training in the rolling hills of northern Chester County, run by the Connett family since 1962. An owner or kennel manager is on site around the clock.</p>
<div class="cta"><a class="btn gold" href="tel:{B["tel"]}">Call {B["phone"]}</a><a class="btn ghost" href="contact.html#tour">Schedule a tour</a></div>
<a class="rating" href="{B["gmaps"]}"><span class="stars" aria-hidden="true">{stars}</span><b>{B["rating"]} on Google</b><span>{B["reviews"]} reviews</span></a></div>
<div class="scene" role="img" aria-label="Illustration of the farm: rolling hills, a hickory tree, the kennel barn and a dog and cat by the fence">{SCENE}</div>
</div></section>
<section class="band"><div class="wrap"><div class="facts">
<div><b>1962</b><span>Family-owned and operated</span></div><div><b>16 acres</b><span>In the rolling hills of northern Chester County</span></div>
<div><b>24/7</b><span>Owner or kennel manager on site; nightly checks 8–10 p.m.</span></div><div><b>198 sq ft</b><span>Indoor-outdoor dog runs, climate-controlled indoors</span></div>
</div></div></section>
<section class="band" style="padding-top:0"><div class="wrap"><h2>What we offer</h2><div class="grid g4">{cards}</div>
<p class="note" style="margin-top:14px">Full rates, add-ons and peak-season dates are on the <a href="pricing.html">pricing page</a>.</p></div></section>
<section class="band paper"><div class="wrap split"><div><h2>Care that feels like home</h2>
<ul class="ticks"><li><b>Someone is always here.</b> The family lives on the property, and staff tour the kennel every night between 8 and 10 p.m. to check on every dog and cat.</li>
<li><b>Fresh air on demand.</b> Dog runs open to a covered outdoor section, so dogs can step outside whenever they like. Cats get their own indoor-outdoor runs.</li>
<li><b>Real food.</b> Annamaet all-natural kibble topped with chicken and rice and low-sodium broth, or your pet's own food from home.</li>
<li><b>Vet-referred.</b> Many clients come on their veterinarian's recommendation. Any sign of discomfort is reported to your vet or an emergency clinic right away.</li>
<li><b>Room for special needs.</b> An indoor-only section for puppies, senior dogs and dogs with special needs.</li></ul>
<p><a href="about.html">Meet the family and staff →</a></p></div>{fig("sunrise","",True)}</div></section>
<section class="band"><div class="wrap"><div class="split" style="align-items:end"><div><h2>Life on the farm</h2><p class="lead">Recent photos from our Facebook page.</p></div><p style="text-align:right"><a href="gallery.html">See all photos →</a></p></div>
<div class="grid g4">{fig("kennelbldg","sq")}{fig("doodlewalk","sq")}{fig("tub","sq")}{fig("field","sq")}</div></div></section>
<section class="band paper"><div class="wrap"><div class="split" style="align-items:end"><div><h2>What pet owners say</h2><p class="lead">{B["rating"]} stars from {B["reviews"]} Google reviews.</p></div><p style="text-align:right"><a href="reviews.html">Read more reviews →</a></p></div>
<div class="grid g3">{rev("moleski")}{rev("cary")}{rev("purdy")}</div></div></section>
<section class="band"><div class="wrap"><h2>New here? Four steps to your first stay</h2>
<ol class="steps"><li><h3>Tour the farm</h3><p>Mon–Sat, 11:30 a.m. – 2:30 p.m. Please leave your pet at home for the tour.</p></li>
<li><h3>Fill out enrollment</h3><p>Download the <a href="{B["enroll_dog"]}">dog</a> or <a href="{B["enroll_cat"]}">cat</a> packet and send it with vaccine records 3 days before check-in.</p></li>
<li><h3>Reserve with a deposit</h3><p>Half of the boarding total is due when you book. See <a href="policies.html#deposit">cancellation terms</a>.</p></li>
<li><h3>Check in</h3><p>Drop-off 10 a.m. – 2 p.m. Pick-up 8 a.m. – 12 p.m.</p></li></ol></div></section>
{cta_band("Come see the farm")}'''
    page("index.html","Hickory Springs Farm | Dog & Cat Kennel in Phoenixville, PA",
         "Family-owned dog and cat kennel on 16 acres near Phoenixville, PA since 1962. Boarding, doggy daycare, grooming and dog training. Call 610-933-9584.", home)

    # ---------------- BOARDING ----------------
    body = f'''<section class="band"><div class="wrap split"><div>
<h2>Dog boarding</h2>
<ul class="ticks"><li>Indoor-outdoor runs up to 198 sq ft. The indoor side is climate-controlled; the connecting door closes overnight and during cleaning.</li>
<li>Three potty outings a day at no charge for dogs who don't use the outdoor run.</li>
<li>Supervised group play in fenced yards for dogs who pass a temperament test.</li>
<li>15-minute leashed walks across the 16-acre property.</li>
<li>An indoor-only section for puppies, seniors and dogs with special needs.</li>
<li>"No Contact" boarding for pets with behavioral issues.</li></ul>
<h2>Cat boarding</h2>
<ul class="ticks"><li>Indoor-outdoor feline runs for bird-watching and sunbathing, plus cozy indoor spots.</li>
<li>Cats can't see other cats from their runs, and each has a sheltered bed.</li>
<li>Bring a familiar blanket, bed or toy. Cat-loving staff provide plenty of petting and play.</li></ul>
</div><div>{fig("labs","",True)}<div class="callout" style="margin-top:18px"><p><b>Nightly rates:</b> dogs $55 off-peak / $60 peak; cats $32 off-peak / $35 peak. 10% off an additional pet sharing a run, and 10% off stays over 30 days. <a href="pricing.html#boarding">All boarding rates</a></p></div></div></div></section>
<section class="band paper"><div class="wrap grid g2"><div><h2>The menu</h2>
<p><b>House menu:</b> Annamaet all-natural, vitamin-fortified kibble topped with wet chicken and rice and low-sodium chicken broth. Included in the boarding rate.</p>
<p><b>From home:</b> bring homemade meals or your pet's regular food. For dogs, meals from home are $2/day unless pre-bagged by meal; no charge for cats.</p>
<p><b>Treats:</b> frozen peanut-butter Kongs, Biscuits 'n Gravy, frozen ice-cream cups, and catnip or Churu for cats.</p></div>
<div><h2>Activities</h2><p>Add any of these à la carte at $12 per session, every day, every other day, or twice a day:</p>
<ul class="ticks">{"".join(f"<li><b>{a}</b> — {d}</li>" for a,d in ACT)}</ul>
<div class="grid g2" style="gap:12px;margin-bottom:14px">{fig("field","sq",True)}{fig("cuddle","sq",True)}</div><p>Add a bath, nail trim or full groom before pick-up: see <a href="grooming.html">grooming</a>. Stays of a week or more can include <a href="training.html#boarding-school">Boarding School</a> training.</p></div></div></section>
<section class="band" id="yard-time"><div class="wrap split" style="align-items:center"><div><h2>Yard Time</h2>
<p class="lead">Lucky Moose had the whole play yard to himself this fall.</p>
<ul class="ticks"><li>Boarding guests only</li><li>Off-leash run and play in a secure play yard</li><li>Supervised by one handler</li><li>$12 per session, weather permitting</li></ul>
<p>Call the kennel office at <a href="tel:{B["tel"]}">{B["phone"]}</a> or email <a href="mailto:{B["email"]}">{B["email"]}</a> to add Yard Time to your pet's stay.</p></div>
<div class="ig"><blockquote class="instagram-media" data-instgrm-permalink="{IGREEL}?utm_source=ig_embed" data-instgrm-version="14"><a href="{IGREEL}">Watch Moose's Yard Time video on Instagram (12 seconds)</a></blockquote></div></div></section>
<section class="band paper"><div class="wrap split"><div><h2>Before you book</h2>
<ul class="ticks"><li><b>Vaccines (dogs):</b> Rabies, DHLPP (distemper), Bordetella and Canine Influenza. The rabies certificate must be signed by your vet and show the vaccine lot number.</li>
<li><b>Vaccines (cats):</b> Rabies and FVRCP.</li>
<li><b>Paperwork:</b> email the enrollment packet, vaccine records and PA dog license number to <a href="mailto:{B["email"]}">{B["email"]}</a> at least 3 days before check-in.</li>
<li><b>Deposit:</b> half of the boarding total when you book.</li>
<li><b>Medications</b> in the original labeled container (no insulin).</li></ul>
<p><a href="policies.html">Read all policies →</a></p></div>
<div>{rev("nkelly")}<p style="margin-top:16px"><a class="btn gold" href="{B["enroll_dog"]}">Dog enrollment form (PDF)</a></p><p><a class="btn ghost" href="{B["enroll_cat"]}">Cat enrollment form (PDF)</a></p></div></div></section>
{cta_band("Reserve a run","Call during office hours to check availability. Peak dates ({PEAK}) book up early.".replace("{PEAK}",PEAK))}'''
    page("boarding.html","Dog & Cat Boarding in Phoenixville, PA | Hickory Springs Farm",
         "Dog and cat boarding near Phoenixville, PA: indoor-outdoor runs up to 198 sq ft, private cat runs, walks, group play and a home-style menu. From $55/night.",
         body, "Boarding", "Dog &amp; cat boarding in Phoenixville", "Indoor-outdoor runs, farm walks and round-the-clock supervision for dogs and cats.",
         [{"@context":"https://schema.org","@type":"Service","serviceType":"Pet boarding","provider":{"@id":BASE+"#business"},"areaServed":"Chester County, PA",
           "offers":[{"@type":"Offer","name":"Dog boarding, off-peak night","price":"55","priceCurrency":"USD"},{"@type":"Offer","name":"Cat boarding, off-peak night","price":"32","priceCurrency":"USD"}]}], IMG["runs"][0])

    # ---------------- DAYCARE ----------------
    body = f'''<section class="band"><div class="wrap split"><div>
<h2>Play, socialize, come home tired</h2>
<p>Dogs need play and company to stay healthy. Daycare gives them off-leash time with other dogs in a large, heated, ventilated indoor play area, open year-round.</p>
<ul class="ticks"><li>Supervised play groups by size and temperament.</li><li>Balls, pools and slides, plus beds for naps.</li><li>Exercise and mental stimulation that build social skills.</li><li>Drop off any time during daycare hours.</li></ul>
<h2>Daycare hours</h2><table class="hours"><tbody><tr><td>Monday – Friday</td><td>7:30 a.m. – 5:30 p.m.</td></tr><tr><td>Saturday – Sunday</td><td>Closed</td></tr></tbody></table>
<h2>Requirements</h2>
<ul class="ticks"><li>4 months or older.</li><li>Spayed or neutered if over 6 months.</li><li>Current Rabies, DHLPP, Bordetella and Canine Influenza vaccines.</li>
<li>Pass a temperament test: friendly with dogs and people. Testing runs Mon–Fri, 8 a.m. – 4 p.m.; an appointment is recommended.</li>
<li>Reserve ahead for the first visit.</li></ul></div>
<div><div class="grid g2" style="gap:12px">{fig("doodlewalk","sq",True)}{fig("pack1","sq",True)}{fig("slide","sq",True)}{fig("blacklab","sq",True)}</div><div style="margin-top:18px">{table("Daycare rates", ["Pass","Per day","Total","You save"], DAY)}</div>
<p class="note">Half day = 5 hours or less; full day = more than 5 hours. Passes expire 6 months after purchase and aren't refundable after expiration.</p></div></div></section>
<section class="band paper"><div class="wrap"><h2>Grades K-9</h2><p>Daycare plus private lessons with our trainer: exercise, socialization and new skills in one program, like grade school for dogs. <a href="training.html#k9">See training programs</a>.</p>
<div class="grid g2" style="margin-top:20px">{rev("kowzun")}{rev("toy")}</div></div></section>
{cta_band("Book a temperament test","Call the office to set up a time Monday–Friday, 8 a.m. – 4 p.m.")}'''
    page("daycare.html","Doggy Daycare in Phoenixville, PA | Hickory Springs Farm",
         "Doggy daycare near Phoenixville, PA: supervised off-leash play in a heated indoor play area, Mon–Fri 7:30–5:30. Half days from $20, passes from $25/day.",
         body, "Daycare", "Doggy daycare", "Supervised off-leash play, Monday through Friday.",
         [{"@context":"https://schema.org","@type":"Service","serviceType":"Dog daycare","provider":{"@id":BASE+"#business"},
           "offers":[{"@type":"Offer","name":"Half day","price":"20","priceCurrency":"USD"},{"@type":"Offer","name":"Full day","price":"34","priceCurrency":"USD"}]}], IMG["pool"][0])

    # ---------------- GROOMING ----------------
    body = f'''<section class="band"><div class="wrap split"><div>
<p class="lead">Regular grooming keeps skin healthy, cuts down on hair and odor at home, and prevents painful mats and hairballs in long-haired pets.</p>
<h2>Full dog grooming</h2><p>Every groom starts with a therapeutic HydroSurge® massage bath that deep-cleans the coat, lifts loose dander and soothes dry or irritated skin. A full groom includes haircut, brush-out, fluff dry, nail clipping and ear cleaning. Price depends on breed, coat condition and temperament, so call for an estimate.</p>
<h2>Cat grooming</h2><p>Shampoo and blow dry, brushing, nail trims, de-matting, and clips from a light trim to full styling. Call for pricing.</p>
<h2>Shampoos</h2><p>All natural, tearless and therapeutic:</p><p><span class="tag">Flea &amp; tick</span><span class="tag">Hypoallergenic</span><span class="tag">Emu oil for dry skin</span><span class="tag">Whitening for white coats</span></p>
<div class="callout"><p><b>Pampered Pet Program:</b> book within 6 weeks of your last appointment and get 10% off. Mention the program when you book.</p></div>
</div><div class="grid g2" style="gap:12px">{fig("tub","sq",True)}{fig("groomtable","sq",True)}{fig("doodle","sq",True)}{fig("cat","sq",True)}</div></div></section>
<section class="band paper"><div class="wrap grid g2"><div>{table("Grooming prices",["Service","Price"],GROOM)}
<p class="note">Also available, priced by the groomer: full brush-out, nail polish, de-shedding, de-matting, ear cleaning/plucking, teeth brushing, face and feet trim, sanitary cut.</p>
<h3>Good to know</h3><ul class="ticks"><li>Current vaccination records required.</li><li>24 hours' notice to cancel.</li><li>No grooming on Sundays.</li><li>Dogs on a leash; cats in a carrier.</li><li>Boarding guests can be groomed before going home.</li></ul></div>
<div><h2>Your groomer</h2><p><b>Amy Guldin</b> has groomed dogs since graduating from the New York State School of Dog Grooming in 1990: trims, shaves, nail and ear care, and coloring. <a href="about.html#staff">Meet the staff</a>.</p>
<div class="grid" style="gap:16px">{rev("jasonb")}{rev("zern")}</div></div></div></section>
{cta_band("Book a grooming appointment","Call the office to book. Mention the Pampered Pet Program if your last visit was within 6 weeks.")}'''
    page("grooming.html","Dog & Cat Grooming in Phoenixville, PA | Hickory Springs Farm",
         "Dog and cat grooming near Phoenixville, PA with a HydroSurge massage bath, natural shampoos and a groomer trained since 1990. Baths from $40, nails $20.",
         body, "Grooming", "Dog &amp; cat grooming", "Baths, haircuts, nails and de-matting by a certified groomer.",
         [{"@context":"https://schema.org","@type":"Service","serviceType":"Pet grooming","provider":{"@id":BASE+"#business"},
           "offers":[{"@type":"Offer","name":"Suds 'n Go Bath","price":"40","priceCurrency":"USD"},{"@type":"Offer","name":"Nail trim","price":"20","priceCurrency":"USD"}]}], IMG["groom"][0])

    # ---------------- TRAINING ----------------
    body = f'''<section class="band"><div class="wrap split"><div>
<h2>How we train</h2>
<p>Our trainer is certified and combines classical conditioning (pairing a cue like a clicker with something your dog already loves, like food) with reward-based training. Mild "touches" that mimic a natural correction are used in some cases. <b>We do not use harsh physical corrections.</b></p>
<p>Training starts with you: learning to communicate with your dog through rewards, signals and body language. The goal is faster learning, low stress and high motivation, with methods tailored to each dog and owner.</p>
<p><span class="tag">Puppy raising</span><span class="tag">Off-leash obedience</span><span class="tag">Behavior modification</span><span class="tag">Aggression cases</span><span class="tag">Scent detection</span></p>
<h3>Your trainer</h3><p><b>Gordon Yeo</b>, Certified Professional Dog Trainer, has trained at Hickory Springs for ten years. He also helps rescue groups rehabilitate and rehome dogs, and many veterinarians and rescues refer clients to him.</p>
</div><div>{fig("walk","",True)}<div class="callout" style="margin-top:18px"><p><b>Not sure where to start?</b> Book an evaluation: Mon–Thu, 9 a.m. – 3 p.m.; weekends by appointment.</p></div></div></div></section>
<section class="band paper" id="boarding-school"><div class="wrap split"><div><h2>Boarding School (in-kennel training)</h2>
<p>The fastest option for busy owners and serious behavior problems. Your dog boards with us and trains 3 to 6 times a day at a pace that keeps it motivated, learning all basic commands plus time for canine socialization. We recommend two weeks or more so your dog "owns" its new skills; one-week packages are available.</p>
<p><b>Each week includes:</b> boarding, training, a kennel bath, a 45-minute go-home lesson with you at pick-up, and a 45-minute follow-up lesson within two weeks of pick-up.</p>
{table("Boarding School, price per week",["Week","Peak","Off-peak"],SCHOOL)}
<p class="note">10% off the second dog when two dogs train the same week. À la carte activities and treats are extra. Peak: {PEAK}.</p></div>
<div>{rev("sansone")}</div></div></section>
<section class="band" id="private-lessons"><div class="wrap grid g2"><div><h2>Private lessons</h2>
<p>One-on-one, 45–60 minute lessons at the kennel or at your home. Work at your own pace on the commands and problems that matter to you; each program is built around your goals.</p>
{table("Tutor sessions",["Lesson","Price"],TUTOR)}
<p class="note">Lessons in a package must each be scheduled within a month of the previous lesson. Training staff are available Mon–Fri, 8 a.m. – 5 p.m.</p></div>
<div id="k9"><h2>Grades K-9</h2><p>Daycare and private lessons combined: exercise, socialization, mental stimulation and new skills. Ask the office to build a plan for your dog.</p><p><a href="daycare.html">Daycare details →</a></p></div></div></section>
{cta_band("Book a training evaluation","Evaluations Mon–Thu, 9 a.m. – 3 p.m.; Saturday and Sunday by appointment.")}'''
    page("training.html","Dog Training in Phoenixville, PA | Boarding School & Private Lessons",
         "Dog training near Phoenixville, PA with a Certified Professional Dog Trainer: Boarding School board-and-train, private lessons from $100, and behavior modification.",
         body, "Training", "Dog training", "Boarding School, private lessons and behavior modification with a certified trainer.",
         [{"@context":"https://schema.org","@type":"Service","serviceType":"Dog training","provider":{"@id":BASE+"#business"},
           "offers":[{"@type":"Offer","name":"On-site private lesson","price":"100","priceCurrency":"USD"},{"@type":"Offer","name":"Boarding School, first week off-peak","price":"825","priceCurrency":"USD"}]}], IMG["cot"][0])

    # ---------------- PRICING ----------------
    body = f'''<section class="band"><div class="wrap">
<div class="callout"><p>Rates from the farm's current rate letter (effective June 2025). <a href="{B["rates_pdf"]}">View the original rate letter (PDF)</a>. <b>Peak season:</b> {PEAK}.</p></div>
<div class="grid g2"><div id="boarding">{table("Boarding, per night",["Pet","Peak","Off-peak"],BOARD)}
<ul class="ticks"><li>10% off the additional pet when pets share a run.</li><li>10% off stays over 30 days.</li><li>Deposit: half of the boarding total when you book.</li></ul>
{table("Activities, per session",["Activity","Price"],[(a,"$12") for a,_ in ACT])}
{table("Treats",["Treat","Price"],TREATS)}
{table("Additional charges",["Item","Price"],EXTRA)}</div>
<div id="daycare">{table("Daycare",["Pass","Per day","Total","You save"],DAY)}<p class="note">Passes expire 6 months from purchase. Temperament test required.</p>
<div id="grooming">{table("Grooming",["Service","Price"],GROOM)}<p class="note">Full grooms are quoted by the groomer based on coat condition and temperament.</p></div>
<div id="training">{table("Boarding School, per week",["Week","Peak","Off-peak"],SCHOOL)}{table("Private lessons",["Lesson","Price"],TUTOR)}</div></div></div>
<p class="note">Payment by credit card, check or cash, due in full at check-out.</p></div></section>
{cta_band("Questions about a quote?","Call the office for grooming estimates or to price a longer stay.")}'''
    page("pricing.html","Pricing | Boarding, Daycare, Grooming & Training | Hickory Springs Farm",
         "Current prices for dog and cat boarding, daycare passes, grooming and dog training at Hickory Springs Farm Kennel, Phoenixville, PA.",
         body, "Pricing", "Pricing", "Every rate in one place, so you can plan your pet's stay.")

    # ---------------- REVIEWS ----------------
    bars = "".join(f'<div><span>{s}★</span><i><s style="width:{c/B["reviews"]*100:.1f}%"></s></i><span>{c}</span></div>' for s,c in B["dist"])
    allrev = "".join(rev(k) for k in ["moleski","kowzun","purdy","nkelly","toy","jasonb","cary","zern","gonzalez","lawson","sansone","gariti"])
    body = f'''<section class="band"><div class="wrap split" style="align-items:center"><div>
<div class="big-rate">{B["rating"]} <span class="stars" style="color:var(--gold);font-size:34px" aria-hidden="true">{stars}</span></div>
<p class="lead">{B["reviews"]} reviews on Google, and 100% recommend from 41 Facebook reviews (as of December 2026).</p>
<div class="cta"><a class="btn gold" href="{B["gmaps"]}">Read all reviews on Google</a><a class="btn ghost" href="{B["fbrev"]}">Facebook reviews</a></div></div>
<div class="rbars" aria-label="Google star rating breakdown">{bars}</div></div></section>
<section class="band paper"><div class="wrap"><h2>Selected Google reviews</h2><p class="note">Excerpts from public Google reviews; "…" marks shortened text; obvious typos corrected. Dates are approximate, as shown on Google.</p>
<div class="grid g3">{allrev}</div>
<p style="margin-top:20px">Been here with your pet? <a href="{B["gmaps"]}">Leave a review on Google</a>.</p></div></section>'''
    page("reviews.html","Reviews | Hickory Springs Farm Kennel, Phoenixville PA",
         f"Hickory Springs Farm Kennel is rated {B['rating']} stars from {B['reviews']} Google reviews. Read what pet owners say about boarding, daycare, grooming and training.",
         body, "Reviews", "Reviews", "What dog and cat owners say about Hickory Springs Farm.")

    # ---------------- ABOUT ----------------
    staff = [("della","Della Frazier","Operations Manager","Joined in 2007 as a kennel handler, ran daycare for eight years, and now runs operations. Treats every boarding guest like her own. Away from work: family, camping and the outdoors."),
             ("gordon","Gordon Yeo","Certified Professional Dog Trainer","Our trainer for ten years. Works on puppy raising, off-leash obedience, aggression, behavior modification and scent detection, and helps rescue groups rehabilitate and rehome dogs."),
             ("amy","Amy Guldin","Certified Groomer","Grooming since graduating from the New York State School of Dog Grooming in 1990. Trims, shaves, nail and ear care, and coloring. Shares her home with Troubles (chihuahua) and Mayo (Rottweiler mix).")]
    sc = "".join(f'<article class="staff">{fig(k,"")}<h3>{n}</h3><p class="role">{r}</p><p>{b}</p></article>' for k,n,r,b in staff)
    body = f'''<section class="band"><div class="wrap split"><div>
<h2>A family farm since 1962</h2>
<p>Hickory Springs Farm has been family-owned and operated since 1962, on 16 acres in the rolling hills of northern Chester County, just outside Phoenixville. The Connett family runs the kennel, which has grown from boarding into full pet care: boarding, daycare, grooming and training.</p>
<p>The family lives on the property. An owner or kennel manager is here around the clock, and every night between 8 and 10 p.m. staff tour the kennel to check that all dogs and cats are safe.</p>
<p>Staff can prepare home-cooked meals and give walks, cuddles, grooming and playtime. Dog runs open to the outdoors so dogs get fresh air whenever they want. Many clients come to us on their veterinarian's recommendation, and some families have boarded with us for decades.</p>
</div><div class="grid g2" style="gap:12px">{fig("springsign","sq",True)}{fig("kennelbldg","sq",True)}{fig("office","sq",True)}{fig("snowbarn","sq",True)}</div></div></section>
<section class="band paper" id="staff"><div class="wrap"><h2>Meet the staff</h2><div class="grid g3">{sc}</div></div></section>
<section class="band" id="team"><div class="wrap"><h2>Life at the farm</h2><p class="lead">The people who care for your pets, from our Facebook page.</p><div class="grid g4" style="gap:12px;align-items:start">{"".join(fig(k,"sq",True) for k,_,_,_ in TEAM)}</div><p style="margin-top:16px"><a href="gallery.html#team">See all photos →</a></p></div></section>
<section class="band" id="careers"><div class="wrap split"><div><h2>Careers: Kennel Handler</h2>
<p>We're looking for full-time (5 days, 40 hours) and part-time (2–3 days, about 20–30 hours) kennel handlers. Hours of operation are 7:45 a.m. – 5:00 p.m.; holiday and weekend work is required.</p>
<ul class="ticks"><li>You love animals.</li><li>You work well with a team and have excellent customer service skills.</li><li>You're open to a working interview.</li></ul>
<p>You'll cross-train in kennel and daycare operations and report to the Kennel Manager and General Manager.</p></div>
<div class="card"><h3>How to apply</h3><p>Email your resume and three professional references to <a href="mailto:{B["email"]}?subject=Kennel%20Handler%20application">{B["email"]}</a>, or call the office at <a href="tel:{B["tel"]}">{B["phone"]}</a> with questions.</p></div></div></section>
{cta_band()}'''
    page("about.html","About Hickory Springs Farm | Family-Owned Kennel Since 1962",
         "Meet the Connett family and staff at Hickory Springs Farm, a family-owned dog and cat kennel on 16 acres near Phoenixville, PA since 1962. Now hiring kennel handlers.",
         body, "About", "About Hickory Springs Farm", "Family-owned since 1962, with someone on site around the clock.", None, IMG["farm"][0])

    # ---------------- POLICIES ----------------
    body = f'''<section class="band"><div class="wrap split"><div>
<h2>Check-in and check-out</h2>
<table class="hours"><tbody><tr><td>Drop-off</td><td>10:00 a.m. – 2:00 p.m.</td></tr><tr><td>Pick-up</td><td>8:00 a.m. – 12:00 p.m.</td></tr><tr><td>Late pick-up</td><td>Until 4:45 p.m. Mon–Sat; none on Sundays</td></tr></tbody></table>
<p>Pets picked up after 12:00 p.m. are charged an extra night. <b>Sundays:</b> boarding pick-up 8 a.m. – 12 p.m. and drop-off 10 a.m. – 2 p.m. only, with no exceptions or extensions; no grooming or daycare. Closed all major holidays. No refunds for early departure: a shortened reservation pays for the full stay. Anyone else picking up must be named at drop-off and show photo ID.</p>
<h2 id="deposit">Deposits and cancellations</h2>
<ul class="ticks"><li>Deposit: half of the boarding total, due when you book.</li><li>Cancel at least 72 hours ahead for non-peak stays, or 14 days ahead for peak stays. Later cancellations forfeit the deposit.</li><li>Grooming: 24 hours' notice to cancel.</li></ul>
<h2>Payment</h2><p>Credit card, check or cash, paid in full at check-out.</p>
<h2>Vaccination records</h2>
<ul class="ticks"><li><b>Dogs:</b> Rabies, DHLPP (distemper), Bordetella (kennel cough) and Canine Influenza. Pennsylvania law requires us to keep a rabies certificate for every boarded dog, signed by your vet with the vaccine lot number.</li>
<li><b>Cats:</b> Rabies and FVRCP.</li><li>No service without current records. Bring them at check-in, email them, or fax to {B["fax"]}.</li>
<li>If your pet needs a vaccine during its stay, we take it to the vet: $50 transportation plus mileage, and the vet's charges.</li></ul>
</div><div>
<h2>What to bring</h2>
<ul class="ticks"><li><b>Bedding:</b> we provide it. Your own bed is welcome if it's no bigger than 2' × 4' and marked with your pet's full name.</li>
<li><b>Toys:</b> up to two that don't roll. No rawhides, tennis balls or choking-hazard toys.</li>
<li><b>Food:</b> included in boarding. Food from home is $2/day for dogs unless pre-bagged by meal (wet food doesn't need portioning); no charge for cats.</li>
<li><b>Medications:</b> in the original container with your pet's name, not in meal bags. $3/day, $5/day for injections. We can't give insulin.</li>
<li>Please leave valuables at home; we can't be responsible for lost or damaged belongings.</li></ul>
<h2>Pennsylvania dog licenses</h2><p>State law requires every dog 3 months or older to be licensed by January 1 each year (fines up to $300). We don't require proof to board, but the dog warden makes unannounced inspections. Buy a license at <a href="https://www.padoglicense.com">padoglicense.com</a>.</p>
<h2 id="forms">Enrollment forms</h2>
<p>New and returning clients complete the enrollment packet, including the Owners Agreement and Special Addendum. Email it with vaccine records to <a href="mailto:{B["email"]}">{B["email"]}</a> 3 days before check-in.</p>
<p><a class="btn gold" href="{B["enroll_dog"]}">Dog enrollment (PDF)</a></p><p><a class="btn ghost" href="{B["enroll_cat"]}">Cat enrollment (PDF)</a></p>
<p class="note">Daycare passes expire 6 months after purchase and aren't refundable after expiration.</p></div></div></section>'''
    page("policies.html","Policies & Vaccine Requirements | Hickory Springs Farm Kennel",
         "Check-in times, deposits, cancellation, vaccine requirements, what to bring and enrollment forms for boarding at Hickory Springs Farm Kennel, Phoenixville PA.",
         body, "Policies", "Policies &amp; requirements", "Everything to know before your pet's stay. Printer-friendly.")

    # ---------------- FAQ ----------------
    FAQ = [
     ("Booking & stays",[
      ("What are your check-in and check-out times?","Drop-off is 10 a.m. – 2 p.m. and pick-up is 8 a.m. – 12 p.m., seven days a week. Late pick-up runs until 4:45 p.m. Monday–Saturday (none on Sundays), and pick-up after noon is charged an extra night."),
      ("Are you open on Sundays?","For boarding pick-up (8 a.m. – 12 p.m.) and drop-off (10 a.m. – 2 p.m.) only, with no exceptions or extensions. There is no grooming or daycare on Sundays."),
      ("Do I need a deposit?","Yes. Half of the boarding total is due when you book. Cancel at least 72 hours ahead for non-peak stays or 14 days ahead for peak stays to keep your deposit."),
      ("When is peak season?",f"{PEAK}. Peak nights cost a little more and book up early."),
      ("Can I tour the kennel first?","Yes, and we recommend it for first-time clients. Tours run Monday–Saturday, 11:30 a.m. – 2:30 p.m. Please leave your pet at home, since visiting pets upset the boarding residents."),
      ("Is someone there overnight?","Yes. The family lives on the property, an owner or kennel manager is on site around the clock, and staff tour the kennel every night between 8 and 10 p.m.")]),
     ("Health & requirements",[
      ("Which vaccines do you require?","Dogs: Rabies, DHLPP (distemper), Bordetella and Canine Influenza. Cats: Rabies and FVRCP. Records must be current and on file before check-in."),
      ("Can you give my pet medication?","Yes, for $3/day ($5/day for injections). Bring medications in the original container labeled with your pet's name. We can't give insulin."),
      ("Can my dog eat its own food?","Yes. For dogs it's $2/day unless the food is pre-bagged by meal. There's no charge for cats.")]),
     ("Daycare, grooming & training",[
      ("What does my dog need for daycare?","Be 4 months or older, spayed or neutered if over 6 months, current on vaccines, and pass a temperament test (Monday–Friday, 8 a.m. – 4 p.m.)."),
      ("How much does grooming cost?","A Suds 'n Go bath starts at $40 and a nail trim is $20. Full grooms are quoted by the groomer based on breed, coat condition and temperament."),
      ("What is Boarding School?","Board-and-train: your dog stays with us and trains 3–6 times a day. Each week includes boarding, training, a bath, a go-home lesson and a follow-up lesson. Two weeks or more is recommended."),
      ("Do you use harsh corrections in training?","No. Our certified trainer combines classical conditioning with reward-based training and does not use harsh physical corrections.")]),
    ]
    fq = "".join(f'<h2>{g}</h2>'+"".join(f'<details><summary>{E(q)}</summary><div class="a"><p>{E(a)}</p></div></details>' for q,a in qs) for g,qs in FAQ)
    fschema = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for _,qs in FAQ for q,a in qs]}
    body = f'''<section class="band"><div class="wrap split"><div>{fq}</div>
<aside class="card"><h3>Still have a question?</h3><p>Call the office at <a href="tel:{B["tel"]}">{B["phone"]}</a> or email <a href="mailto:{B["email"]}">{B["email"]}</a>.</p><p><a href="policies.html">All policies →</a></p><p><a href="pricing.html">All pricing →</a></p></aside></div></section>'''
    page("faq.html","FAQs | Hickory Springs Farm Kennel, Phoenixville PA",
         "Answers about check-in times, deposits, peak season, vaccines, medications, daycare requirements, grooming prices and dog training at Hickory Springs Farm.",
         body, "FAQs", "Frequently asked questions", None, [fschema])

    # ---------------- CONTACT ----------------
    body = f'''<section class="band"><div class="wrap split"><div>
<h2>Call, email or visit</h2>
<p><b>Phone:</b> <a href="tel:{B["tel"]}">{B["phone"]}</a><br><b>Email:</b> <a href="mailto:{B["email"]}">{B["email"]}</a><br><b>Fax:</b> {B["fax"]}</p>
<p><b>Address:</b> {B["street"]}, {B["city"]}, {B["region"]} {B["zip"]}<br><a href="{B["gdir"]}">Get directions in Google Maps</a></p>
<h2>Hours</h2>
<table class="hours"><caption>Kennel office</caption><tbody><tr><td>Monday – Saturday</td><td>8:00 a.m. – 5:00 p.m.</td></tr><tr><td>Sunday</td><td>8:00 a.m. – 2:00 p.m., boarding pick-up and drop-off only</td></tr></tbody></table>
<table class="hours"><caption>Boarding</caption><tbody><tr><td>Drop-off</td><td>10:00 a.m. – 2:00 p.m.</td></tr><tr><td>Pick-up</td><td>8:00 a.m. – 12:00 p.m.</td></tr></tbody></table>
<table class="hours"><caption>Daycare</caption><tbody><tr><td>Monday – Friday</td><td>7:30 a.m. – 5:30 p.m.</td></tr><tr><td>Saturday – Sunday</td><td>Closed</td></tr></tbody></table>
<p class="note">Closed all major holidays.</p>
<h2 id="tour">Schedule a tour</h2>
<p>Tours run Monday–Saturday, 11:30 a.m. – 2:30 p.m. Call or email the office and we'll get back to you within 24–48 hours. Please leave your pet at home for the tour.</p>
<div class="cta"><a class="btn gold" href="tel:{B["tel"]}">Call {B["phone"]}</a><a class="btn ghost" href="mailto:{B["email"]}?subject=Tour%20request">Email to book a tour</a></div>
<p>Follow us: <a href="{B["fb"]}">Facebook</a> · <a href="{B["ig"]}">Instagram</a></p></div>
<div><div class="grid g2" style="gap:12px;margin-bottom:16px">{fig("springsign","sq",True)}{fig("barn","sq",True)}</div><p class="note" style="margin-top:-6px">Look for the roadside sign on Pike Springs Rd, then park by the office.</p><div class="map"><iframe title="Map to Hickory Springs Farm Kennel" src="{B["gembed"]}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<p class="note" style="margin-top:8px">Map not loading? <a href="{B["gmaps"]}">Open Hickory Springs Farm in Google Maps</a>.</p></div></div></section>'''
    page("contact.html","Contact & Directions | Hickory Springs Farm Kennel, Phoenixville PA",
         "Call 610-933-9584 or visit 1095 Pike Springs Rd, Phoenixville, PA 19460. Kennel hours, boarding drop-off and pick-up times, daycare hours and tour scheduling.",
         body, "Contact", "Contact &amp; directions", "1095 Pike Springs Rd, Phoenixville, PA 19460")

    # ---------------- GALLERY ----------------
    order = [k for k,_,_,_ in FBP2] + [k for k,_,_ in FBP] + [k for k,_,_,_ in TEAM]
    secs = [("farm","The farm and buildings"),("team","Our team"),("daycare","Daycare and play"),("grooming","Grooming"),("guests","Our guests")]
    nav = " · ".join(f'<a href="#{g}">{t}</a>' for g,t in secs)
    g = f'<p class="scroll" style="display:flex;gap:6px;flex-wrap:wrap;margin:0 0 18px">{nav}</p>' + "".join(f'<h2 id="{gid}" style="margin-top:28px">{t}</h2><div class="grid g3 gallery">' + "".join(f'<a class="gi" href="{FB}{k}.jpg">{fig(k,"sq",True)}</a>' for k in order if GROUP[k]==gid) + '</div>' for gid,t in secs)
    page("gallery.html","Photos | Hickory Springs Farm Kennel, Phoenixville PA",
         "Photos of dogs at boarding, daycare and grooming, and the 16-acre farm grounds at Hickory Springs Farm Kennel near Phoenixville, PA.",
         f'''<section class="band"><div class="wrap">{g}
<p style="margin-top:20px"><b>Video:</b> <a href="boarding.html#yard-time">watch Moose enjoy Yard Time</a>. More photos and daily updates on <a href="{B["fb"]}">Facebook</a> and <a href="{B["ig"]}">Instagram</a>.</p></div></section>{cta_band("Want to see it in person?")}''',
         "Photos", "Photos from the farm", "The grounds, our team, playgroups and guests, from our Facebook page.", None, BASE+"img/fb/sign.jpg")

    # ---------------- PRIVACY / SITEMAP / 404 ----------------
    page("privacy.html","Privacy | Hickory Springs Farm Kennel","How the Hickory Springs Farm Kennel website handles information.",
     f'''<section class="band"><div class="wrap"><p>This website doesn't use forms, accounts, cookies or analytics. It loads fonts from Google Fonts, a Google Maps embed on the contact page, and an Instagram video embed on the boarding page; those services may log your visit under their own privacy policies.</p>
<p>When you email or call us, we use your information only to answer you and care for your pet. Please don't email payment card numbers.</p>
<p>Questions: <a href="mailto:{B["email"]}">{B["email"]}</a>. Last updated December 2026.</p></div></section>''', "Privacy", "Privacy")
    links = "".join(f'<li><a href="{fn}">{E(t.split(" | ")[0])}</a></li>' for fn,t in PAGES)
    page("sitemap.html","Site map | Hickory Springs Farm Kennel","Every page on the Hickory Springs Farm Kennel website.",
     f'<section class="band"><div class="wrap"><ul class="ticks">{links}</ul></div></section>', "Site map", "Site map")
    page("404.html","Page not found | Hickory Springs Farm Kennel","Page not found.",
     '<section class="band"><div class="wrap"><p class="lead">That page has moved or no longer exists.</p><p><a href="index.html">Home</a> · <a href="boarding.html">Boarding</a> · <a href="daycare.html">Daycare</a> · <a href="grooming.html">Grooming</a> · <a href="training.html">Training</a> · <a href="contact.html">Contact</a></p></div></section>',
     None, "Page not found")

    # ---------------- SEO files + redirects from old WordPress URLs ----------------
    idx = [fn for fn,_ in PAGES if fn not in ("404.html",)]
    with open(OUT+"/sitemap.xml","w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
                "".join(f"  <url><loc>{BASE+('' if fn=='index.html' else fn)}</loc><lastmod>{TODAY}</lastmod></url>\n" for fn in idx)+"</urlset>\n")
    with open(OUT+"/robots.txt","w") as f: f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
    open(OUT+"/.nojekyll","w").close()
    OLD = {"about-us/":"about.html","about-us/phoenixville-kennel-staff-bios/":"about.html#staff","about-us/phoenixville-pet-care-policies/":"policies.html",
           "about-us/schedule-a-kennel-tour/":"contact.html#tour","about-us/phoenixville-employment-opportunities/":"about.html#careers",
           "phoenixville-pet-boarding/":"boarding.html","doggy-daycare/":"daycare.html","phoenixville-dog-training/":"training.html",
           "phoenixville-dog-training/boarding-school-in-kennel-training/":"training.html#boarding-school",
           "phoenixville-dog-training/private-pet-training-lessons/":"training.html#private-lessons",
           "phoenixville-pet-grooming/":"grooming.html","phoenixville-dog-care-contact/":"contact.html",
           "hsf/phoenixville-pet-boarding/":"boarding.html","hsf/phoenixville-pet-grooming/":"grooming.html","hsf/doggy-daycare/":"daycare.html","hsf/phoenixville-dog-training/":"training.html"}
    for old,new in OLD.items():
        d = os.path.join(OUT,old); os.makedirs(d, exist_ok=True)
        rel = "../"*old.count("/") + new
        with open(d+"index.html","w") as f:
            f.write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{BASE+new.split("#")[0]}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={rel}"></head><body><p>This page moved: <a href="{rel}">continue</a>.</p></body></html>')
    print("built", len(PAGES), "pages,", len(OLD), "redirects ->", OUT)

build()
