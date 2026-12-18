import os
from urllib.parse import quote
V = "1.0.2"
WA = "919999999999"   # WhatsApp number: country code + number, no + or spaces
PHONE, MAIL, CITY = "+91 99999 99999", "hello@angeleyes.example", "Your City, India"
R = os.path.dirname(os.path.abspath(__file__))

ICONS = {
 "arrow": '<path d="M5 12h14M12 5l7 7-7 7"/>',
 "camera": '<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/>',
 "video": '<path d="m22 8-6 4 6 4V8z"/><rect x="2" y="6" width="14" height="12" rx="2"/>',
 "heart": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
 "insta": '<rect x="2" y="2" width="20" height="20" rx="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37zM17.5 6.5h.01"/>',
 "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>', "x": '<path d="M18 6 6 18M6 6l12 12"/>',
 "star": '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>',
 "play": '<path d="M6 4l14 8-14 8z"/>', "chev": '<path d="m6 9 6 6 6-6"/>', "check": '<path d="M20 6 9 17l-5-5"/>',
}
WA_PATH = "M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"
SPRITE = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
  + ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items())
  + f'<symbol id="i-wa" viewBox="0 0 24 24" fill="currentColor"><path d="{WA_PATH}"/></symbol></defs></svg>')

def ic(n, c=""): return f'<svg class="ic {c}" aria-hidden="true"><use href="#i-{n}"/></svg>'
def wa(msg=""): return f"https://wa.me/{WA}" + (f"?text={quote(msg)}" if msg else "")
PHOTO_IDS = {"hero":34580047,"page-hero":27457771,"detail shot":27457771,"portrait":18042975,"wedding":20525239,"couple":31254030,"ritual":27102252,"details":27457771,"celebration":31563803,"film still":34580047,"film":15641351,"our team":29486078,"wedding photography":20525239,"wedding films":34580047,"pre-wedding shoots":31254030,"events & celebrations":31563803}
PHOTO_CYCLES = {"team member":[29486078,35325793,35325795]}
PHOTO_COUNTS = {}
def photo_url(label):
    key = label.strip().lower()
    if key in PHOTO_CYCLES:
        i = PHOTO_COUNTS.get(key, 0)
        PHOTO_COUNTS[key] = i + 1
        pid = PHOTO_CYCLES[key][i % len(PHOTO_CYCLES[key])]
    else:
        pid = PHOTO_IDS.get(key, PHOTO_IDS['page-hero'])
    return f'https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=1600'

def img(alt, r="r45", cap=None, x="", at=""):
    c = f'<span class="cap">{cap}</span>' if cap else ""
    return f'<div class="ph {r} {x}" {at}><img src="{photo_url(alt)}" alt="{alt} (illustrative stock photo)" width="800" height="1000" loading="lazy">{c}</div>'
def btn(t, h, k="btn-gold", a=True): return f'<a class="btn {k}" href="{h}">{t}{ic("arrow") if a else ""}</a>'
def waBtn(t="Chat on WhatsApp", m="Hello Angel Eyes! I would like to know more."): return f'<a class="btn btn-wa" href="{wa(m)}" target="_blank" rel="noopener">{ic("wa")}{t}</a>'
def head(eye, t, p="", c=False):
    return f'<div class="hd-t {"c" if c else ""} rv"><span class="eye {"c" if c else ""}">{eye}</span><h2>{t}</h2>{"<p>"+p+"</p>" if p else ""}</div>'

SERV = [("wedding-photography","camera","Wedding Photography","Candid, timeless coverage of every ritual, rhythm and quiet glance."),
        ("wedding-films","video","Wedding Films","Cinematic highlight reels and full-length films that feel like a memory."),
        ("pre-wedding","heart","Pre-Wedding Shoots","Relaxed, story-led sessions at places that mean something to you."),
        ("events","users","Events & Celebrations","Engagements, receptions and milestones documented with care.")]
NAV = [("index","Home"),("about","About"),("portfolio","Portfolio"),("films","Films"),("services","Services"),("contact","Contact")]

def shell(page, title, desc, body):
    nav = ""
    for k, l in NAV:
        a = ' class="act"' if k == page else ""
        if k == "services":
            sub = "".join(f'<li><a href="services.html#{s}">{t}</a></li>' for s, _, t, _ in SERV)
            nav += f'<li class="dd"><a href="services.html"{a}>Services{ic("chev")}</a><ul>{sub}</ul></li>'
        else: nav += f'<li><a href="{k}.html"{a}>{l}</a></li>'
    nav += f'<li class="m-only"><a class="btn btn-gold" href="contact.html" style="font:500 .95rem var(--sans);margin-top:16px">Get in Touch</a></li>'
    foot = "".join(f'<li><a href="{k}.html">{l}</a></li>' for k, l in NAV)
    fs = "".join(f'<li><a href="services.html#{s}">{t}</a></li>' for s, _, t, _ in SERV)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title} | Angel Eyes Photography</title><meta name="description" content="{desc}"><meta name="theme-color" content="#0d0b09">
