# Builds index.html and the legal pages. Edit the text here, then run: python gen.py
# Empty details below are left off the pages. Fill them in when the client confirms.
V="10"
DOCTOR="Dr. Rajitha Sekhar"; HOUSE="Vadasseril"; ROLE="Retd. Govt. Medical Officer"
EMAIL=""      # email address
REG="6320"        # practitioner registration number
KEEP=""       # how long booking messages are kept, e.g. "12 months"
CANCEL=""     # cancellation terms, one or two sentences
SITE="https://dhanwathari-madam-ayurveda-vaidyasala.github.io/"
UPDATED="25 December 2026"
NAME="Dhanwathari Madam Ayurveda Vaidyasala"
ADDR="Vettathumukku, Muthukulam South, Kayamkulam, Kerala 690506"
# id, Malayalam, English, what it is, photo description
T=[("nasyam","നസ്യം","Nasyam","Drops of medicated oil placed in the nostrils. Traditionally used for the head and sinuses.","A dropper lifted from an amber oil bottle"),
("abhyangam","അഭ്യംഗം","Abhyangam","A full-body massage with warm oil, given with long, steady strokes. Traditionally used to relax and rejuvenate.","Hands massaging oil into a person’s back"),
("udvarthanam","ഉദ്വർത്തനം","Udvarthanam","A massage with herbal powder rubbed over the body. Traditionally used after days of tiredness and heaviness.","Yellow herbs being ground by hand on a stone"),
("dhara","ധാര","Dhara","Warm oil poured over the body in a steady flow. Traditionally used to calm the body and mind.","Golden oil pouring from a brass jug into a carved bowl"),
("kizhi","കിഴി","Kizhi","Warm cloth pouches of herbs pressed along the body. Traditionally used for tired, aching muscles.","Herbal pouches pressed on a person’s back"),
("sirodhara","ശിരോധാര","Sirodhara","A thin, continuous stream of oil on the forehead while you lie still. Traditionally used for deep rest.","A copper vessel hanging above a person’s forehead during Sirodhara"),
("steam","ആവിക്കുളി","Steam bath","Warm herbal steam around the body, often taken after an oil massage. Traditionally used to help you sweat and unwind.","Steam rising from a pot of hot water"),
("navarakizhi","ഞവരക്കിഴി","Navarakizhi","Pouches of navara rice cooked in milk and herbs, pressed over the body. Traditionally used to nourish and strengthen.","A warm cloth pouch pressed on a person’s shoulder")]
WA='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2Zm0 18.200a8.200 8.200 0 0 1-4.200-1.150l-.3-.18-3.080.81.82-3-.2-.31A8.200 8.200 0 1 1 12 20.200Zm4.500-6.140c-.25-.12-1.460-.72-1.680-.8-.23-.08-.39-.12-.56.13-.16.24-.64.8-.78.960-.14.17-.29.19-.53.060a6.700 6.700 0 0 1-3.340-2.920c-.25-.43.25-.4.720-1.340.08-.16.04-.3-.02-.42l-.76-1.830c-.2-.48-.4-.41-.56-.42h-.47a.9.9 0 0 0-.66.31 2.760 2.760 0 0 0-.86 2.050c0 1.210.88 2.380 1 2.540.13.17 1.740 2.660 4.220 3.730 1.570.68 2.180.73 2.970.62.48-.07 1.460-.6 1.670-1.180.2-.58.2-1.070.14-1.180-.06-.1-.22-.16-.47-.29Z"/></svg>'
PH='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.600 10.800a15 15 0 0 0 6.600 6.600l2.200-2.200a1 1 0 0 1 1-.25 11.400 11.400 0 0 0 3.600.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.500a1 1 0 0 1 1 1c0 1.250.2 2.450.57 3.570a1 1 0 0 1-.25 1.020Z"/></svg>'
def swap(a,b):  # two stacked icons that crossfade
    p=lambda d:f'<svg viewBox="0 0 24 24"><path d="{d}"/></svg>'
    return f'<span class="swap" aria-hidden="true">{p(a)}{p(b)}</span>'
