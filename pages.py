# -*- coding: utf-8 -*-
"""Page content for NextStep Legal Solutions. Returns main-section HTML.
Contact tokens (%%PHONE%% etc.) are filled by build_site.render()."""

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
 "calendar": '<rect x="3" y="4.5" width="18" height="16" rx="2"/><path d="M3 9.5h18M8 3v3M16 3v3"/>',
 "download": '<path d="M12 3v12M7 11l5 5 5-5"/><path d="M5 21h14"/>',
 "building": '<path d="M4 21V5a1 1 0 0 1 1-1h8a1 1 0 0 1 1 1v16"/><path d="M14 9h5a1 1 0 0 1 1 1v11M8 8h2M8 12h2M8 16h2"/>',
 "growth": '<path d="M4 19h16"/><path d="m5 15 4-4 3 3 6-7"/><path d="M18 7h2v2"/>',
}
def ico(name):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + _I[name] + '</svg>')

def hero(crumb, title, intro):
    return ('<section class="page-hero"><div class="container">'
            '<p class="crumbs"><a href="index.html">Home</a> &nbsp;/&nbsp; ' + crumb + '</p>'
            '<h1 class="reveal">' + title + '</h1>'
            '<p class="reveal">' + intro + '</p></div></section>')

CTA = ('<section class="cta-band"><img class="wm" src="assets/img/icon-reversed.svg" alt="">'
       '<div class="container"><span class="eyebrow" style="justify-content:center">Let&rsquo;s talk</span>'
       '<h2>Ready to build a dispute-proof business?</h2>'
       '<p>Book a free, no-obligation consultation and we&rsquo;ll show you the highest-impact place to start.</p>'
       '<div class="btn-row" style="justify-content:center">'
       '<a class="btn btn-gold" href="contact.html#book">Book a free consultation ' + ico("arrow") + '</a>'
       '<a class="btn btn-outline-gold" href="tel:%%PHONE_HREF%%">' + ico("phone") + ' %%PHONE%%</a>'
       '</div></div></section>')

