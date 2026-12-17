#!/usr/bin/env python3
"""Builds the Clear Choice Utilities static site into ./site (shared header/footer)."""
import os, sys, datetime, json
OUT = sys.argv[1] if len(sys.argv) > 1 else "site"
DOMAIN = "https://www.clearchoiceutilities.co.uk"
YEAR = datetime.date.today().year
EMAIL = "info@clearchoiceutilities.co.uk"
PHONE = "0116 283 5032"
TEL = "+441162835032"

def svg(body, sw=2):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>'

I = {
 "check": svg('<circle cx="12" cy="12" r="9.5"/><path d="m8 12.3 2.7 2.7L16.2 9.5"/>'),
 "switch": svg('<path d="M7 4 3 8l4 4"/><path d="M3 8h14"/><path d="m17 12 4 4-4 4"/><path d="M21 16H7"/>'),
 "pound": svg('<path d="M17 6.5A4.5 4.5 0 0 0 8.5 8.5V20"/><path d="M6 20h12"/><path d="M6 13h9"/>'),
 "gas": svg('<path d="M12 22c4 0 7-2.8 7-7 0-3.4-2-6.3-4.3-8.4-.3 2-1.3 3.4-2.7 4.4 0-3.6-1.6-6.8-4-9-.4 3.6-2.5 5.9-3.6 8A8.3 8.3 0 0 0 5 15c0 4.2 3 7 7 7Z"/><path d="M12 22a3 3 0 0 1-3-3c0-1.7 1.4-2.8 3-4.5 1.6 1.7 3 2.8 3 4.5a3 3 0 0 1-3 3Z"/>'),
 "elec": svg('<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/>'),
 "broad": svg('<path d="M2 8.8a15 15 0 0 1 20 0"/><path d="M5 12.6a10 10 0 0 1 14 0"/><path d="M8.5 16.4a5 5 0 0 1 7 0"/><circle cx="12" cy="20" r="1" fill="currentColor"/>'),
 "water": svg('<path d="M12 2.7S5.5 9.6 5.5 14.3a6.5 6.5 0 0 0 13 0C18.5 9.6 12 2.7 12 2.7Z"/><path d="M9 15a3 3 0 0 0 3 3"/>'),
 "waste": svg('<path d="M3 6h18"/><path d="M8 6V4h8v2"/><path d="M5.5 6 6.7 20a2 2 0 0 0 2 1.8h6.6a2 2 0 0 0 2-1.8L18.5 6"/><path d="M10 11v6M14 11v6"/>'),
 "market": svg('<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>'),
 "building": svg('<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M9 7h1M14 7h1M9 11h1M14 11h1M9 15h1M14 15h1"/><path d="M10 21v-3h4v3"/>'),
 "globe": svg('<circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19"/><path d="M12 2.5a14.5 14.5 0 0 1 0 19 14.5 14.5 0 0 1 0-19Z"/>'),
 "plan": svg('<path d="M9 4H5a1 1 0 0 0-1 1v15a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1V5a1 1 0 0 0-1-1h-4"/><rect x="9" y="2.5" width="6" height="3.5" rx="1"/><path d="M8 11h8M8 15h5"/>'),
 "receipt": svg('<path d="M5 2.5v19l2.3-1.5 2.4 1.5 2.3-1.5 2.3 1.5 2.4-1.5 2.3 1.5v-19l-2.3 1.5-2.4-1.5L12 4 9.7 2.5 7.3 4Z"/><path d="M9 9h6M9 13h6"/>'),
 "sun": svg('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'),
 "snow": svg('<path d="M12 2v20M4.2 7l15.6 10M4.2 17 19.8 7"/><path d="m9 4 3 2 3-2M9 20l3-2 3 2"/>'),
 "users": svg('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14a6.5 6.5 0 0 1 3.5 6"/>'),
 "doc": svg('<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9Z"/><path d="M14 3v6h6"/><path d="m9 15 2 2 4-4"/>'),
 "mail": svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>'),
 "phone": svg('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2Z"/>'),
 "clock": svg('<circle cx="12" cy="12" r="9.5"/><path d="M12 7v5l3 2"/>'),
 "arrow": svg('<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>'),
 "menu": svg('<path d="M4 7h16M4 12h16M4 17h16"/>'),
}

def pic(name, alt, w, h, cls="", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture><source srcset="images/{name}.webp" type="image/webp">'
            f'<img src="images/{name}.png" alt="{alt}" width="{w}" height="{h}" class="{cls}" {load} decoding="async"></picture>')