<link rel="icon" href="assets/img/favicon.svg?v={V}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Inter:wght@400;500&display=swap" rel="stylesheet">
<script>document.documentElement.classList.add("js")</script>
<link rel="stylesheet" href="assets/css/style.css?v={V}"></head>
<body data-wa="{WA}">{SPRITE}<i class="bar"></i>
<header class="hd"><div class="wrap">
<a class="logo" href="index.html" aria-label="Angel Eyes Photography home"><img src="assets/img/logo.svg?v={V}" alt="Angel Eyes Photography" width="162" height="40"></a>
<nav class="nav" aria-label="Main"><ul>{nav}</ul></nav>
<a class="btn btn-ghost hd-cta" href="contact.html">Get in Touch{ic("arrow")}</a>
<button class="burger" aria-label="Menu" aria-expanded="false">{ic("menu","m")}{ic("x","x")}</button></div></header>
<main>{body}</main>
<footer class="ft"><div class="wrap"><div class="ft-g">
<div><img src="assets/img/logo.svg?v={V}" alt="Angel Eyes Photography" width="162" height="40" style="height:44px;width:auto"><p>Timeless, candid and heartfelt photography and films for your most cherished moments.</p>
<div class="soc"><a href="#" aria-label="Instagram">{ic("insta")}</a><a href="{wa()}" target="_blank" rel="noopener" aria-label="WhatsApp">{ic("wa")}</a><a href="mailto:{MAIL}" aria-label="Email">{ic("mail")}</a></div></div>
<div><h4>Explore</h4><ul>{foot}</ul></div><div><h4>Services</h4><ul>{fs}</ul></div>
<div><h4>Contact</h4><ul><li><a href="tel:{PHONE.replace(" ","")}">{PHONE}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><span style="color:var(--mut)">{CITY}</span></li></ul></div>
</div><div class="copy"><span>&copy; 2026 Angel Eyes Photography. All rights reserved.</span><span>Version {V}</span></div></div></footer>
<a class="wa" href="{wa("Hello Angel Eyes! I would like to enquire about your services.")}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ic("wa")}</a>
<script src="assets/js/main.js?v={V}" defer></script></body></html>'''

def pghero(eye, t, p):
    return f'<section class="pg-hero"><div class="hero-bg" data-par><i style="background-image:url({photo_url("hero")})"></i></div><div class="wrap"><span class="eye c up">{eye}</span><h1 class="up" style="--d:.1s;font-size:clamp(2.6rem,8vw,4.6rem)">{t}</h1><p class="up" style="--d:.2s">{p}</p></div></section>'

def stats(): return '<div class="stats">' + ''.join(f'<div class="stat"><b data-count="{n}" data-suf="{s}" {"data-dec=1" if d else ""}>0</b><span>{l}</span></div>' for n, s, d, l in [(10,"+",0,"Years of Experience"),(500,"+",0,"Weddings Captured"),(150,"+",0,"Pre-Wedding Stories"),(4.9,"/5",1,"Client Rating")]) + '</div>'

def cards(): return ''.join(f'<a class="card" href="services.html#{s}">{ic(i)}<h3>{t}</h3><p>{d}</p></a>' for s, i, t, d in SERV)

# ---------- pages ----------
home = f'''
<section class="hero"><div class="hero-bg" data-par><i style="background-image:url({photo_url("page-hero")})"></i></div>
<div class="wrap" style="flex:1;display:flex;flex-direction:column"><div class="hero-in">
<span class="eye up">Wedding Photography &amp; Films</span><h1 class="up" style="--d:.12s">Capturing Love Stories</h1>
<p class="up" style="--d:.24s">Timeless, candid and heartfelt photography for your most cherished moments.</p>
<div class="row up" style="--d:.36s">{btn("View Portfolio","portfolio.html")}{btn("Our Services","services.html","btn-ghost",False)}</div></div>
<div class="up" style="--d:.5s">{stats()}</div></div></section>
<div class="mq" aria-hidden="true"><div>{"".join(f"<span>{w}</span>" for w in ["Candid","Cinematic","Timeless","Heartfelt","Honest","Destination","Traditional","Editorial"]*2)}</div></div>
<section class="sec light"><div class="wrap split">
<div class="stack rv"><div class="ph a">{img("Detail shot","r11")[img("Detail shot","r11").index("<img"):-6]}</div><div class="ph b">{img("Portrait","r11")[img("Portrait","r11").index("<img"):-6]}</div></div>
<div class="rv" style="--d:.15s"><span class="eye">About Us</span><h2>More Than Just Photography</h2><p style="margin-top:18px;max-width:480px">A team of passionate storytellers dedicated to capturing real emotions, honest moments and timeless memories through photography and films.</p><a class="lnk" href="about.html">Know Our Story{ic("arrow")}</a></div></div></section>
<section class="sec"><div class="wrap">{head("Our Services","Crafted for every chapter of your story","From the first shoot to the final farewell, we are there for every moment that matters.",True)}<div class="grid stg">{cards()}</div></div></section>
<section class="sec dark2"><div class="wrap">{head("Portfolio","Moments we have been lucky to witness","A glimpse of recent weddings, pre-wedding shoots and celebrations.",True)}
<div class="mas stg">{img("Wedding","r45","Wedding")}{img("Couple","r11","Pre-Wedding")}{img("Ritual","r34","Ceremony")}{img("Details","r11","Details")}{img("Celebration","r45","Celebration")}{img("Portrait","r34","Portrait")}</div>
<div class="row" style="justify-content:center">{btn("View Full Portfolio","portfolio.html")}</div></div></section>
<section class="sec"><div class="wrap split"><div class="rv"><span class="eye">Wedding Films</span><h2>Watch your day, all over again</h2><p style="margin-top:18px;max-width:480px">Cinematic films with real laughter, tears and the sounds of your day, edited into a story you will replay for years.</p>{btn("Watch Our Films","films.html","btn-gold")}</div>
<div class="rv" style="--d:.15s">{img("Film still","r169","",x="",at="")[:-6]}<span class="play">{ic("play")}</span></div></div></div></section>
<section class="sec light"><div class="wrap">{head("How It Works","From hello to heirloom","Four simple steps, so you can enjoy your day while we handle the rest.",True)}
<div class="grid stg">{"".join(f'<div class="step"><b>{i+1}</b><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate([("Say hello","Share your date and vision over a quick WhatsApp chat or call."),("Plan together","We learn your story, rituals and must-have moments."),("We capture","Unobtrusive, candid coverage so everyone stays natural."),("You relive","Receive edited photos and films, beautifully delivered.")]))}</div></div></section>
<section class="sec"><div class="wrap">{head("Kind Words","Loved by our couples","",True)}<div class="grid stg">{"".join(f'<div class="card"><div class="stars">{ic("star")*5}</div><p style="color:var(--cream)">{q}</p><div style="margin-top:20px;font-weight:500">{n}<small style="display:block;color:var(--mut);font-weight:400">{w}</small></div></div>' for q,n,w in [("They made us forget the camera was even there. Every photo feels like us.","Client Name","Wedding, City"),("Our film made the whole family cry happy tears. Worth every moment.","Client Name","Wedding Film, City"),("Calm, creative and always one step ahead. Our pre-wedding shoot was a joy.","Client Name","Pre-Wedding, City")])}</div></div></section>
<section class="sec cta"><div class="wrap rv"><span class="eye c">Let's Talk</span><h2>Ready to tell your love story?</h2><p>Message us on WhatsApp for dates, packages and ideas. We reply quickly.</p><div class="row">{waBtn()}{btn("Send an Enquiry","contact.html","btn-ghost")}</div></div></section>'''

about = pghero("About Us", "More Than Just Photography", "A team of passionate storytellers dedicated to real emotions and timeless memories.") + f'''
<section class="sec light"><div class="wrap split"><div class="rv">{img("Our team","r45")}</div><div class="rv" style="--d:.15s"><span class="eye">Our Story</span><h2>Ten years of chasing honest moments</h2><p style="margin-top:18px">Angel Eyes began with a single camera and a belief that the best photographs are never posed. Over a decade and hundreds of weddings, we have learned to stay quiet, watch closely and be ready for the glance, the laugh, the tear.</p><p style="margin-top:14px">Today our small team of photographers and filmmakers works together so every couple gets a complete, consistent story.</p>{btn("Plan Your Day","contact.html")}</div></div></section>
<section class="sec"><div class="wrap">{head("What We Believe","Our values","",True)}<div class="grid stg">{"".join(f'<div class="card">{ic(i)}<h3>{t}</h3><p>{d}</p></div>' for i,t,d in [("heart","Candid first","We document what happens rather than direct it."),("camera","Crafted detail","Light, framing and colour are considered in every frame."),("users","Personal","Small team, one point of contact, no surprises."),("video","Timeless","Edits that will still feel right in twenty years.")])}</div></div></section>
<section class="sec dark2"><div class="wrap">{head("The Team","The people behind the lens","",True)}<div class="grid stg">{"".join(f'<div>{img("Team member","r34")}<h3 style="margin-top:16px">{n}</h3><p>{r}</p></div>' for n,r in [("Team Member","Lead Photographer"),("Team Member","Cinematographer"),("Team Member","Editor")])}</div></div></section>
<section class="sec light"><div class="wrap">{stats().replace("var(--line)","rgba(26,22,18,.15)")}</div></section>'''

pf_items = [("wedding","Wedding","r45"),("pre","Pre-Wedding","r11"),("wedding","Ceremony","r34"),("events","Celebration","r11"),("details","Details","r45"),("pre","Golden Hour","r34"),("wedding","Portrait","r45"),("events","Reception","r11"),("details","Jewellery","r34"),("pre","Together","r11"),("wedding","Vows","r45"),("events","Family","r34")]
portfolio = pghero("Portfolio","Our Work","A glimpse of real stories we have been trusted with.") + f'''
<section class="sec"><div class="wrap"><div class="chips rv">{"".join(f'<button class="chip {"on" if f=="all" else ""}" data-f="{f}">{l}</button>' for f,l in [("all","All"),("wedding","Weddings"),("pre","Pre-Wedding"),("events","Events"),("details","Details")])}</div>
<div class="mas">{"".join(img(c,r,c,at=f'data-cat="{k}"') for k,c,r in pf_items)}</div></div></section>
<section class="sec cta"><div class="wrap rv"><h2>Like what you see?</h2><p>Tell us about your date and we will share full galleries.</p><div class="row">{waBtn()}</div></div></section>'''

films = pghero("Films","Wedding Films","Cinematic stories with real sound, real emotion and real people.") + f'''
<section class="sec"><div class="wrap"><div class="grid stg" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))">{"".join(f'<div>{img("Film","r169","")[:-6]}<span class="play">{ic("play")}</span></div><h3 style="margin:-4px 0 0">{t}</h3></div>'.replace('<div><div class="ph','<div class="film"><div class="ph',1) for t in ["Wedding Highlight Film","Pre-Wedding Story","Teaser Reel","Full-Length Wedding Film"])}</div></div></section>
<section class="sec cta"><div class="wrap rv"><h2>Want to see a full film?</h2><p>Ask us on WhatsApp and we will share sample films for your style of wedding.</p><div class="row">{waBtn("Request Sample Films","Hello Angel Eyes! Please share sample wedding films.")}</div></div></section>'''
films = films.replace('<div class="film"><div class="ph','<div><div class="ph')

DET = {"wedding-photography":["Full-day candid coverage","Second shooter on request","Edited gallery with online sharing","Premium printed albums"],
 "wedding-films":["Cinematic highlight film","Full-length ceremony film","Drone coverage where permitted","Licensed music and sound design"],
 "pre-wedding":["Location and styling guidance","Outfit change planning","60-90 minute relaxed session","Edited hi-res gallery"],
 "events":["Engagements and receptions","Birthdays and anniversaries","Flexible hourly coverage","Fast-turnaround highlights"]}
svc = pghero("Services","What We Offer","Photography and films tailored to your celebration.")
for i, (s, ico, t, d) in enumerate(SERV):
    svc += f'<section class="sec {"light" if i%2==0 else ""}" id="{s}"><div class="wrap split {"rev" if i%2 else ""}"><div class="rv">{img(t,"r43")}</div><div class="rv" style="--d:.15s">{ic(ico,"")[:-6].replace("class=\"ic \"","class=\"ic\" style=\"width:40px;height:40px;color:var(--gold)\"")}</svg><h2 style="margin-top:14px">{t}</h2><p style="margin-top:14px">{d}</p><ul class="list">{"".join(f"<li>{ic("check")}{x}</li>" for x in DET[s])}</ul>{waBtn("Enquire on WhatsApp","Hello Angel Eyes! I would like to enquire about "+t+".")}</div></div></section>'
svc += f'''<section class="sec dark2"><div class="wrap">{head("Packages","Choose your coverage","Every package is customised. Message us for a tailored quote.",True)}<div class="grid stg">{"".join(f'<div class="card price {"hot" if h else ""}"><h3>{n}</h3><p style="margin:8px 0 22px">{p}</p><ul class="list">{"".join(f"<li>{ic("check")}{x}</li>" for x in l)}</ul>{waBtn("Get a Quote","Hello Angel Eyes! I am interested in the "+n+" package.")}</div>' for n,p,l,h in [("Essential","For intimate celebrations",["1 photographer","6 hours coverage","Edited gallery"],0),("Signature","Our most loved package",["Photo + film team","Full-day coverage","Highlight film","Premium album"],1),("Royal","Multi-day weddings",["Full crew","Multi-day coverage","Feature film + teaser","Drone and albums"],0)])}</div></div></section>'''

contact = pghero("Contact","Let's Create Together","Tell us about your day. We usually reply within a few hours.") + f'''
<section class="sec"><div class="wrap split" style="align-items:start"><div class="rv"><span class="eye">Get in Touch</span><h2>Say hello</h2><p style="margin:16px 0 20px">Message us directly on WhatsApp or fill the form and it opens a ready-to-send chat.</p>{waBtn()}
<div style="margin-top:26px"><div class="info">{ic("phone")}<div><b>Call</b><a href="tel:{PHONE.replace(" ","")}">{PHONE}</a></div></div><div class="info">{ic("mail")}<div><b>Email</b><a href="mailto:{MAIL}">{MAIL}</a></div></div><div class="info">{ic("pin")}<div><b>Studio</b><span>{CITY}</span></div></div><div class="info" style="border:0">{ic("insta")}<div><b>Instagram</b><a href="#">@angeleyes.photography</a></div></div></div></div>
<form class="card form rv" id="wa-form" style="--d:.15s"><h3>Send an enquiry</h3>
<label>Your name<input name="name" required autocomplete="name"></label>
<div class="two"><label>Phone<input name="phone" type="tel" required autocomplete="tel"></label><label>Event date<input name="date" type="date"></label></div>
<label>Event type<select name="type"><option>Wedding</option><option>Pre-Wedding</option><option>Wedding Film</option><option>Event / Celebration</option></select></label>
<label>Message<textarea name="msg" placeholder="Tell us about your day"></textarea></label>
<button class="btn btn-wa" type="submit">{ic("wa")}Send via WhatsApp</button></form></div></section>'''

pages = {"index":("Wedding Photography & Films","Timeless, candid and heartfelt wedding photography and films.",home),
 "about":("About","The story and team behind Angel Eyes Photography.",about),
 "portfolio":("Portfolio","Wedding, pre-wedding and event photography portfolio.",portfolio),
 "films":("Films","Cinematic wedding films and highlight reels.",films),
 "services":("Services","Wedding photography, films, pre-wedding shoots and events.",svc),
 "contact":("Contact","Enquire about your wedding on WhatsApp, call or email.",contact)}
for k, (t, d, b) in pages.items(): open(f"{R}/{k}.html", "w").write(shell(k, t, d, b))
open(f"{R}/404.html", "w").write(shell("", "Page not found", "Page not found.", f'<section class="sec cta" style="min-height:100svh;display:grid;place-items:center"><div class="wrap"><h1>404</h1><p style="margin:16px auto 28px">This page could not be found.</p>{btn("Back to Home","index.html")}</div></section>'))

os.makedirs(f"{R}/assets/img", exist_ok=True)
W = lambda n, s: open(f"{R}/assets/img/{n}", "w").write(s)
W("placeholder.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1000" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a2c20"/><stop offset="1" stop-color="#1a130e"/></linearGradient></defs><rect width="800" height="1000" fill="url(#g)"/><g transform="translate(360 460) scale(3.3)" fill="none" stroke="#c9a06a" stroke-opacity=".55" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/></g></svg>')
W("hero.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice"><defs><radialGradient id="g" cx=".7" cy=".4" r=".8"><stop offset="0" stop-color="#6b4a2f"/><stop offset=".55" stop-color="#2b1f16"/><stop offset="1" stop-color="#0d0b09"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#g)"/></svg>')
W("logo.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 64"><rect x="2" y="10" width="1.5" height="44" fill="#c9a06a"/><text x="20" y="35" font-family="Georgia,\'Times New Roman\',serif" font-size="24" letter-spacing="4" fill="#f4efe9">ANGEL EYES</text><text x="22" y="53" font-family="Arial,sans-serif" font-size="9" letter-spacing="6" fill="#f4efe9">PHOTOGRAPHY</text></svg>')
W("favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#0d0b09" stroke="#c9a06a" stroke-width="2"/><text x="32" y="40" text-anchor="middle" font-family="Georgia,serif" font-size="24" fill="#c9a06a">AE</text></svg>')
open(f"{R}/.nojekyll", "w").write("")