# =====================================================================
def about():
    values = [
        ("scale", "Legal Integrity", "Transparency and adherence to Canadian standards &mdash; ethical, professional, accountable."),
        ("users", "Empowering SMEs", "Affordable, practical education that strengthens processes and reduces risk."),
        ("handshake", "Client-Centered", "Long-term relationships built on continuous support and proactive follow-up."),
        ("growth", "Operational Excellence", "A lean, efficient model that delivers cost-effective, high-quality service."),
        ("shield", "Compliance-Driven", "Helping SMEs navigate an evolving legal landscape and minimise dispute risk."),
        ("building", "Skilled Employment", "Creating Canadian jobs in legal education, coordination and client management."),
    ]
    vcards = "".join(
        '<article class="card reveal"><div class="ico">' + ico(i) + '</div><h3 style="font-size:1.3rem">' + t + '</h3><p style="margin:0">' + d + '</p></article>'
        for i, t, d in values)
    return (
    hero("About", "Judicial-grade insight, applied to your business.",
         "NextStep Legal Solutions helps Canadian SMEs prevent disputes through practical legal-awareness education &mdash; founded on more than two decades of courtroom and judicial experience.")
    + """
<section class="section"><div class="container grid g-2" style="gap:46px;align-items:start">
  <div class="reveal">
    <span class="eyebrow">Our story</span>
    <h2 style="font-size:clamp(1.9rem,4vw,2.7rem);margin:.5rem 0 1rem">Closing the SME legal gap</h2>
    <p>Canada&rsquo;s 1.07&nbsp;million SMEs are the backbone of the economy &mdash; yet most operate without formal systems for documentation, contracts and dispute prevention. The result is avoidable conflict, lost time and unnecessary cost.</p>
    <p>NextStep Legal Solutions was created to close that gap. We are not a law firm and we do not litigate. Instead, we <strong>educate and equip</strong> business owners and their teams to manage legal risk proactively &mdash; the way an experienced judge wishes every business would, long before a dispute reaches a courtroom.</p>
  </div>
  <div class="reveal grid" style="gap:18px">
    <div class="card" style="border-color:#e2dccd"><div class="ico">""" + ico("spark") + """</div><h3>Our mission</h3><p style="margin:0">To empower Canadian SMEs with practical legal education focused on dispute prevention, documentation and procedural awareness &mdash; so they operate with confidence, compliance and fewer costly disputes.</p></div>
    <div class="card" style="border-color:#e2dccd"><div class="ico">""" + ico("growth") + """</div><h3>Our vision</h3><p style="margin:0">To become Canada&rsquo;s leading provider of legal-awareness and dispute-prevention education for SMEs &mdash; building a future where small businesses run on strong internal processes and far fewer legal challenges.</p></div>
  </div>
</div></section>

<section class="section bg-ivory"><div class="container">
  <div class="section-head center reveal"><span class="eyebrow">What we stand for</span><h2>Our values</h2></div>
  <div class="grid g-3">""" + vcards + """</div>
</div></section>

<section class="section bg-navy"><div class="container grid g-2" style="gap:46px;align-items:center">
  <div class="reveal">
    <span class="eyebrow">The founder</span>
    <h2 style="font-size:clamp(2rem,4vw,2.9rem);margin:.5rem 0 1rem">Sheikh Abid Mukarram</h2>
    <p style="color:#cdd8e6;font-size:1.12rem">Founder &amp; Managing Director</p>
    <p style="color:#bcc8d8">With more than <strong style="color:#fff">24 years</strong> in the legal system &mdash; as an <strong style="color:#fff">Advocate of the High Court</strong> and a former <strong style="color:#fff">Additional Sessions Judge</strong> &mdash; Sheikh Abid has represented clients in complex litigation and presided over criminal, civil and family matters. That rare combination of advocacy and judicial experience is the foundation of NextStep&rsquo;s practical, prevention-first approach.</p>
    <p style="color:#bcc8d8">His expertise in documentation, dispute resolution and procedural compliance maps directly onto the everyday needs of Canadian SMEs &mdash; where strong legal habits make businesses more resilient and competitive.</p>
    <a class="btn btn-gold" href="contact.html#book">Work with us """ + ico("arrow") + """</a>
    <!-- To add a founder photo: place it here, e.g. <img src="assets/img/founder.jpg" alt="Sheikh Abid Mukarram"> -->
  </div>
  <div class="reveal grid" style="gap:16px">
    <div class="card" style="padding:24px"><h4 style="font-family:var(--sans);font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;color:var(--gold-600);margin-bottom:10px">Education</h4>
      <p style="margin:0 0 .4rem"><strong>LL.B.</strong> &mdash; University of the Punjab, Lahore (2001)</p>
      <p style="margin:0 0 .4rem"><strong>Post-Graduate Diploma, Business Administration</strong> &mdash; Virtual University of Pakistan</p>
      <p style="margin:0"><strong>B.A.</strong> &mdash; University of the Punjab</p></div>
    <div class="card" style="padding:24px"><h4 style="font-family:var(--sans);font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;color:var(--gold-600);margin-bottom:10px">Experience</h4>
      <p style="margin:0 0 .4rem"><strong>Advocate of the High Court</strong> &mdash; criminal, civil, family &amp; constitutional law</p>
      <p style="margin:0 0 .4rem"><strong>Additional Sessions Judge</strong> &mdash; complex criminal &amp; civil trials</p>
      <p style="margin:0"><strong>Cross-border legal coordination</strong> &amp; international engagement</p></div>
  </div>
</div></section>

<section class="section"><div class="container">
  <div class="section-head center reveal"><span class="eyebrow">Our contribution to Canada</span><h2>Building skills, jobs &amp; resilience</h2><p>As NextStep grows, it creates skilled Canadian employment and strengthens the SME sector that drives the economy.</p></div>
  <div class="grid g-3">
    <div class="card reveal"><h3 style="font-size:1.3rem">Skilled job creation</h3><p style="margin:0">A phased hiring plan adds roles such as Program Coordinator, Legal Educator, Client Relationship Manager and CRM &amp; Reporting Specialist as the client base grows.</p></div>
    <div class="card reveal"><h3 style="font-size:1.3rem">Stronger SMEs</h3><p style="margin:0">Better documentation and dispute-prevention habits make small businesses more competitive, resilient and able to grow with confidence.</p></div>
    <div class="card reveal"><h3 style="font-size:1.3rem">Economic resilience</h3><p style="margin:0">Fewer avoidable disputes mean less wasted time and cost across Canada&rsquo;s SME value chains &mdash; supporting more reliable commercial activity.</p></div>
  </div>
</div></section>
""" + CTA)