NAV = [("index.html#why", "Why Clear Choice"), ("index.html#services", "Services"), ("consultancy.html", "Consultancy"),
       ("index.html#how-it-works", "How it Works"), ("index.html#about", "About Us")]

ORG = {
  "@context": "https://schema.org", "@type": "LocalBusiness",
  "name": "Clear Choice Utilities", "legalName": "Mac Fin Client Services Limited",
  "url": DOMAIN + "/", "logo": DOMAIN + "/images/logo.png", "image": DOMAIN + "/images/og-image.jpg",
  "email": EMAIL, "telephone": TEL, "areaServed": "GB",
  "description": "Independent business utility brokers helping UK companies find the best deals on gas, electricity, broadband, water and waste, with consultancy for overseas projects including the UAE.",
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
     "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "08:30", "closes": "18:00"}],
}

def page(slug, title, desc, body, current="", base=False, schema=True):
    canon = DOMAIN + "/" + ("" if slug == "index" else slug)
    nav = "\n".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == slug + ".html" else ""}>{t}</a></li>' for h, t in NAV)
    cur = ' aria-current="page"' if current == "contact" else ""
    ld = f'<script type="application/ld+json">{json.dumps(ORG)}</script>' if schema else ""
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{'<base href="/">' if base else ''}
<title>{title}</title>
<meta name="description" content="{desc}">
{'<meta name="robots" content="noindex">' if base else f'<link rel="canonical" href="{canon}">'}
<meta name="theme-color" content="#0b1d3a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Clear Choice Utilities">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAIN}/images/og-image.jpg">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="images/favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <nav class="container nav" aria-label="Main">
    <a class="brand" href="index.html" aria-label="Clear Choice Utilities">{pic("logo","Clear Choice – Business Utility Specialists",480,116,eager=True)}</a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu">{I["menu"]}</button>
    <ul class="nav-links" id="nav-links">
      {nav}
      <li><a class="btn btn-lime" href="contact.html"{cur}>Get a Free Quote</a></li>
    </ul>
  </nav>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        {pic("logo-white","Clear Choice Utilities",480,98,"footer-logo")}
        <p>Independent utility brokers helping businesses across the UK find the best deals on gas, electricity, broadband, water and waste services, with consultancy for overseas projects.</p>
      </div>
      <div>
        <h3>Contact</h3>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="tel:{TEL}">{PHONE}</a></li>
          <li>Mon–Fri: 8:30am – 6:00pm</li>
        </ul>
      </div>
      <div>
        <h3>Information</h3>
        <ul>
          <li><a href="index.html#services">Our services</a></li>
          <li><a href="consultancy.html">Consultancy</a></li>
          <li><a href="contact.html">Contact us</a></li>
          <li><a href="privacy-policy.html">Privacy policy</a></li>
          <li><a href="complaints.html">Complaints</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-legal">
      <p>Clear Choice Utilities is a trading style of Mac Fin Client Services Limited, registered in England, Company Number 8774179. Clear Choice Utilities is registered with the Energy Ombudsman for Alternative Dispute Resolution, membership C35MACF01.</p>
      <p>&copy; {YEAR} Clear Choice Utilities. All rights reserved.</p>
    </div>
  </div>
</footer>
<script src="js/main.js" defer></script>
</body>
</html>
'''

SERVICES = [
 ("gas","Gas","Find the best gas rates and services tailored to your business needs."),
 ("elec","Electricity","Compare top electricity providers and cut your business energy bills."),
 ("broad","Broadband","Save money with the best deals on fast, reliable business internet and phone lines."),
 ("water","Water","Optimise business water usage and reduce costs with tailored procurement."),
 ("waste","Waste","Cost-effective commercial waste management and recycling for your business."),
]

def cards():
    out = "".join(f'''
      <article class="card"><div class="icon {k}">{I[k]}</div><h3>{t}</h3><p>{d}</p></article>''' for k, t, d in SERVICES)
    out += f'''
      <article class="card card-cta"><span class="eyebrow" style="color:var(--lime);margin-bottom:8px">New</span><h3>Overseas consultancy</h3><p>Utility planning, procurement and cost control for projects abroad, with a particular focus on the UAE.</p><a class="btn btn-lime" href="consultancy.html">Find out more {I["arrow"].replace('<svg','<svg width="18" height="18"')}</a></article>'''
    return out

HOME = f'''
<section class="hero">
  <div class="container">
    <div class="hero-inner">
      <span class="eyebrow">Your trusted utility partner</span>
      <h1>Experts in business utilities</h1>
      <p class="lead">Independent advice helping businesses across the UK find the best utility deals. Saving you time and money.</p>
      <div class="hero-actions">
        <a class="btn btn-lime" href="contact.html">Get a free quote</a>
        <a class="btn btn-ghost" href="tel:{TEL}">Call {PHONE}</a>
      </div>
    </div>
  </div>