PLUS="M12 5v14M5 12h14"; TICK="M5 12.500l4.500 4.500L19 7.500"; CROSS="M6 6l12 12M18 6L6 18"
WAL="https://wa.me/919446443088"
MAPQ="Dhanwathari+Madam+Ayurveda+Vaidyasala+Muthukulam+South+690506"
MAP=f"https://www.google.com/maps/search/?api=1&amp;query={MAPQ}"
LEAF='<svg viewBox="0 0 40 30" aria-hidden="true"><g fill="currentColor"><path d="M20 0c5 6 6 14 0 24-6-10-5-18 0-24Z"/><path d="M2 10c8 0 14 5 16 16C8 26 3 20 2 10Z"/><path d="M38 10c-8 0-14 5-16 16 10 0 15-6 16-16Z"/></g></svg>'

def page(title,desc,body,home=False,url=""):
    h="" if home else "index.html"
    links=f'<a href="{h}#treatments">Treatments</a><a href="{h}#visit">Packages</a><a href="{h}#contact">Contact</a>'
    extra=f'''<link rel="preload" as="image" href="media/hero.webp" imagesrcset="media/hero-s.webp 560w, media/hero.webp 853w" imagesizes="(max-width:820px) 62vw, 34vw" type="image/webp">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"HealthAndBeautyBusiness","name":"{NAME}","url":"{SITE}","image":"{SITE}media/share.jpg","telephone":["+919446443088","+919847162261"],"address":{{"@type":"PostalAddress","streetAddress":"Vettathumukku, Muthukulam South","addressLocality":"Kayamkulam","addressRegion":"Kerala","postalCode":"690506","addressCountry":"IN"}},"employee":{{"@type":"Person","name":"{DOCTOR}","jobTitle":"Ayurveda doctor, {ROLE}"}}}}</script>''' if home else ''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0d2e1e">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE}media/share.jpg">
<meta property="og:url" content="{SITE}{url}">
<link rel="canonical" href="{SITE}{url}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/la-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css?v={V}">
<script>document.documentElement.classList.add('js')</script>
{extra}
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="top">
  <a class="brand" href="{h or '#main'}">{LEAF}<span>Dhanwathari Madam</span></a>
  <nav class="wide" aria-label="Main">{links}</nav>
  <a class="top-call" href="tel:+919847162261">{PH}<span>Call 98471 62261</span></a>
  <button type="button" class="menu-b" id="menuB" aria-expanded="false" aria-controls="menu" aria-label="Open menu">{swap("M4 8h16M4 16h16",CROSS)}</button>
  <nav class="menu" id="menu" aria-label="Phone menu" hidden>{links}</nav>
</header>
<main id="main" tabindex="-1">
{body}
</main>
<footer>
  <div class="wrap foot">
    <div><strong>{NAME}</strong><address>{ADDR}</address></div>
    <p><a href="tel:+919847162261">98471 62261</a> <a href="{WAL}" target="_blank" rel="noopener">WhatsApp 94464 43088</a></p>
    <nav aria-label="Legal"><a href="privacy.html">Privacy policy</a><a href="terms.html">Terms</a><a href="cookies.html">Cookies</a></nav>
    <p class="small">Treatments here are for general wellbeing and do not replace medical care. Photos show the type of treatment and are not of our clinic or guests.</p>
  </div>
</footer>
<div class="bar"><a href="tel:+919847162261">{PH}Call</a><a href="{WAL}" target="_blank" rel="noopener">{WA}WhatsApp</a></div>
<section class="consent" id="consent" aria-label="Cookie choice" hidden>
  <p>We use no tracking. May we load Google Maps, which can set its own cookies? <a href="cookies.html">Cookie policy</a></p>
  <div><button type="button" data-consent="no">Decline</button><button type="button" data-consent="yes">Accept</button></div>