# =====================================================================
def services():
    disclaimer = ('<div class="note reveal"><strong>Education, not representation.</strong> '
                  'Every service below is educational and preventative. NextStep Legal Solutions is not a law firm and does not provide legal advice or representation; for advice on a specific matter, consult a licensed lawyer or paralegal.</div>')
    def block(anchor, icon, title, desc, included, fmt):
        lis = "".join('<li>' + x + '</li>' for x in included)
        return (
        '<section class="section' + (' bg-ivory' if anchor in ("training","compliance") else '') + '" id="' + anchor + '">'
        '<div class="container grid g-2" style="gap:44px;align-items:center">'
        '<div class="reveal"><div class="ico" style="width:56px;height:56px;border-radius:14px;background:var(--navy-050);color:var(--navy);display:grid;place-items:center;margin-bottom:18px">' + ico(icon) + '</div>'
        '<h2 style="font-size:clamp(1.7rem,3.5vw,2.4rem);margin-bottom:.6rem">' + title + '</h2>'
        '<p style="color:var(--slate);font-size:1.08rem">' + desc + '</p>'
        '<p style="color:var(--muted);font-size:.92rem;margin:0"><strong style="color:var(--navy)">Format:</strong> ' + fmt + '</p></div>'
        '<div class="card reveal" style="border-color:#e2dccd"><h3 style="font-size:1.25rem;margin-bottom:1rem">What&rsquo;s included</h3>'
        '<ul class="card-list" style="margin:0">' + lis + '</ul></div>'
        '</div></section>')
    return (
    hero("Services", "Programs that build dispute-proof businesses.",
         "Five practical, preventative services that strengthen the everyday legal habits of Canadian SMEs &mdash; from workshops to ongoing fractional support.")
    + '<section class="section--tight"><div class="container">' + disclaimer + '</div></section>'
    + block("workshops", "present", "Legal-Awareness Workshops",
        "Structured, easy-to-understand workshops that build practical legal awareness across your team &mdash; delivered in person or online, as a half-day session or a multi-part series.",
        ["Documentation &amp; record-keeping fundamentals", "Contract awareness &amp; common pitfalls", "Communication that prevents disputes", "Dispute-prevention &amp; escalation basics", "Sector-tailored examples and Q&amp;A"],
        "Half-day or series &middot; in-person or virtual")
    + block("training", "users", "Private SME Training &amp; Fractional Support",
        "Tailored, ongoing training that acts as a &ldquo;fractional&rdquo; legal-awareness function for your business &mdash; without the cost of in-house legal staff.",
        ["Needs assessment &amp; custom curriculum", "Manager &amp; staff coaching sessions", "Ongoing advisory check-ins", "Onboarding support for new hires", "Quarterly refreshers &amp; updates"],
        "Monthly retainer &middot; scheduled sessions")
    + block("prevention", "shield", "Dispute-Prevention &amp; Documentation Systems",
        "Ready-to-use tools and disciplines that stop disputes before they escalate &mdash; turning informal habits into reliable systems.",
        ["Documentation templates &amp; checklists", "Standard operating procedures (SOPs)", "Record-keeping &amp; version-control discipline", "Follow-up &amp; escalation workflows", "A practical dispute-prevention playbook"],
        "Toolkit + implementation support")
    + block("compliance", "clipboard", "Compliance &amp; Process Improvement (CRM)",
        "We set up the systems that keep your legal processes organised, tracked and accountable &mdash; with structured reporting you can actually use.",
        ["CRM setup for legal &amp; client tracking", "Structured follow-up workflows", "KPI baselines &amp; monthly reporting", "Process audits &amp; recommendations", "Progress dashboards for visibility"],
        "Setup + monthly reporting")
    + block("market-entry", "globe", "Market-Entry Support for International Manufacturers",
        "Local legal-awareness support and structured business education for international manufacturers entering the Canadian market &mdash; a low-risk way to build presence and trust.",
        ["Canadian compliance &amp; documentation awareness", "Buyer-meeting readiness &amp; coordination", "Account mapping &amp; launch support", "Cross-border communication guidance", "Ongoing market-entry advisory"],
        "Onboarding fee + commission model")
    + CTA)

