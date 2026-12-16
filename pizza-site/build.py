# Generates the 7 pages from one shared header/footer. Edit PHONE/ADDRESS below, then run: python build.py
PHONE="Restaurant phone number"; TEL="+10000000000"; ADDRESS="Restaurant address"
NAV=[("index.html","Home"),("menu.html","Menu"),("lebanese-menu.html","Lebanese Menu"),("pizza-deals.html","Pizza Deals"),("about.html","About Us"),("reviews.html","Reviews"),("location.html","Location/Hours")]
def page(file,title,body,home=False):
    links="".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    foot="".join(f'<a href="{h}">{t}</a>' for h,t in NAV[4:]+[NAV[2]])
    html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Jamals Pizza</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&family=Roboto+Mono&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css"></head><body>
<header><div class="topbar"><div class="wrap"><span>{ADDRESS}</span><span>{PHONE}</span><span>Opening hours</span></div></div>
<div class="nav"><div class="wrap"><a class="logo" href="index.html">Jamals Pizza</a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav-list">Menu</button>
<ul id="nav-list">{links}<li><a class="btn btn-call" href="tel:{TEL}">Call To Order</a></li></ul></div></div></header>
<main>{body}</main>
<footer><div class="wrap"><nav aria-label="Footer">{foot}</nav><a class="btn btn-call" href="tel:{TEL}">Call To Order</a></div></footer>
<script src="script.js"></script></body></html>'''
    open(file,"w",encoding="utf-8").write(html)
def hero(k,h,p,img,cls=""):
    return f'<section class="{("hero "+cls).strip()}"><div class="wrap"><div><p class="mono kicker">{k}</p><h1>{h}</h1><p>{p}</p><a class="btn btn-primary" href="tel:{TEL}">Call To Order</a></div><div class="photo" style="background-image:url(images/{img})">Photo: images/{img}</div></div></section>'
def cards(items,cls=""):
    return f'<div class="{("grid "+cls).strip()}">'+"".join(f'<a class="card" href="{h}"><div class="photo" style="background-image:url(images/{i})"></div><div class="body"><h3>{t}</h3><p>{d}</p></div></a>' for t,d,i,h in items)+'</div>'
def sec(k,h,p,inner,alt=""):
    cls=("block "+alt).strip()
    lead=f'<p class="lead">{p}</p>' if p else ""
    return f'<section class="{cls}"><div class="wrap"><p class="mono kicker">{k}</p><h2>{h}</h2>{lead}{inner}</div></section>'

page("index.html","Home",f'''<section class="hero-home"><div class="wrap"><p class="mono">RESTAURANT HOME</p><h1>Pizza and more</h1>
<p>Browse the menu, check out pizza deals, or give us a call to place an order.</p>
<div class="actions"><a class="btn btn-primary" href="menu.html">Browse Menu</a><a class="btn btn-secondary" href="pizza-deals.html">Pizza Deals</a></div></div></section>
<section class="block alt"><div class="wrap split"><div><p class="mono kicker">Offers</p><h2>Pizza Deals</h2><p class="lead">See current specials before you call to order.</p><a class="btn btn-secondary" href="pizza-deals.html">View Pizza Deals</a></div>
<div class="placeholder"><span class="mono">DEAL FEATURE</span>Space for a featured offer</div></div></section>
<section class="block"><div class="wrap split"><div><p class="mono kicker">Visit</p><h2>Location &amp; hours</h2><p class="lead">Find the restaurant, check hours, and place an order by phone.</p>
<dl class="info"><dt>Address</dt><dd>{ADDRESS}</dd><dt>Hours</dt><dd>Weekly opening hours</dd><dt>Phone</dt><dd>{PHONE}</dd></dl></div>
<div class="placeholder"><span class="mono">MAP / LOCATION</span>Space for the location map</div></div></section>''')

page("menu.html","Menu",hero("The menu","Pizza and more","Main dishes and gourmet pizzas to share, plus Lebanese favorites. Call to confirm items and prices.","pizza.jpg")+
 sec("Categories","Browse by category","Explore categories, then call to order.",cards([("Pizza","Classic and gourmet pizzas.","pizza.jpg","pizza-deals.html"),("Burgers","See the burger menu.","burger.jpg","menu.html"),("Chicken","See the chicken menu.","chicken.jpg","menu.html")])))

page("lebanese-menu.html","Lebanese Menu",hero("Lebanese menu","Lebanese favorites","Explore bright, savory dishes, from mezze to grills and wraps. Call to confirm items and prices.","lebanese.jpg")+
 sec("Dishes","Explore the Lebanese menu","Call to confirm the current menu and prices.",cards([("Mezze","Hummus, tabbouleh, and pita to share.","mezze.jpg","lebanese-menu.html"),("Grilled plates","Grilled meats with fresh sides.","grill.jpg","lebanese-menu.html"),("Wraps","Handheld wraps with fresh fillings.","wrap.jpg","lebanese-menu.html")])))

page("pizza-deals.html","Pizza Deals",hero("Pizza deals","Pizza night starts here","Planning a night in? Look up current deals, then call to order.","pizza.jpg","gold")+
 sec("Specials","Ways to share","These are examples. Call to confirm specials, prices, and times.",cards([("Pizza night for two","<span class='badge'>Limited time</span> A pizza and a side for two.","pizza.jpg","tel:"+TEL),("Feed the group","<span class='badge lilac'>Staff pick</span> Pizzas sized for a crowd.","pizza2.jpg","tel:"+TEL)],"two")))

page("about.html","About Us",hero("About us","More than pizza","Pizza, Lebanese favorites, and more for everyone at your table.","dough.jpg")+
 sec("Our menu","Something for the whole table","Start with a pizza to share, explore Lebanese favorites, or find something else on the menu.",cards([("Pizza","Classic and gourmet pizzas.","pizza.jpg","menu.html"),("Donairs","See the donair menu.","donair.jpg","menu.html"),("Lebanese Menu","Explore the Lebanese menu.","lebanese.jpg","lebanese-menu.html")])))

page("reviews.html","Reviews",hero("Reviews","What diners say","A place for diners to share what they think and what they'd order again.","","lilac center").replace('<div class="photo" style="background-image:url(images/)">Photo: images/</div>','')+
 sec("Community","Guest reviews","Read feedback from diners when reviews are available.",'''<div class="alert info"><span class="icon" aria-hidden="true"></span><div><strong>No reviews to display.</strong> Verified guest reviews will appear here once they are available.</div></div>
<div class="panel callout"><div><h3>Deciding what to order?</h3><p>Take a look at the menu before you call.</p></div><a class="btn btn-secondary" href="menu.html">Browse Menu</a></div>'''))

page("location.html","Location & Hours",hero("Location &amp; hours","Location &amp; hours","Find the restaurant, check opening hours, and call to place an order.","pizza.jpg")+
 sec("Visit","Plan your visit","",f'''<div class="grid two"><div class="panel"><h3>Opening hours</h3><table><tr><td>Monday-Thursday</td><td>To be confirmed</td></tr><tr><td>Friday-Saturday</td><td>To be confirmed</td></tr><tr><td>Sunday</td><td>To be confirmed</td></tr></table></div>
<div class="panel mist"><h3>Address &amp; phone</h3><dl class="info"><dt>Address</dt><dd>{ADDRESS}</dd><dt>Phone</dt><dd>{PHONE}</dd></dl></div></div>
<div class="panel callout"><div><h3>Before you visit</h3><p>Confirm opening hours and order availability directly with the restaurant.</p></div><a class="btn btn-secondary" href="menu.html">View Menu</a></div>'''))
