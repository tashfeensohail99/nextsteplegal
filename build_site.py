# -*- coding: utf-8 -*-
"""Static-site generator for NextStep Legal Solutions.
Outputs standalone HTML pages (shared layout) into the website/ folder."""
import re
from pathlib import Path

OUT = Path(r"D:\wajehawebsites\nextstep\website")

C = {
    "phone": "+1 (437) 559-2990", "phone_href": "+14375592990",
    "email": "info@nextsteplegalsolutions.ca",
    "web": "www.nextsteplegalsolutions.ca",
    "base": "https://nextsteplegalsolutions.ca",
    "addr": "1 Rideau Street, 7th &amp; 8th Floor, Ottawa, Ontario K1N 8S7",
    "legal": "NextStep Legal Solution Limited",
    "corp": "Ontario Corp. No.&nbsp;1001606803",
    "linkedin": "https://www.linkedin.com/company/nextsteplegalsolutions",
}

NAV = [("Home", "index.html"), ("About", "about.html"), ("Services", "services.html"),
       ("Who We Serve", "who-we-serve.html"), ("Pricing", "pricing.html"),
       ("Resources", "resources.html"), ("Contact", "contact.html")]

# ---------- icons ----------
_I = {
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "arrow": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
 "shield": '<path d="M12 3 5 6v6c0 4.4 3 6.9 7 9 4-2.1 7-4.6 7-9V6z"/><path d="m9 12 2 2 4-4"/>',
 "present": '<rect x="3" y="4" width="18" height="12" rx="1.6"/><path d="M12 16v4"/><path d="M8.5 20h7"/><path d="M3 9h18"/>',
 "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3.5 20a5.5 5.5 0 0 1 11 0"/><path d="M16 5.3a3.2 3.2 0 0 1 0 5.9"/><path d="M17.6 20a5.5 5.5 0 0 0-3-4.9"/>',
 "clipboard": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4.5h6V8H9z"/><path d="m9 14 2 2 4-4"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/>',
 "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h6"/>',
 "award": '<circle cx="12" cy="9" r="5"/><path d="m8.6 13-1.6 8 5-3 5 3-1.6-8"/>',
 "phone": '<path d="M5 4h3.7l1.8 4.5-2.3 1.4a11 11 0 0 0 5 5l1.4-2.3L19 15.3V19a2 2 0 0 1-2.2 2A16 16 0 0 1 3 6.2 2 2 0 0 1 5 4z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>',
 "pin": '<path d="M12 21s-7-6.4-7-11a7 7 0 0 1 14 0c0 4.6-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7.5V12l3 2"/>',
 "scale": '<path d="M12 4v16M7 20h10M5 7h14M5 7 3 13a3 3 0 0 0 6 0L7 7M19 7l-2 6a3 3 0 0 0 6 0l-2-6"/><circle cx="12" cy="4.4" r="1.2"/>',
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M18 6l-2.5 2.5M8.5 15.5 6 18"/>',
 "handshake": '<path d="m3 12 4-4 4 3 3-2 4 3M3 12v4l4 3 3-2M21 11v5l-4 2-3-2"/>',
}
def ico(name):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + _I[name] + '</svg>')
LINKEDIN_SVG = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5A2.5 2.5 0 1 1 0 3.5a2.5 2.5 0 0 1 4.98 0zM.2 8.2h4.5V24H.2zM8 8.2h4.3v2.2h.06c.6-1.1 2.06-2.27 4.24-2.27 4.53 0 5.36 2.98 5.36 6.86V24h-4.5v-6.98c0-1.66-.03-3.8-2.32-3.8-2.32 0-2.68 1.8-2.68 3.68V24H8z"/></svg>')

