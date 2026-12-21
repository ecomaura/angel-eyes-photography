import os
R = os.path.dirname(os.path.abspath(__file__))
V = "5.0.1"
WA = "919999999999"  # WhatsApp number: country code + number
NAV = [("index","Home"),("weddings","Weddings"),("couples","Couples"),("portraits","Portraits"),("headshots","Headshots"),
       ("boudoir","Boudoir"),("about","About Me"),("testimonials","Testimonials"),("contact","Contact")]
# same photos as before; each page starts from a different one
P = [34580047,20525239,31254030,27102252,31563803,18042975,27457771,15641351,29486078,35325793,35325795]

def url(i): return f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w=1600"
def grid(start, n, cls):
    cells = "".join(f'<img src="{url(P[(start+k)%len(P)])}" alt="Angel Eyes photograph {k+1} (illustrative stock photo)"{" loading=\"lazy\"" if k>3 else ""}>' for k in range(n))
    return f'<div class="grid {cls}">{cells}</div>'

def page(key, title, body):
    li = [f'<li><a href="{k}.html"{" class=\"act\" aria-current=\"page\"" if k==key else ""}>{l}</a></li>' for k,l in NAV]
    logo = f'<a class="logo" href="index.html"><img src="assets/img/logo.png?v={V}" alt="Angel Eyes Photography"></a>'
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Angel Eyes Photography</title>
<link rel="icon" href="assets/img/favicon.svg?v={V}" type="image/svg+xml">
<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={V}"></head>
<body>
<header class="hd">{logo}<button class="burger" aria-label="Menu" aria-expanded="false">Menu</button>
<nav class="nav" aria-label="Main"><ul>{"".join(li[:5])}</ul><ul>{"".join(li[5:])}</ul></nav></header>
<main>{body}</main>
<footer><p class="brand">Angel Eyes Photography</p><p>Timeless, candid and heartfelt photography for your most cherished moments.</p>
<p><a href="tel:+919999999999">+91 99999 99999</a> &nbsp; <a href="mailto:hello@angeleyes.example">hello@angeleyes.example</a> &nbsp; Your City, India</p>
<p>© 2026 Angel Eyes Photography</p></footer>
<a class="wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a>
<script src="assets/js/main.js?v={V}" defer></script></body></html>'''

def text(title, inner): return f'<section class="txt"><h1>{title}</h1>{inner}</section>'
about = text("About Me", "<p>Honest moments, never posed. Ten years of photographing weddings, couples and the people in them.</p>") + grid(8,4,"four")
quotes = ["They made us forget the camera was even there. Every photo feels like us.",
          "Our film made the whole family cry happy tears. Worth every moment.",
          "Calm, creative and always one step ahead. Our pre-wedding shoot was a joy."]
testi = text("Testimonials", "".join(f"<blockquote><p>{q}</p><cite>Client Name</cite></blockquote>" for q in quotes)) + grid(2,4,"four")
contact = text("Contact", '<p>Tell me about your day.</p><p><a href="https://wa.me/'+WA+'">WhatsApp</a><br><a href="tel:+919999999999">+91 99999 99999</a><br><a href="mailto:hello@angeleyes.example">hello@angeleyes.example</a></p>') + grid(5,4,"four")
pages = [("index","Wedding Photography",grid(0,8,"two")),("weddings","Weddings",grid(1,12,"four")),
 ("couples","Couples",grid(2,12,"four")),("portraits","Portraits",grid(5,12,"four")),("headshots","Headshots",grid(8,12,"four")),
 ("boudoir","Boudoir",grid(3,12,"four")),("about","About Me",about),("testimonials","Testimonials",testi),
 ("contact","Contact",contact),("404","Page not found",grid(3,8,"four"))]
for k,t,b in pages: open(f"{R}/{k}.html","w").write(page(k,t,b))