# =====================================================================
def who_we_serve():
    inds = [("building","Manufacturing"),("growth","Construction &amp; Infrastructure"),("doc","Retail &amp; Wholesale"),
            ("shield","Healthcare &amp; Services"),("globe","Energy &amp; Resources"),("scale","Professional Services")]
    icards = "".join('<div class="card reveal" style="padding:24px"><div class="ico">' + ico(i) + '</div><h3 style="font-size:1.2rem;margin:0">' + n + '</h3></div>' for i, n in inds)
    return (
    hero("Who We Serve", "Built for Canadian SMEs &mdash; and the businesses that want to enter Canada.",
         "Whether you run a growing Canadian business or you&rsquo;re a manufacturer entering the Canadian market, our programs are tailored to your reality.")
    + """
<section class="section"><div class="container">
  <div class="section-head center reveal"><span class="eyebrow">Industries</span><h2>Sectors we work with</h2><p>Wherever contracts, documentation and compliance matter, dispute prevention pays for itself.</p></div>
  <div class="grid g-3">""" + icards + """</div>
</div></section>

<section class="section bg-ivory" id="smes"><div class="container grid g-2" style="gap:44px;align-items:center">
  <div class="reveal"><span class="eyebrow">For Canadian SMEs</span>
    <h2 style="font-size:clamp(1.8rem,3.6vw,2.5rem);margin:.5rem 0 1rem">Run leaner, safer operations</h2>
    <p>Most SMEs are technically excellent but manage legal matters informally. We help you enhance compliance and reduce disputes &mdash; without a full-time legal department &mdash; by strengthening the documentation, follow-up and record-keeping habits that protect your revenue.</p>
    <div class="pills"><span class="pill">Documentation</span><span class="pill">Contracts</span><span class="pill">Record-keeping</span><span class="pill">Dispute prevention</span><span class="pill">CRM &amp; follow-up</span></div>
  </div>
  <div class="card reveal" style="border-color:#e2dccd"><h3 style="margin-bottom:1rem">You&rsquo;ll benefit if you&hellip;</h3>
    <ul class="card-list" style="margin:0"><li>Rely on informal contracts or inconsistent paperwork</li><li>Have had (or fear) avoidable disputes with clients or suppliers</li><li>Lack a system to track follow-ups and commitments</li><li>Want stronger processes before you scale</li></ul></div>
</div></section>

<section class="section" id="manufacturers"><div class="container grid g-2" style="gap:44px;align-items:center">
  <div class="card reveal" style="border-color:#e2dccd;order:2"><h3 style="margin-bottom:1rem">A low-risk way to enter Canada</h3>
    <ul class="card-list" style="margin:0"><li>No need to set up a full local office to begin</li><li>Local legal-awareness &amp; compliance education</li><li>Support for buyer meetings and negotiations</li><li>Account mapping and a structured launch plan</li></ul></div>
  <div class="reveal" style="order:1"><span class="eyebrow">For International Manufacturers</span>
    <h2 style="font-size:clamp(1.8rem,3.6vw,2.5rem);margin:.5rem 0 1rem">Enter Canada with confidence</h2>
    <p>International suppliers often struggle to gain a foothold in Canada without local presence. We bridge that gap with legal-awareness support and structured business education &mdash; helping you navigate Canadian requirements and build trust with buyers.</p>
    <a class="btn btn-primary" href="contact.html#book">Discuss market entry """ + ico("arrow") + """</a>
  </div>
</div></section>

<section class="section bg-navy"><div class="container">
  <div class="section-head center reveal"><span class="eyebrow">Where we work</span><h2 style="color:#fff">A focused Canadian footprint</h2><p style="color:#cdd8e6">We begin where SME demand is greatest and expand from there.</p></div>
  <div class="grid g-4">
    <div class="card reveal" style="background:var(--navy-600);border-color:transparent;color:#dfe6ef;text-align:center"><h3 style="color:#fff">Ontario</h3><p style="margin:0;font-size:.92rem">Primary focus &mdash; the largest SME base</p></div>
    <div class="card reveal" style="background:var(--navy-600);border-color:transparent;color:#dfe6ef;text-align:center"><h3 style="color:#fff">Quebec</h3><p style="margin:0;font-size:.92rem">Bilingual delivery &mdash; growing demand</p></div>
    <div class="card reveal" style="background:var(--navy-600);border-color:transparent;color:#dfe6ef;text-align:center"><h3 style="color:#fff">British Columbia</h3><p style="margin:0;font-size:.92rem">Next strategic expansion</p></div>
    <div class="card reveal" style="background:var(--navy-600);border-color:transparent;color:#dfe6ef;text-align:center"><h3 style="color:#fff">Alberta</h3><p style="margin:0;font-size:.92rem">Energy &amp; industrial sectors</p></div>
  </div>
</div></section>
""" + CTA)