# ---------- layout ----------
LAYOUT = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%%TITLE%%</title>
<meta name="description" content="%%DESC%%">
<script>document.documentElement.classList.add('js');</script>
<link rel="canonical" href="%%BASE%%/%%SLUG%%">
<meta name="theme-color" content="#0E2A47">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NextStep Legal Solutions">
<meta property="og:title" content="%%TITLE%%">
<meta property="og:description" content="%%DESC%%">
<meta property="og:url" content="%%BASE%%/%%SLUG%%">
<meta property="og:image" content="%%BASE%%/assets/img/icon-512.png">
<meta name="twitter:card" content="summary">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="assets/img/favicon-180.png">
<link rel="preload" href="assets/fonts/inter-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/cormorant-garamond-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/styles.css">
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Organization","name":"NextStep Legal Solutions",
"legalName":"NextStep Legal Solution Limited","url":"%%BASE%%",
"logo":"%%BASE%%/assets/img/icon-512.png","email":"%%EMAIL%%","telephone":"%%PHONE%%",
"description":"Legal-awareness education and dispute-prevention training for Canadian SMEs.",
"address":{"@type":"PostalAddress","streetAddress":"1 Rideau Street, 7th & 8th Floor","addressLocality":"Ottawa","addressRegion":"ON","postalCode":"K1N 8S7","addressCountry":"CA"},
"areaServed":"CA","sameAs":["%%LINKEDIN%%"]}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container nav">
    <a href="index.html" aria-label="NextStep Legal Solutions home"><img class="nav__logo" src="assets/img/logo.svg" alt="NextStep Legal Solutions"></a>
    <nav class="nav__menu" aria-label="Primary">%%NAV%%</nav>
    <a class="btn btn-primary nav__cta" href="contact.html#book">Book a consultation</a>
    <button class="nav__toggle" aria-label="Menu" aria-expanded="false" aria-controls="mobile-menu"><span></span><span></span><span></span></button>
  </div>
  <div class="mobile-menu" id="mobile-menu">%%MOBILE%%<a class="btn btn-primary" href="contact.html#book">Book a consultation</a></div>
</header>
<main id="main">
%%MAIN%%
</main>
%%FOOTER%%
<script src="assets/js/script.js" defer></script>
</body>
</html>
"""

def build_nav(active):
    out = []
    for label, href in NAV:
        cls = ' class="active"' if href == active else ""
        out.append('<a href="%s"%s>%s</a>' % (href, cls, label))
    return "".join(out)

def build_mobile(active):
    return "".join('<a href="%s">%s</a>' % (href, label) for label, href in NAV)

FOOTER = """<footer class="site-footer">
  <div class="container top">
    <div>
      <img class="site-footer__logo" src="assets/img/logo-reversed.svg" alt="NextStep Legal Solutions">
      <p>Practical legal-awareness education and dispute-prevention training that helps Canadian small and medium-sized businesses manage risk with confidence.</p>
      <div class="social">
        <a href="%%LINKEDIN%%" aria-label="LinkedIn" target="_blank" rel="noopener">__LINKEDIN__</a>
        <a href="mailto:%%EMAIL%%" aria-label="Email">__MAIL__</a>
      </div>
    </div>
    <div class="fcol"><h4>Explore</h4>
      <a href="about.html">About</a><a href="services.html">Services</a>
      <a href="who-we-serve.html">Who We Serve</a><a href="pricing.html">Pricing</a>
    </div>
    <div class="fcol"><h4>Resources</h4>
      <a href="resources.html">Insights &amp; downloads</a><a href="contact.html#book">Book a consultation</a>
      <a href="contact.html">Contact</a><a href="accessibility.html">Accessibility</a>
    </div>
    <div class="contactf"><h4>Get in touch</h4>
      <a href="tel:%%PHONE_HREF%%">%%PHONE%%</a>
      <a href="mailto:%%EMAIL%%">%%EMAIL%%</a>
      <p>%%ADDR%%</p>
    </div>
  </div>
  <div class="container">
    <p class="disclaimer">NextStep Legal Solutions provides legal-awareness education and dispute-prevention training. We are not a law firm and do not provide legal advice or legal representation. For advice on a specific matter, consult a licensed lawyer or paralegal.</p>
  </div>
  <div class="container bottom">
    <span>&copy; <span id="year">2026</span> %%LEGAL%% &middot; %%CORP%%</span>
    <span><a href="privacy.html">Privacy</a> &nbsp;&middot;&nbsp; <a href="terms.html">Terms</a> &nbsp;&middot;&nbsp; <a href="disclaimer.html">Disclaimer</a></span>
  </div>