</section>

<section class="benefits" id="why" aria-label="Why Clear Choice">
  <div class="container grid">
    <div class="benefit"><div class="icon">{I["check"]}</div><div><h3>Expert guidance</h3><p>Independent specialists who know the market inside out, working on your behalf.</p></div></div>
    <div class="benefit"><div class="icon">{I["switch"]}</div><div><h3>Effortless switching</h3><p>We manage the whole process, from comparison to switch.</p></div></div>
    <div class="benefit"><div class="icon">{I["pound"]}</div><div><h3>Great savings</h3><p>Our comparisons consistently uncover deals that cut your utility bills.</p></div></div>
  </div>
</section>

<section class="section" id="services">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Our services</span>
      <h2>Everything you need to manage and reduce your utility costs</h2>
    </div>
    <div class="services-grid">{cards()}
    </div>
  </div>
</section>

<section class="section how" id="how-it-works">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow" style="color:var(--lime)">How it works</span>
      <h2>Three simple steps to better utility deals</h2>
    </div>
    <ol class="steps">
      <li class="step"><span class="step-num">1</span><h3>Tell us your needs</h3><p>Fill in a short enquiry form or give us a call. We'll ask a few questions about your current setup and what you're looking for.</p></li>
      <li class="step"><span class="step-num">2</span><h3>We compare the market</h3><p>Our team searches the whole market on your behalf to identify the most competitive deals available for your circumstances.</p></li>
      <li class="step"><span class="step-num">3</span><h3>You switch</h3><p>We manage the entire switching process for you. There's no disruption to your supply.</p></li>
    </ol>
  </div>
</section>

<section class="section" id="about">
  <div class="container about">
    <div class="about-copy">
      <span class="eyebrow">About us</span>
      <h2>Independent utility brokers working for you</h2>
      <p>Clear Choice Utilities is a trading style of Mac Fin Client Services Limited, an independent broker helping businesses across the UK find the right deals on gas, electricity, broadband, water and waste services.</p>
      <p>We are not tied to any single supplier. Our job is to search the whole market and present you with the most suitable options, then handle the process from start to finish so you don't have to.</p>
    </div>
    <ul class="feature-list">
      <li class="feature"><div class="icon">{I["market"]}</div><div><h3>Whole-of-market access</h3><p>We compare deals from across the market, not just a panel of preferred suppliers.</p></div></li>
      <li class="feature"><div class="icon">{I["building"]}</div><div><h3>Single sites to full portfolios</h3><p>Whether you run one premises or manage a multi-site commercial portfolio, we tailor our service to your needs.</p></div></li>
      <li class="feature"><div class="icon">{I["doc"]}</div><div><h3>We handle the paperwork</h3><p>From comparison through to switch completion, we manage the process on your behalf.</p></div></li>
    </ul>
  </div>
</section>
'''

CTA = f'''
<section class="cta-band">
  <div class="container">
    <h2>Ready to make the switch?</h2>
    <p>Get started with Clear Choice Utilities today. Contact us to learn how we can help you.</p>
    <div class="hero-actions">
      <a class="btn btn-lime" href="contact.html">Get a free quote</a>
      <a class="btn btn-ghost" href="tel:{TEL}">Call {PHONE}</a>
    </div>
  </div>
</section>
'''

def phero(title, sub):
    return f'''
<section class="hero page-hero">
  <div class="container"><div class="hero-inner">
    <h1>{title}</h1>
    <p class="lead" style="margin:0">{sub}</p>
  </div></div>