# =====================================================================
def pricing():
    def card(name, who, price, unit, feats, featured=False):
        lis = "".join('<li>' + ico("check") + x + '</li>' for x in feats)
        return ('<div class="price-card' + (' featured' if featured else '') + ' reveal">'
                '<h3>' + name + '</h3><p class="who">' + who + '</p>'
                '<div class="price">' + price + ' <small>' + unit + '</small></div>'
                '<ul>' + lis + '</ul>'
                '<a class="btn ' + ('btn-gold' if featured else 'btn-ghost') + '" href="contact.html#book">Get started</a></div>')
    return (
    hero("Pricing", "Flexible packages, clear outcomes.",
         "Tiered monthly packages for Canadian SMEs and a commission-based model for international manufacturers. Final pricing reflects your size, complexity and scope.")
    + """
<section class="section"><div class="container">
  <div class="section-head center reveal"><span class="eyebrow">For Canadian SMEs</span><h2>Monthly packages</h2></div>
  <div class="grid g-3">"""
    + card("Basic Legal-Compliance", "Small businesses getting organised", "$500&ndash;$750", "/ month",
           ["CRM setup for legal tracking", "Contract &amp; documentation templates", "Basic dispute-resolution training", "Email support"])
    + card("Sales-Coordination &amp; Legal Education", "Growing SMEs", "$1,000&ndash;$1,500", "/ month",
           ["Everything in Basic", "Full CRM &amp; legal-process tracking", "Custom legal-education modules", "Monthly compliance workshops"], featured=True)
    + card("Full Fractional Enablement", "Established SMEs", "$2,000&ndash;$3,500", "/ month",
           ["Everything in Sales-Coordination", "Documentation management", "Monthly reporting &amp; compliance tracking", "Personalised dispute-prevention strategy"])
    + """</div>
  <div class="note reveal" style="margin-top:30px"><strong>Also available:</strong> one-time toolkits &amp; checklists, and an annual subscription for ongoing legal-education resources and updates.</div>
</div></section>

<section class="section bg-ivory"><div class="container">
  <div class="section-head center reveal"><span class="eyebrow">For International Manufacturers</span><h2>Market-entry model</h2></div>
  <div class="grid g-2" style="max-width:880px;margin:0 auto">
    <div class="card reveal" style="border-color:#e2dccd;text-align:center"><div class="price" style="font-family:var(--serif);font-size:2.6rem;color:var(--navy);font-weight:700">5&ndash;10%</div><h3 style="font-size:1.2rem">Commission</h3><p style="margin:0">Of contract value, based on scope, complexity and territory.</p></div>
    <div class="card reveal" style="border-color:#e2dccd;text-align:center"><div class="price" style="font-family:var(--serif);font-size:2.6rem;color:var(--navy);font-weight:700">$1,000&ndash;$3,000</div><h3 style="font-size:1.2rem">Onboarding</h3><p style="margin:0">One-time market-entry setup: account mapping, education setup &amp; launch support.</p></div>
  </div>
</div></section>

<section class="section"><div class="container" style="max-width:820px">
  <div class="section-head center reveal"><span class="eyebrow">Questions</span><h2>Pricing FAQ</h2></div>
  <div class="grid" style="gap:16px">
    <div class="card reveal"><h3 style="font-size:1.2rem">Why a range, not a fixed price?</h3><p style="margin:0">Each business is different. After a short discovery call we confirm scope and give you a firm quote &mdash; no surprises.</p></div>
    <div class="card reveal"><h3 style="font-size:1.2rem">Are there long-term contracts?</h3><p style="margin:0">Packages are monthly. Many clients choose an annual subscription for ongoing resources, but you&rsquo;re never locked in.</p></div>
    <div class="card reveal"><h3 style="font-size:1.2rem">Is this legal advice?</h3><p style="margin:0">No. Everything we provide is educational and preventative. We are not a law firm and do not provide legal advice or representation.</p></div>
    <div class="card reveal"><h3 style="font-size:1.2rem">Do you work outside Ontario?</h3><p style="margin:0">Yes &mdash; in person across Ontario and Quebec, and virtually across Canada.</p></div>
  </div>
</div></section>
""" + CTA)