</footer>"""

def render(slug, title, desc, main_html, active):
    html = (LAYOUT
            .replace("%%TITLE%%", title)
            .replace("%%DESC%%", desc)
            .replace("%%SLUG%%", slug)
            .replace("%%NAV%%", build_nav(active))
            .replace("%%MOBILE%%", build_mobile(active))
            .replace("%%MAIN%%", main_html)
            .replace("%%FOOTER%%", FOOTER))
    html = (html.replace("__LINKEDIN__", LINKEDIN_SVG).replace("__MAIL__", ico("mail")))
    html = (html.replace("%%BASE%%", C["base"]).replace("%%PHONE_HREF%%", C["phone_href"])
            .replace("%%PHONE%%", C["phone"]).replace("%%EMAIL%%", C["email"])
            .replace("%%WEB%%", C["web"]).replace("%%ADDR%%", C["addr"])
            .replace("%%LEGAL%%", C["legal"]).replace("%%CORP%%", C["corp"])
            .replace("%%LINKEDIN%%", C["linkedin"]))
    (OUT / slug).write_text(html, encoding="utf-8")
    return slug

# =====================================================================
#  HOME
# =====================================================================
def page_home():
    return """
<section class="hero">
  <div class="container hero__inner">
    <div class="reveal">
      <span class="eyebrow">Legal-awareness &amp; dispute prevention</span>
      <h1>Prevent disputes <em>before</em> they start.</h1>
      <p>Practical legal-awareness education and dispute-prevention training for Canadian small and medium-sized businesses &mdash; so your team can manage risk with confidence, without the cost of an in-house legal department.</p>
      <div class="btn-row">
        <a class="btn btn-gold" href="contact.html#book">Book a free consultation """ + ico("arrow") + """</a>
        <a class="btn btn-ghost" href="services.html">Explore our programs</a>
      </div>
      <div class="hero__badges">
        <span class="hero__badge">""" + ico("award") + """ 24+ years of judicial &amp; legal experience</span>
        <span class="hero__badge">""" + ico("pin") + """ Ontario-incorporated</span>
        <span class="hero__badge">""" + ico("shield") + """ Education, not representation</span>
      </div>
    </div>
    <div class="hero__art reveal">
      <div class="art-panel">
        <img class="wm" src="assets/img/icon-reversed.svg" alt="">
        <h3>The SME legal gap, in numbers</h3>
        <div class="stat"><b>98.1%</b><span>of Canadian employer businesses are SMEs &mdash; the backbone of the economy</span></div>
        <div class="stat"><b>1.07M</b><span>SMEs operating across Canada, most without formal legal systems</span></div>
        <div class="stat"><b>71.7%</b><span>of SMEs report cost-related obstacles, many tied to avoidable disputes</span></div>
      </div>
    </div>
  </div>
</section>

<section class="trust">
  <div class="container">
    <span><b>Founded by a former High Court Advocate &amp; Additional Sessions Judge</b></span>
    <span class="dot">&bull;</span>
    <span>Ontario-incorporated (No.&nbsp;1001606803)</span>
    <span class="dot">&bull;</span>
    <span>Serving SMEs across <b>Ontario, Quebec &amp; beyond</b></span>
  </div>
</section>

<section class="section bg-ivory">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">The gap we close</span>
      <h2>Strong businesses, informal legal habits</h2>
      <p>Most Canadian SMEs are technically excellent but lack formal systems for documentation, contracts, communication and record-keeping &mdash; exactly where avoidable, costly disputes begin.</p>
    </div>
    <div class="grid g-3">
      <div class="stat-card reveal"><div class="num">98.1<em>%</em></div><p>of all Canadian employer businesses are small and medium-sized enterprises.</p></div>
      <div class="stat-card reveal"><div class="num">71.7<em>%</em></div><p>of SMEs report cost-related obstacles &mdash; many stemming from preventable legal disputes.</p></div>
      <div class="stat-card reveal"><div class="num">$1.9<em>T</em></div><p>economy that runs on SME activity, where stronger legal processes drive resilience.</p></div>
    </div>
  </div>
</section>