</section>'''

opts = "".join(f"<option>{t}</option>" for _, t, _ in SERVICES) + "<option>Consultancy (overseas / UAE projects)</option><option>More than one service</option>"
CONTACT = phero("Get in touch", "Contact us for tailored solutions and a free, no-obligation quote.") + f'''
<section class="section">
  <div class="container contact-grid">
    <div>
      <span class="eyebrow">Make an enquiry</span>
      <h2>Let's find you a better deal</h2>
      <p>Contact us on the channels below or fill in your details and we'll get back to you with the best options available.</p>
      <ul class="contact-list">
        <li><div class="icon">{I["mail"]}</div><div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li><div class="icon">{I["phone"]}</div><div><small>Phone</small><a href="tel:{TEL}">{PHONE}</a></div></li>
        <li><div class="icon">{I["clock"]}</div><div><small>Hours</small><span>Mon–Fri: 8:30am – 6:00pm</span></div></li>
      </ul>
    </div>
    <div class="form-card">
      <form id="enquiry" action="https://formsubmit.co/{EMAIL}" method="POST" novalidate>
        <input type="hidden" name="_subject" value="New enquiry from clearchoiceutilities.co.uk">
        <input type="hidden" name="_template" value="table">
        <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="form-row">
          <div class="field"><label for="f-name">Full name <span class="req">*</span></label><input id="f-name" name="Name" autocomplete="name" required></div>
          <div class="field"><label for="f-email">Email address <span class="req">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="f-phone">Phone number <span class="req">*</span></label><input id="f-phone" name="Phone" type="tel" autocomplete="tel" required></div>
          <div class="field"><label for="f-company">Company name</label><input id="f-company" name="Company" autocomplete="organization" placeholder="Optional"></div>
        </div>
        <div class="field"><label for="f-service">Service of interest <span class="req">*</span></label>
          <select id="f-service" name="Service" required><option value="">Please select…</option>{opts}</select></div>
        <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="Message" placeholder="Tell us more about your requirements…"></textarea></div>
        <p class="consent">By submitting this form you agree to us contacting you about your enquiry. See our <a href="privacy-policy.html">privacy policy</a>.</p>
        <button class="btn btn-lime" type="submit">Send enquiry</button>
        <p class="form-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>
'''

PRIVACY = phero("Privacy policy", "How Clear Choice Utilities collects, uses and protects your personal data.") + f'''
<section class="section">
  <div class="container">
    <article class="prose">
      <h2>1. Who we are</h2>
      <p>Clear Choice Utilities is a trading style of Mac Fin Client Services Limited, registered in England, Company Number 8774179. We act as data controller in respect of personal data collected through this website and our services.</p>
      <h2>2. What data we collect</h2>
      <p>We may collect your name, email address, phone number, company name, and details about your utility requirements when you submit an enquiry through our website or contact us directly.</p>
      <h2>3. How we use your data</h2>
      <p>Your data is used solely to respond to your enquiry, provide utility comparison services, and (with your consent) send you relevant information about our services. We do not sell your data to third parties.</p>
      <h2>4. Sharing your data</h2>
      <p>We may share your data with utility suppliers and partners where necessary to fulfil your enquiry, and with third-party processors (such as IT service providers) who support our operations. All processors are bound by appropriate data processing agreements.</p>
      <h2>5. Your rights</h2>
      <p>Under UK GDPR, you have the right to access, rectify, or erase your personal data, to restrict or object to its processing, and to data portability. To exercise any of these rights, please contact us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
      <h2>6. Retention</h2>
      <p>We retain personal data for as long as necessary to fulfil the purpose for which it was collected, or as required by law. Enquiry data is typically retained for up to 6 years.</p>
      <h2>7. Contact &amp; complaints</h2>
      <p>For any data protection queries, contact us at <a href="mailto:{EMAIL}">{EMAIL}</a> or <a href="tel:{TEL}">{PHONE}</a>. You also have the right to lodge a complaint with the Information Commissioner's Office (ICO) at <a href="https://ico.org.uk" rel="noopener">ico.org.uk</a>.</p>
    </article>
  </div>
</section>
'''

COMPLAINTS = phero("Complaints procedure", "All complaints are handled with courtesy and respect. We aim to resolve any concern quickly and fairly.") + f'''
<section class="section">
  <div class="container">
    <article class="prose">
      <h2>How to make a complaint</h2>
      <p>You can contact us by phone, in person, or in writing (including by email):</p>
      <ul>
        <li>Email: <a href="mailto:mark@clearchoiceutilities.co.uk">mark@clearchoiceutilities.co.uk</a></li>
        <li>Phone: <a href="tel:{TEL}">{PHONE}</a></li>
      </ul>
      <h2>Our process</h2>
      <ol class="process">
        <li><span class="step-num">1</span><div><strong>Acknowledgement</strong>We will acknowledge your complaint within 1 working day of receipt.</div></li>
        <li><span class="step-num">2</span><div><strong>Investigation &amp; response</strong>We will fully investigate and aim to provide a full response within 8 weeks.</div></li>
        <li><span class="step-num">3</span><div><strong>Resolution</strong>Remedies may include an apology, a goodwill gesture, compensation, or a combination of all three.</div></li>
      </ol>
      <h2>Unresolved complaints: Energy Ombudsman</h2>
      <p>If your complaint remains unresolved after 8 weeks, or you are not satisfied with our response, you may refer your complaint to the <a href="https://www.energyombudsman.org" rel="noopener">Energy Ombudsman</a> (Energy Brokers). This service is impartial and free to use.</p>
      <p class="note">Clear Choice Utilities is registered with the Energy Ombudsman for Alternative Dispute Resolution, membership C35MACF01.</p>
    </article>
  </div>