# =====================================================================
def resources():
    return (
    hero("Resources", "Insights &amp; tools for a dispute-proof business.",
         "Free, practical resources for Canadian SMEs &mdash; plus our capability statement and founder-led insights.")
    + """
<section class="section"><div class="container">
  <div class="section-head reveal"><span class="eyebrow">Free downloads</span><h2>Start with these</h2></div>
  <div class="grid g-3">
    <article class="card reveal"><div class="ico">""" + ico("download") + """</div><h3>SME Dispute-Prevention Checklist</h3><p>A 1-page self-check covering the documentation, contract and communication gaps behind the most common SME disputes.</p><a class="link-arrow" href="contact.html#book">Request the download """ + ico("arrow") + """</a></article>
    <article class="card reveal"><div class="ico">""" + ico("doc") + """</div><h3>Capability Statement</h3><p>A concise overview of NextStep&rsquo;s programs, approach and credentials &mdash; ideal for sharing with partners and stakeholders.</p><a class="link-arrow" href="contact.html#book">Request a copy """ + ico("arrow") + """</a></article>
    <article class="card reveal"><div class="ico">""" + ico("clipboard") + """</div><h3>Documentation Starter Kit</h3><p>Practical templates and a record-keeping checklist to bring structure to contracts, follow-ups and approvals.</p><a class="link-arrow" href="contact.html#book">Request the kit """ + ico("arrow") + """</a></article>
  </div>
</div></section>

<section class="section bg-ivory"><div class="container">
  <div class="section-head reveal"><span class="eyebrow">Insights</span><h2>From the founder</h2><p>Practical, plain-language perspectives on preventing disputes and strengthening internal legal habits.</p></div>
  <div class="grid g-3">
    <article class="card reveal"><span class="pill" style="margin-bottom:14px">Documentation</span><h3 style="font-size:1.3rem">5 documents every SME should keep &mdash; and how</h3><p style="margin:0;color:var(--muted)">Coming soon</p></article>
    <article class="card reveal"><span class="pill" style="margin-bottom:14px">Contracts</span><h3 style="font-size:1.3rem">The contract clauses that prevent the most disputes</h3><p style="margin:0;color:var(--muted)">Coming soon</p></article>
    <article class="card reveal"><span class="pill" style="margin-bottom:14px">Process</span><h3 style="font-size:1.3rem">Turning informal follow-up into a reliable system</h3><p style="margin:0;color:var(--muted)">Coming soon</p></article>
  </div>
</div></section>

<section class="section"><div class="container" style="max-width:680px;text-align:center">
  <div class="reveal"><span class="eyebrow" style="justify-content:center">Stay informed</span>
  <h2 style="margin:.5rem 0 .6rem">Get practical tips in your inbox</h2>
  <p style="color:var(--slate);margin-bottom:1.5rem">Occasional, useful insights on dispute prevention for Canadian businesses. No spam.</p>
  <form class="form" action="https://formspree.io/f/REPLACE_WITH_YOUR_FORM_ID" method="POST" style="max-width:480px;margin:0 auto">
    <div class="row two"><div class="field"><label for="nl-name">Name</label><input id="nl-name" name="name" type="text" autocomplete="name"></div>
    <div class="field"><label for="nl-email">Email</label><input id="nl-email" name="email" type="email" required autocomplete="email"></div></div>
    <button class="btn btn-primary" type="submit" style="justify-content:center">Subscribe</button>
    <p style="font-size:.8rem;color:var(--muted);margin:0">By subscribing you agree to our <a href="privacy.html" style="color:var(--gold-600)">Privacy Policy</a>.</p>
  </form></div>
</div></section>
""" + CTA)

# =====================================================================
def contact():
    return (
    hero("Contact", "Let&rsquo;s prevent your next dispute.",
         "Book a free consultation or send us a message. We typically respond within one business day.")
    + """
<section class="section"><div class="container grid g-2" style="gap:48px;align-items:start">
  <div class="reveal">
    <span class="eyebrow">Get in touch</span>
    <h2 style="font-size:clamp(1.7rem,3.4vw,2.3rem);margin:.5rem 0 1.6rem">Talk to NextStep</h2>
    <div class="info-list">
      <div class="info-item"><div class="ico">""" + ico("phone") + """</div><div><h4>Call</h4><a href="tel:%%PHONE_HREF%%">%%PHONE%%</a></div></div>
      <div class="info-item"><div class="ico">""" + ico("mail") + """</div><div><h4>Email</h4><a href="mailto:%%EMAIL%%">%%EMAIL%%</a></div></div>
      <div class="info-item"><div class="ico">""" + ico("pin") + """</div><div><h4>Registered office</h4><p>%%ADDR%%</p></div></div>
      <div class="info-item"><div class="ico">""" + ico("clock") + """</div><div><h4>Hours</h4><p>Monday&ndash;Friday, 9:00&ndash;17:00 ET</p></div></div>
    </div>
    <div id="book" class="note" style="margin-top:30px">
      <strong>Book a consultation</strong><br>
      Prefer to schedule directly? Use our online calendar or call us.<br>
      <div class="btn-row" style="margin-top:14px">
        <a class="btn btn-primary" href="https://calendly.com/REPLACE_WITH_YOUR_LINK" target="_blank" rel="noopener">""" + ico("calendar") + """ Open the calendar</a>
        <a class="btn btn-ghost" href="tel:%%PHONE_HREF%%">""" + ico("phone") + """ Call us</a>
      </div>
    </div>
  </div>
  <div class="reveal">
    <div class="card" style="border-color:#e2dccd;padding:clamp(26px,4vw,40px)">
      <h3 style="margin-bottom:1.2rem">Send a message</h3>
      <form class="form" action="https://formspree.io/f/REPLACE_WITH_YOUR_FORM_ID" method="POST">
        <div class="row two">
          <div class="field"><label for="c-name">Full name</label><input id="c-name" name="name" type="text" required autocomplete="name"></div>
          <div class="field"><label for="c-company">Company</label><input id="c-company" name="company" type="text" autocomplete="organization"></div>
        </div>
        <div class="row two">
          <div class="field"><label for="c-email">Email</label><input id="c-email" name="email" type="email" required autocomplete="email"></div>
          <div class="field"><label for="c-phone">Phone</label><input id="c-phone" name="phone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="field"><label for="c-interest">I&rsquo;m interested in</label>
          <select id="c-interest" name="interest">
            <option>Legal-awareness workshops</option>
            <option>Private SME training</option>
            <option>Dispute-prevention systems</option>
            <option>Compliance &amp; process (CRM)</option>
            <option>Market-entry support</option>
            <option>Something else</option>
          </select></div>
        <div class="field"><label for="c-message">How can we help?</label><textarea id="c-message" name="message" required></textarea></div>
        <label class="consent"><input type="checkbox" name="consent" required> I agree to be contacted and accept the <a href="privacy.html" style="color:var(--gold-600);text-decoration:underline">Privacy Policy</a>.</label>
        <button class="btn btn-primary" type="submit" style="justify-content:center">Send message """ + ico("arrow") + """</button>
        <p style="font-size:.8rem;color:var(--muted);margin:0">We&rsquo;ll only use your details to respond to your enquiry.</p>
      </form>
    </div>
  </div>
</div></section>
""")