<section class="section" id="services">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">What we do</span>
      <h2>Programs that build dispute-proof businesses</h2>
      <p>Five practical, non-representational services that strengthen your internal legal habits and reduce risk &mdash; delivered in person and online.</p>
    </div>
    <div class="grid g-3">
      <article class="card reveal"><div class="ico">""" + ico("present") + """</div>
        <h3>Legal-Awareness Workshops</h3>
        <p>Half-day and series workshops on documentation, contracts, communication and dispute prevention.</p>
        <a class="link-arrow" href="services.html#workshops">Learn more """ + ico("arrow") + """</a></article>
      <article class="card reveal"><div class="ico">""" + ico("users") + """</div>
        <h3>Private SME Training</h3>
        <p>Tailored sessions and an ongoing &ldquo;fractional&rdquo; legal-awareness function for your team.</p>
        <a class="link-arrow" href="services.html#training">Learn more """ + ico("arrow") + """</a></article>
      <article class="card reveal"><div class="ico">""" + ico("shield") + """</div>
        <h3>Dispute-Prevention Systems</h3>
        <p>Templates, checklists and record-keeping discipline that stop disputes before they escalate.</p>
        <a class="link-arrow" href="services.html#prevention">Learn more """ + ico("arrow") + """</a></article>
      <article class="card reveal"><div class="ico">""" + ico("clipboard") + """</div>
        <h3>Compliance &amp; Process (CRM)</h3>
        <p>CRM setup for legal tracking, structured follow-up workflows and monthly reporting.</p>
        <a class="link-arrow" href="services.html#compliance">Learn more """ + ico("arrow") + """</a></article>
      <article class="card reveal"><div class="ico">""" + ico("globe") + """</div>
        <h3>Market-Entry Support</h3>
        <p>Local legal-awareness support for international manufacturers entering the Canadian market.</p>
        <a class="link-arrow" href="who-we-serve.html#manufacturers">Learn more """ + ico("arrow") + """</a></article>
      <article class="card reveal" style="background:var(--navy);border-color:transparent;color:#d7e0ec">
        <div class="ico" style="background:rgba(215,181,109,.15);color:var(--gold-300)">""" + ico("spark") + """</div>
        <h3 style="color:#fff">Not sure where to start?</h3>
        <p style="color:#c2cedd">Book a free discovery call and we&rsquo;ll map the highest-impact next step for your business.</p>
        <a class="link-arrow" style="color:var(--gold-300)" href="contact.html#book">Book a call """ + ico("arrow") + """</a></article>
    </div>
  </div>
</section>

<section class="section bg-ivory">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">Who we help</span>
      <h2>Two paths, one goal: fewer disputes</h2>
    </div>
    <div class="grid g-2">
      <div class="track reveal">
        <span class="tag">For Canadian SMEs</span>
        <h3>Run leaner, safer operations</h3>
        <p>Enhance legal compliance and reduce disputes without a full-time legal department. We strengthen the documentation, follow-up and record-keeping habits that protect your revenue.</p>
        <a class="btn btn-ghost" href="who-we-serve.html#smes">For small business """ + ico("arrow") + """</a>
      </div>
      <div class="track track--navy reveal">
        <span class="tag">For International Manufacturers</span>
        <h3>Enter Canada with confidence</h3>
        <p>Local legal-awareness support and structured business education to help you navigate Canadian requirements and build buyer relationships &mdash; without setting up a full local office.</p>
        <a class="btn btn-outline-gold" href="who-we-serve.html#manufacturers">Market-entry support """ + ico("arrow") + """</a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">How it works</span>
      <h2>A clear, structured engagement</h2>
    </div>
    <div class="steps">
      <div class="step reveal"><div class="n">1</div><h3>Diagnose</h3><p>A discovery call and light audit of how your team handles contracts, documentation and follow-up to find the real risk points.</p></div>
      <div class="step reveal"><div class="n">2</div><h3>Educate &amp; implement</h3><p>Targeted workshops, training and ready-to-use toolkits &mdash; plus CRM and process setup to embed better habits.</p></div>
      <div class="step reveal"><div class="n">3</div><h3>Track &amp; support</h3><p>Monthly reporting, progress tracking and ongoing support so improvements stick and disputes keep falling.</p></div>
    </div>
  </div>
</section>