</section>
<script src="page.js?v={V}" defer></script>
</body>
</html>
'''

def img(n,alt,sizes,w=640,h=800,big=640,small=360):
    return f'<img src="media/{n}.webp" srcset="media/{n}-s.webp {small}w, media/{n}.webp {big}w" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">'
cards="".join(f'''
      <li class="card" data-t="{n}">
        <div class="pic">{img(i,a,"(max-width:820px) 46vw, 23vw")}</div>
        <h3><button type="button" class="open"><span class="ml" lang="ml">{m}</span><span class="en">{n}</span></button></h3>
        <p class="d">{d}</p>
        <button type="button" class="add" data-add="{n}" aria-pressed="false" aria-label="Add {n} to my visit">{swap(PLUS,TICK)}</button>
      </li>''' for i,m,n,d,a in T)
chips="".join(f'<label class="chip"><input type="checkbox" name="t" value="{n}"><span>{n}</span></label>' for _,_,n,_,_ in T)
days="".join(f'<label><input type="radio" name="d" value="{v}"{" checked" if not v else ""}><span>{l}</span></label>' for v,l in (("3","3"),("5","5"),("7","7"),("14","14"),("","Not sure")))

home=f'''  <section class="hero">
    <div class="hero-t">
      <h1>Dhanwathari Madam</h1>
      <p class="hero-sub">Ayurveda Vaidyasala at Vettathumukku, Muthukulam South</p>
      <p class="hero-dr"><strong>{DOCTOR}</strong><br>{ROLE}, <span class="nb">Reg. No. {REG}</span></p>
      <div class="hero-act">
        <a class="btn" id="magnet" href="{WAL}" target="_blank" rel="noopener">{WA}Book on WhatsApp</a>
        <a class="btn ghost" href="#treatments">See treatments</a>
      </div>
      <p class="greet" id="greet" hidden>Happy New Year 2027. We wish you health, balance and lasting wellness.</p>
    </div>
    <div class="hero-p"><img src="media/hero.webp" srcset="media/hero-s.webp 560w, media/hero.webp 853w" sizes="(max-width:820px) 62vw, 34vw" width="853" height="1280" alt="Sirodhara: oil flowing from a copper vessel with marigolds onto a person’s forehead" fetchpriority="high"></div>
    <div class="hero-v"><video id="oil" src="media/oil.mp4" poster="media/oil.webp" width="480" height="656" muted loop playsinline preload="none" aria-label="Warm oil poured slowly onto a person’s back"></video>
      <button type="button" id="oilB" aria-label="Play video" hidden>{swap("M8 5.500v13l10.500-6.500z","M8.500 6v12M15.500 6v12")}</button></div>
  </section>

  <section class="wrap sec" id="treatments">
    <h2>Eight treatments, from warm oil to medicated rice</h2>
    <p class="lead">Tap a photo to read about it. Add the ones you like to your visit.</p>
    <ul class="cards">{cards}
    </ul>
  </section>

  <section class="visit" id="visit">
    <div class="wrap sec visit-g">
      <div>
        <h2>Plan your visit</h2>
        <p class="lead">Packages run for 3, 5, 7 or 14 days, with Karkidaka Chikitsa in the monsoon. Choose what you have in mind and send it on WhatsApp.</p>
        <form id="plan" action="{WAL}" method="get" target="_blank" novalidate>
          <fieldset><legend>How many days?</legend><div class="days"><i aria-hidden="true"></i>{days}</div></fieldset>
          <fieldset><legend>Which treatments?</legend><div class="chips">{chips}</div></fieldset>
          <div class="note">
            <p class="note-h">Your message</p>
            <p id="msg" aria-live="polite">Hello, I would like to book a visit. Which dates are available?</p>
            <input type="hidden" name="text" id="text" value="Hello, I would like to book a visit. Which dates are available?">
          </div>
          <label class="agree"><input type="checkbox" id="agree" required aria-describedby="err"><span>I agree to the <a href="privacy.html">Privacy policy</a> and <a href="terms.html">Terms</a>.</span></label>
          <p class="err" id="err" role="alert"></p>
          <button class="btn dark" id="send">{WA}Send on WhatsApp</button>
          <p class="done" id="done" role="status"></p>
        </form>
      </div>
      <aside class="care">
        <div class="mask">{img("herbs","Dried herbs and flowers in a stone mortar","(max-width:820px) 92vw, 38vw",1260,840,1100,640)}</div>
        <h2>Consult {DOCTOR}</h2>
        <p class="dr">{HOUSE}<br>{ROLE}<br>Reg. No. {REG}</p>
        <p>Not sure what you need? Start with a consultation. We also offer:</p>
        <ul><li>Panchakarma therapy</li><li>Rejuvenation therapies</li><li>Detox and cleansing</li><li>Stress relief</li></ul>
        <a class="link" href="{WAL}?text=Hello%2C%20I%20would%20like%20to%20book%20a%20consultation." target="_blank" rel="noopener">Ask for a consultation</a>
      </aside>
    </div>
  </section>

  <section class="contact" id="contact">
    <div class="c-t">
      <h2>Come and see us</h2>
      <address>Vettathumukku, Muthukulam South<br>Kayamkulam, Kerala 690506</address>
      <p class="c-dr">{DOCTOR}, {ROLE}</p>
      <a class="num" href="{WAL}" target="_blank" rel="noopener" aria-label="WhatsApp 94464 43088">{WA}94464 43088</a>
      <a class="num" href="tel:+919847162261" aria-label="Call 98471 62261">{PH}98471 62261</a>
    </div>
    <div class="map" id="map" data-src="https://www.google.com/maps?q={MAPQ}&amp;output=embed">
      <p>The map comes from Google and may set cookies.</p>
      <button type="button" class="btn ghost" id="mapB">Show the map</button>
      <a class="link" href="{MAP}" target="_blank" rel="noopener">Open in Google Maps</a>
    </div>
  </section>

  <dialog id="dlg" aria-labelledby="dT">
    <div class="sheet">
      <div class="grab" aria-hidden="true"></div>
      <div class="dpic"><img id="dI" alt="" width="640" height="800"></div>
      <div class="dt">
        <h2 id="dT"><span class="ml" lang="ml"></span><span class="en"></span></h2>
        <p id="dD"></p>
        <button type="button" class="btn dark" id="dA" aria-pressed="false">{swap(PLUS,TICK)}<span>Add to my visit</span></button>
      </div>
      <button type="button" class="x" id="dX" aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{CROSS}"/></svg></button>
    </div>
  </dialog>'''

line=lambda k,v: f'<br>{k}: {v}' if v else ''
WHO=f'''<h2>Who we are</h2><p>{NAME}<br>{ADDR}<br>Phone: <a href="tel:+919847162261">98471 62261</a>, WhatsApp: <a href="{WAL}" target="_blank" rel="noopener">94464 43088</a>{line('Email',EMAIL)}{line('Doctor',f'{DOCTOR}, {HOUSE}, {ROLE}')}{line('Registration number',REG)}</p>'''
def legal(t,b): return f'<article class="wrap legal"><h1>{t}</h1><p class="upd">Last updated {UPDATED}</p>{b}</article>'
privacy=legal("Privacy policy",f'''{WHO}
<h2>What this website collects</h2><p>This website does not store your name, phone number or health details. The visit planner writes a message on your own device. Nothing reaches us until you press Send in WhatsApp.</p>
<h2>When you contact us</h2><p>If you message or call, we receive your phone number, your WhatsApp profile name and what you tell us. We use it only to answer you, arrange your visit and plan your treatment. Please share health details with us in person or by phone where you can.</p>
<h2>Other companies involved</h2><ul><li>WhatsApp carries your messages under its own privacy policy.</li><li>GitHub Pages hosts this website. It records technical details such as your IP address for security.</li><li>Google Maps loads only if you allow it. It then receives your IP address and may set cookies.</li></ul>
<h2>Analytics and advertising</h2><p>We use none. If this changes, we will update this page and ask for your consent first.</p>
<h2>How long we keep messages</h2><p>{f'We keep booking messages for {KEEP}, then delete them, unless the law requires us to keep a record.' if KEEP else 'Contact us to ask what we hold about you or to have your messages deleted.'}</p>
<h2>Your rights</h2><p>Under India’s Digital Personal Data Protection Act, 2023, you can ask to see, correct or erase your personal data, withdraw your consent, and raise a complaint. Contact us using the details above. If we do not resolve it, you can approach the Data Protection Board of India.</p>
<h2>Children</h2><p>If the visit is for someone under 18, a parent or guardian should contact us.</p>''')
terms=legal("Terms and conditions",f'''{WHO}
<h2>Using this website</h2><p>This website gives general information about our treatments. It is not medical advice, a diagnosis or a promise of any result.</p>
<h2>Before your treatment</h2><p>Tell us about any illness, allergy, injury, pregnancy, recent surgery or medicine you take. Some treatments may not suit you. Do not stop prescribed medicine without asking your doctor. In an emergency, call 112 or go to the nearest hospital.</p>
<h2>Bookings and prices</h2><p>A message from this website is a request, not a confirmed booking. Your visit is confirmed when we reply with a date. We tell you the price before treatment starts. This website takes no payments.</p>
<h2>Cancelling or changing a visit</h2><p>{CANCEL or 'Please call us as early as you can if you need to change or cancel your visit.'}</p>
<h2>Photos and content</h2><p>Photos and video come from Pexels and Pixabay under their free licences. They show the type of treatment, not our clinic, staff or guests. Please do not copy our text or logo without permission.</p>
<h2>Complaints and law</h2><p>Please contact us first so we can put things right. These terms follow the laws of India, and the courts in Kerala have jurisdiction. Nothing here limits your rights under the Consumer Protection Act, 2019.</p>''')
cookies=legal("Cookie policy",f'''<h2>What we store</h2><p>This website sets no cookies and has no tracking. It saves one item in your browser, called <code>dm-maps</code>, to remember your choice below.</p>
<h2>Google Maps</h2><p>The map on our contact section comes from Google. If you allow it, Google receives your IP address and may set its own cookies. If you decline, you can still open the location in Google Maps with a link.</p>
<h2>Your choice</h2>
<label class="tog"><input type="checkbox" role="switch" id="tog"><i aria-hidden="true"></i><span>Load Google Maps on this website</span></label>
<p id="togS" role="status"></p>
<h2>Contact</h2><p>Questions about cookies: <a href="tel:+919847162261">98471 62261</a>{' or '+EMAIL if EMAIL else ''}.</p>''')
D="Kerala Ayurveda treatments at Vettathumukku, Muthukulam South: Abhyangam, Sirodhara, Kizhi, Nasyam and more. Packages of 3, 5, 7 and 14 days."
for f,x in {"index.html":page(f"{NAME}, Muthukulam",D,home,True),
 "privacy.html":page(f"Privacy policy | {NAME}","How we handle your information.",privacy,url="privacy.html"),
 "terms.html":page(f"Terms and conditions | {NAME}","Terms for using this website and booking a visit.",terms,url="terms.html"),
 "cookies.html":page(f"Cookie policy | {NAME}","What this website stores and how to choose.",cookies,url="cookies.html")}.items():
    open(f,"w",encoding="utf-8",newline="\n").write(x)
open("sitemap.xml","w",newline="\n").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{SITE}{u}</loc></url>" for u in ("","privacy.html","terms.html","cookies.html"))+"</urlset>\n")
open("robots.txt","w",newline="\n").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