# =====================================================================
def _legal(title, intro, body):
    return hero("Legal", title, intro) + '<section class="section"><div class="container prose reveal">' + body + '</div></section>'

def privacy():
    return _legal("Privacy Policy",
        "How NextStep Legal Solutions collects, uses and protects your personal information.",
        """<p><em>Last updated: July 2026.</em> This policy explains how %%LEGAL%% (&ldquo;NextStep Legal Solutions&rdquo;, &ldquo;we&rdquo;, &ldquo;us&rdquo;) handles personal information in accordance with Canada&rsquo;s Personal Information Protection and Electronic Documents Act (PIPEDA).</p>
        <h2>Information we collect</h2><ul><li>Contact details you provide (name, email, phone, company) via forms or email.</li><li>Information you share about your business needs.</li><li>Basic website analytics (pages visited, device, approximate location) via privacy-respecting tools.</li></ul>
        <h2>How we use it</h2><ul><li>To respond to enquiries and provide our services.</li><li>To send resources or updates you request (you can unsubscribe anytime).</li><li>To improve our website and services.</li></ul>
        <h2>Sharing</h2><p>We do not sell your personal information. We share it only with service providers who help us operate (e.g., email, scheduling, CRM), under appropriate confidentiality obligations, or where required by law.</p>
        <h2>Your rights</h2><p>You may request access to, correction of, or deletion of your personal information by emailing <a href="mailto:%%EMAIL%%">%%EMAIL%%</a>. We retain information only as long as necessary for the purposes described.</p>
        <h2>Contact</h2><p>%%LEGAL%% &middot; %%ADDR%% &middot; <a href="mailto:%%EMAIL%%">%%EMAIL%%</a> &middot; <a href="tel:%%PHONE_HREF%%">%%PHONE%%</a>.</p>""")

def terms():
    return _legal("Terms of Use",
        "The terms governing your use of this website.",
        """<p><em>Last updated: July 2026.</em> By using this website you agree to these terms.</p>
        <h2>Educational content only</h2><p>All content on this site is provided for general educational and informational purposes. It does not constitute legal advice and must not be relied upon as a substitute for advice from a licensed lawyer or paralegal. NextStep Legal Solutions is not a law firm.</p>
        <h2>No client relationship</h2><p>Using this site or contacting us does not create a lawyer&ndash;client or any professional advisory relationship.</p>
        <h2>Intellectual property</h2><p>The content, branding and materials on this site are owned by %%LEGAL%% and may not be reproduced without permission.</p>
        <h2>Limitation of liability</h2><p>We strive for accuracy but make no warranties about completeness or fitness for a particular purpose, and are not liable for decisions made in reliance on site content.</p>
        <h2>Contact</h2><p>Questions about these terms: <a href="mailto:%%EMAIL%%">%%EMAIL%%</a>.</p>""")