</section>
'''


CONSULTANCY = phero("Consultancy services", "Independent utility consultancy for overseas projects, with specialist support for businesses and developments in the UAE.") + f'''
<section class="section">
  <div class="container about">
    <div class="about-copy">
      <span class="eyebrow">Overseas projects</span>
      <h2>Your utilities, handled wherever you build or operate</h2>
      <p>Taking a business, a fit-out or a development overseas brings a new set of utility rules, authorities and costs. Clear Choice Utilities brings the same independent, whole-of-market thinking we use for UK businesses to projects abroad, so you plan accurately, avoid surprises and keep running costs under control.</p>
      <p>We work as an extension of your team, from early feasibility through to handover and day-to-day operation, with one point of contact who understands both the UK and the local market.</p>
    </div>
    <ul class="feature-list">
      <li class="feature"><div class="icon">{I["globe"]}</div><div><h3>Specialist UAE focus</h3><p>Hands-on knowledge of how utilities are supplied, billed and regulated across the Emirates.</p></div></li>
      <li class="feature"><div class="icon">{I["users"]}</div><div><h3>One point of contact</h3><p>A single consultant who coordinates authorities, suppliers, contractors and your UK head office.</p></div></li>
      <li class="feature"><div class="icon">{I["check"]}</div><div><h3>Independent advice</h3><p>We are not tied to any supplier or contractor, so our recommendations are based only on what is right for your project.</p></div></li>
    </ul>
  </div>
</section>

<section class="section" style="background:#fff;border-block:1px solid var(--line)">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">What we do</span>
      <h2>Consultancy services for overseas projects</h2>
    </div>
    <div class="services-grid">
      <article class="card"><div class="icon">{I["plan"]}</div><h3>Utility planning for new projects</h3><p>Early advice on supply requirements, connection applications, load estimates, deposits and lead times, so utilities never hold up your programme.</p></article>
      <article class="card"><div class="icon">{I["receipt"]}</div><h3>Bill validation &amp; cost recovery</h3><p>We check tariffs, meter readings and charges against your actual usage and recover overcharges and incorrect deposits.</p></article>
      <article class="card"><div class="icon">{I["elec"]}</div><h3>Energy &amp; water management</h3><p>Consumption monitoring, benchmarking and practical recommendations that reduce demand and running costs across your sites.</p></article>
      <article class="card"><div class="icon">{I["snow"]}</div><h3>District cooling advice</h3><p>Reviewing cooling agreements, capacity and consumption charges before you sign, and checking bills once you are operating.</p></article>
      <article class="card"><div class="icon">{I["sun"]}</div><h3>Solar &amp; sustainability</h3><p>Feasibility for on-site solar and efficiency upgrades, and support with sustainability reporting for investors and head office.</p></article>
      <article class="card"><div class="icon">{I["broad"]}</div><h3>Telecoms, waste &amp; facilities</h3><p>Procuring business connectivity, waste collection and recycling contracts, and other site services on competitive terms.</p></article>
    </div>
  </div>
</section>

<section class="section">
  <div class="container about">
    <div class="about-copy">
      <span class="eyebrow">Focus on the UAE</span>
      <h2>Navigating utilities in the Emirates</h2>
      <p>Electricity and water in the UAE are supplied by authorities in each emirate, such as DEWA in Dubai and SEWA in Sharjah, and each has its own tariffs, connection process and deposit rules. Many developments also rely on district cooling, which carries its own capacity and consumption charges.</p>
      <p>That makes careful planning and regular bill checks the biggest opportunities to save. We help you understand the costs before you commit, deal with the right authority for each site, and keep an independent eye on charges once you are up and running.</p>
    </div>
    <ul class="feature-list">
      <li class="feature"><div class="icon">{I["building"]}</div><div><h3>Developers &amp; contractors</h3><p>Utility input from design through to connection and handover.</p></div></li>
      <li class="feature"><div class="icon">{I["globe"]}</div><div><h3>UK businesses expanding to the UAE</h3><p>Setting up offices, retail, hospitality or warehouse space with costs understood from day one.</p></div></li>
      <li class="feature"><div class="icon">{I["pound"]}</div><div><h3>Property owners &amp; investors</h3><p>Managing utility costs across residential, commercial and mixed-use portfolios.</p></div></li>
    </ul>
  </div>
