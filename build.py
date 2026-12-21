import os
R = os.path.dirname(os.path.abspath(__file__))
V = "4.0.0"
WA = "919999999999"  # WhatsApp number: country code + number
NAV = [("index","Home"),("about","About"),("portfolio","Portfolio"),("films","Films"),("services","Services"),("contact","Contact")]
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
<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={V}"></head>
<body>
<header class="hd">{logo}<button class="burger" aria-label="Menu" aria-expanded="false">Menu</button>
<nav class="nav" aria-label="Main"><ul>{"".join(li[:3])}</ul><ul>{"".join(li[3:])}</ul></nav></header>
<main>{body}</main>
<a class="wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a>
<script src="assets/js/main.js?v={V}" defer></script></body></html>'''

pages = [("index","Wedding Photography & Films",grid(0,8,"two")),
 ("about","About",grid(8,12,"four")),("portfolio","Portfolio",grid(1,16,"four")),
 ("films","Films",grid(7,12,"four")),("services","Services",grid(2,12,"four")),
 ("contact","Contact",grid(5,12,"four")),("404","Page not found",grid(3,8,"four"))]
for k,t,b in pages: open(f"{R}/{k}.html","w").write(page(k,t,b))