def disclaimer():
    return _legal("Disclaimer",
        "Important information about the nature of our services.",
        """<div class="note"><strong>NextStep Legal Solutions provides legal-awareness education and dispute-prevention training only.</strong> We are not a law firm, we are not licensed legal practitioners acting in that capacity through this service, and we do not provide legal advice or legal representation.</div>
        <h2>Education, not legal advice</h2><p>Our workshops, training, templates and resources are designed to build general awareness and stronger internal processes. They are not tailored legal advice for your specific circumstances.</p>
        <h2>Consult a licensed professional</h2><p>For advice on a specific legal matter &mdash; or for representation &mdash; you should consult a lawyer or licensed paralegal authorised to practise in your jurisdiction. Nothing on this site or in our programs should be treated as a substitute for that advice.</p>
        <h2>No guaranteed outcomes</h2><p>While our programs are designed to reduce the likelihood of disputes, we cannot and do not guarantee any particular legal or commercial outcome.</p>
        <h2>Questions</h2><p>Contact us at <a href="mailto:%%EMAIL%%">%%EMAIL%%</a> or <a href="tel:%%PHONE_HREF%%">%%PHONE%%</a>.</p>""")

def accessibility():
    return _legal("Accessibility Statement",
        "Our commitment to an accessible website for everyone.",
        """<p><em>Last updated: July 2026.</em> NextStep Legal Solutions is committed to ensuring our website is accessible to all users, including people with disabilities.</p>
        <h2>Our commitment</h2><p>We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.1 Level AA and to comply with the Accessibility for Ontarians with Disabilities Act (AODA). This includes sufficient colour contrast, keyboard navigability, clear structure, descriptive text alternatives and accessible forms.</p>
        <h2>Ongoing effort</h2><p>Accessibility is an ongoing process. We regularly review the site and welcome feedback that helps us improve.</p>
        <h2>Contact us</h2><p>If you encounter any barrier on this site, please tell us at <a href="mailto:%%EMAIL%%">%%EMAIL%%</a> or <a href="tel:%%PHONE_HREF%%">%%PHONE%%</a> and we will work to resolve it and provide the information you need in an alternative format.</p>""")

def not_found():
    return ('<section class="page-hero" style="display:flex;align-items:center;min-height:62vh">'
            '<div class="container center"><p class="crumbs">Error 404</p>'
            '<h1 style="margin-inline:auto">Page not found</h1>'
            '<p style="margin-inline:auto">The page you&rsquo;re looking for doesn&rsquo;t exist or may have moved.</p>'
            '<div class="btn-row" style="justify-content:center;margin-top:16px">'
            '<a class="btn btn-gold" href="index.html">Back to home</a>'
            '<a class="btn btn-outline-gold" href="contact.html">Contact us</a></div></div></section>')

# =====================================================================
EXTRA = [
 ("about.html", "About &amp; Founder | NextStep Legal Solutions",
  "Founded by a former High Court Advocate and Additional Sessions Judge, NextStep delivers legal-awareness education and dispute-prevention training for Canadian SMEs.",
  about(), "about.html"),
 ("services.html", "Services | Legal-Awareness &amp; Dispute-Prevention Training",
  "Workshops, private SME training, dispute-prevention systems, compliance &amp; CRM setup, and market-entry support for international manufacturers.",
  services(), "services.html"),
 ("who-we-serve.html", "Who We Serve | Canadian SMEs &amp; International Manufacturers",
  "Tailored legal-awareness programs for Canadian SMEs across key industries, and market-entry support for manufacturers entering Canada.",
  who_we_serve(), "who-we-serve.html"),
 ("pricing.html", "Pricing &amp; Packages | NextStep Legal Solutions",
  "Flexible monthly packages for Canadian SMEs and a commission-based market-entry model for international manufacturers.",
  pricing(), "pricing.html"),
 ("resources.html", "Resources &amp; Insights | NextStep Legal Solutions",
  "Free dispute-prevention checklists, our capability statement, documentation toolkits and founder-led insights for Canadian businesses.",
  resources(), "resources.html"),
 ("contact.html", "Contact &amp; Book a Consultation | NextStep Legal Solutions",
  "Book a free consultation or send a message. Call +1 (437) 559-2990 or email info@nextsteplegalsolutions.ca.",
  contact(), "contact.html"),
 ("privacy.html", "Privacy Policy | NextStep Legal Solutions",
  "How NextStep Legal Solutions collects, uses and protects your personal information under PIPEDA.",
  privacy(), ""),
 ("terms.html", "Terms of Use | NextStep Legal Solutions",
  "The terms governing your use of the NextStep Legal Solutions website.",
  terms(), ""),
 ("disclaimer.html", "Disclaimer | NextStep Legal Solutions",
  "NextStep Legal Solutions provides legal-awareness education and dispute-prevention training, not legal advice or representation.",
  disclaimer(), ""),
 ("accessibility.html", "Accessibility | NextStep Legal Solutions",
  "Our commitment to WCAG 2.1 AA and AODA accessibility across the NextStep Legal Solutions website.",
  accessibility(), ""),
 ("404.html", "Page not found | NextStep Legal Solutions",
  "The page you are looking for could not be found.",
  not_found(), ""),
]