</section>

<section class="section how">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow" style="color:var(--lime)">How we work</span>
      <h2>A clear process from first call to ongoing support</h2>
    </div>
    <ol class="steps">
      <li class="step"><span class="step-num">1</span><h3>Discovery</h3><p>We learn about your project, locations, timescales and current or planned utility arrangements.</p></li>
      <li class="step"><span class="step-num">2</span><h3>Review &amp; recommendations</h3><p>We assess requirements, costs and risks, and set out clear options with the savings and timings for each.</p></li>
      <li class="step"><span class="step-num">3</span><h3>Delivery &amp; ongoing support</h3><p>We manage applications, contracts and suppliers for you, then keep monitoring bills and performance.</p></li>
    </ol>
  </div>
</section>

<section class="cta-band">
  <div class="container">
    <h2>Planning a project overseas?</h2>
    <p>Tell us about your project and we'll explain how we can help, with no obligation.</p>
    <div class="hero-actions">
      <a class="btn btn-lime" href="contact.html">Discuss your project</a>
      <a class="btn btn-ghost" href="tel:{TEL}">Call {PHONE}</a>
    </div>
  </div>
</section>
'''

NOTFOUND = '''
<section class="section notfound">
  <div class="container">
    <p class="code">404</p>
    <h1 style="font-size:2rem">Page not found</h1>
    <p>Sorry, we couldn't find that page. It may have moved.</p>
    <div class="hero-actions" style="justify-content:center"><a class="btn btn-lime" href="index.html">Back to Clear Choice</a><a class="btn" style="box-shadow:inset 0 0 0 2px var(--line);color:var(--navy)" href="contact.html">Contact us</a></div>
  </div>
</section>'''

PAGES = [
 ("index", "Clear Choice Utilities | Business Utility Brokers UK",
  "Independent business utility brokers helping UK companies compare and switch gas, electricity, broadband, water and waste. Free, no-obligation quotes.", HOME + CTA, ""),
 ("contact", "Contact Us | Free Utility Quote | Clear Choice Utilities",
  "Get a free, no-obligation utility quote. Call 0116 283 5032 or send an enquiry and our independent brokers will find you the best deals.", CONTACT, "contact"),
 ("consultancy", "Utility Consultancy for Overseas &amp; UAE Projects | Clear Choice Utilities",
  "Independent utility consultancy for overseas projects, specialising in the UAE: utility planning, bill validation, district cooling, solar and cost control.", CONSULTANCY, ""),
 ("privacy-policy", "Privacy Policy | Clear Choice Utilities",
  "How Clear Choice Utilities (Mac Fin Client Services Limited) collects, uses and protects your personal data under UK GDPR.", PRIVACY + CTA, ""),
 ("complaints", "Complaints Procedure | Clear Choice Utilities",
  "How to make a complaint to Clear Choice Utilities, our response times, and how to refer a complaint to the Energy Ombudsman.", COMPLAINTS + CTA, ""),
]

os.makedirs(OUT, exist_ok=True)
for slug, title, desc, body, cur in PAGES:
    open(os.path.join(OUT, slug + ".html"), "w").write(page(slug, title, desc, body, cur))
open(os.path.join(OUT, "404.html"), "w").write(page("404", "Page not found | Clear Choice Utilities", "Page not found.", NOTFOUND, base=True, schema=False))

open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f'  <url><loc>{DOMAIN}/{"" if s=="index" else s}</loc><lastmod>{datetime.date.today()}</lastmod></url>\n' for s, *_ in PAGES) + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
open(os.path.join(OUT, "_redirects"), "w").write("/privacypolicy  /privacy-policy  301\n/index  /  301\n")
open(os.path.join(OUT, "_headers"), "w").write("""/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: SAMEORIGIN
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
/images/*
  Cache-Control: public, max-age=31536000, immutable
/css/*
  Cache-Control: public, max-age=604800
/js/*
  Cache-Control: public, max-age=604800
""")
print("built", OUT)