<section class="section bg-navy">
  <div class="container grid g-2" style="align-items:center;gap:46px">
    <div class="reveal">
      <span class="eyebrow">Judicial-grade credibility</span>
      <h2 style="font-size:clamp(2rem,4vw,2.9rem)">Insight from the bench, applied to your business</h2>
      <p style="color:#cdd8e6;font-size:1.12rem">NextStep is founded by <strong style="color:#fff">Sheikh Abid Mukarram</strong>, who brings 24+ years in the legal system &mdash; as an Advocate of the High Court and an Additional Sessions Judge. That rare combination of courtroom and judicial experience is what makes our prevention guidance so practical.</p>
      <a class="btn btn-gold" href="about.html">Meet the founder """ + ico("arrow") + """</a>
    </div>
    <div class="reveal grid g-2" style="gap:16px">
      <div class="card" style="padding:24px"><div class="ico">""" + ico("scale") + """</div><h3 style="font-size:1.15rem">24+ years</h3><p style="margin:0;font-size:.92rem">Litigation, dispute resolution &amp; judicial practice</p></div>
      <div class="card" style="padding:24px"><div class="ico">""" + ico("award") + """</div><h3 style="font-size:1.15rem">High Court Advocate</h3><p style="margin:0;font-size:.92rem">&amp; former Additional Sessions Judge</p></div>
      <div class="card" style="padding:24px"><div class="ico">""" + ico("doc") + """</div><h3 style="font-size:1.15rem">LL.B. &amp; PGD</h3><p style="margin:0;font-size:.92rem">Law plus business administration</p></div>
      <div class="card" style="padding:24px"><div class="ico">""" + ico("handshake") + """</div><h3 style="font-size:1.15rem">Cross-border</h3><p style="margin:0;font-size:.92rem">International coordination experience</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="card reveal" style="display:grid;gap:26px;align-items:center;padding:clamp(30px,5vw,52px);border-color:#e2dccd">
      <div style="display:grid;gap:26px" class="g-2">
        <div>
          <span class="eyebrow">Free resource</span>
          <h2 style="font-size:clamp(1.7rem,3.4vw,2.4rem);margin:.5rem 0 .6rem">The SME Dispute-Prevention Checklist</h2>
          <p style="color:var(--slate);margin-bottom:1.3rem">A practical starting point: the documentation, contract and communication checks that prevent the most common SME disputes. Plus our capability statement.</p>
          <a class="btn btn-primary" href="resources.html">Get the free download """ + ico("arrow") + """</a>
        </div>
        <div class="note" style="align-self:center">
          <strong>What&rsquo;s inside</strong><br>A 1-page risk self-check, a documentation starter list, and the questions every SME should be able to answer before a dispute arises.
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section bg-ivory">
  <div class="container">
    <div class="quote reveal">
      <div class="quote__mark">&ldquo;</div>
      <blockquote>Our mission is simple: equip Canadian businesses with the knowledge and tools to manage legal risk proactively &mdash; so they operate with confidence, fewer disputes and stronger processes.</blockquote>
      <cite>Sheikh Abid Mukarram<span>Founder &amp; Managing Director, NextStep Legal Solutions</span></cite>
    </div>
  </div>
</section>

<section class="cta-band">
  <img class="wm" src="assets/img/icon-reversed.svg" alt="">
  <div class="container">
    <span class="eyebrow" style="justify-content:center">Let&rsquo;s talk</span>
    <h2>Take the next step toward a dispute-proof business</h2>
    <p>Book a free, no-obligation consultation. We&rsquo;ll review where your risk really sits and show you the highest-impact place to start.</p>
    <div class="btn-row" style="justify-content:center">
      <a class="btn btn-gold" href="contact.html#book">Book a free consultation """ + ico("arrow") + """</a>
      <a class="btn btn-outline-gold" href="tel:%%PHONE_HREF%%">""" + ico("phone") + """ %%PHONE%%</a>
    </div>
  </div>
</section>
"""

# =====================================================================
PAGES = [
    ("index.html", "NextStep Legal Solutions | Dispute-Prevention Training for Canadian SMEs",
     "Practical legal-awareness education and dispute-prevention training for Canadian small and medium-sized businesses. Reduce disputes without an in-house legal team. Book a free consultation.",
     page_home, "index.html"),
]

if __name__ == "__main__":
    from pages import EXTRA
    for slug, title, desc, fn, active in PAGES:
        render(slug, title, desc, fn(), active)
        print("built", slug)
    for slug, title, desc, html, active in EXTRA:
        render(slug, title, desc, html, active)
        print("built", slug)
    print("DONE")
