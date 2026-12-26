# Generates the inner pages of andyaltahawisec.com from the WP theme's content.
# Run from the repo root: python tools/build-pages.py
import re, html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = pathlib.Path(r"C:\Users\aadam\AppData\Local\Temp\claude\s\371147215644\scratchpad\pages")
PHP = pathlib.Path(r"C:\andyaltahawiSEC-\wp-content\themes\andyaltahawi-sec")

WA = "https://wa.me/19495292500?text=Hello%20Mr.%20Altahawi%2C%20I%20would%20like%20to%20discuss%20a%20listing%20%2F%20filing%20matter."

NAV = [
    ("/about/", "About"),
    ("/edgar-filing-services/", "EDGAR filing"),
    ("/direct-nasdaq-listings/", "NASDAQ listings"),
    ("/direct-nyse-listings/", "NYSE listings"),
    ("/equity-line-facility/", "Equity line"),
    ("/legal-affairs/", "Legal affairs"),
    ("/faq/", "FAQ"),
    ("/record/", "The record"),
    ("/contact/", "Contact"),
]

DESC = {
    "about": "About Andy Altahawi: SVP of Investment Banking at Prudential Securities (1994 to 1998), founder of Adamson Brothers (SEC/FINRA broker-dealer 1998 to 2007, CRD #46684), international attorney admitted 1988, Ph.D. in Finance from the University of Szeged. Series 3, 4, 6, 7, 24, 55, 63, 65, 79. NASDAQ and NYSE listing advisor.",
    "edgar-filing-services": "Full-service SEC EDGAR filing agent: EDGARization of S-1, Form 1-A Regulation A+, 10-K, 10-Q, 8-K, Form D, DEF 14A; Inline XBRL tagging; Section 16 Forms 3, 4, 5; Schedules 13D/13G; Form 13F and 13H; SEDAR+ Canada. 24/7 rush filings with a named specialist.",
    "direct-nasdaq-listings": "Direct NASDAQ listing advisory: going public without an IPO. NASDAQ direct listing requirements, uplisting from OTC markets, issuer-driven Regulation A+ mini-IPO offerings, S-1 registration, no lock-up, lower cost, market-set pricing. NASDAQ listing advisor Andy Altahawi.",
    "direct-nyse-listings": "Direct NYSE listing advisory: New York Stock Exchange direct listing requirements: $100 million market value, 400 round lot shareholders, $4.00 share price, 1.1 million public shares, NYSE governance standards. Non-IPO listing strategy by Andy Altahawi.",
    "equity-line-facility": "Equity line of credit (ELOC) facilities up to $750 million for newly listed companies: issuer-driven, market-priced institutional funding, structured and referred to a non-affiliate institutional investor, as a lower-cost alternative to bonds or firm-commitment equity offerings. Structured by Andy Altahawi, Adamson Brothers.",
    "legal-affairs": "SEC compliance and public company reporting (10-K, 10-Q, 8-K, Sections 13 and 16, Sarbanes-Oxley, Regulation FD), cross-border M&A, foreign issuer structuring for U.S. market entry, and international commercial arbitration. Andy Altahawi, international attorney admitted to the bar in 1988.",
    "record": "Record and Regulatory History of Andy Altahawi: the four-decade career record with primary sources, maintained on his official website andyaltahawi.com.",
    "record/longfin-statement": "Mr. Altahawi's statement concerning the Longfin matter is published on his official website, andyaltahawi.com.",
    "contact": "Contact Andy Altahawi for confidential consultations on NASDAQ and NYSE direct listings, SEC EDGAR filings, issuer-driven Regulation A+ offerings, equity line facilities, and cross-border matters. Email info@directlylisted.com or WhatsApp +1 949-529-2500.",
    "sec-comments": "Andy Altahawi public SEC comments on certain regulations discussed in the public discourse: the Trade-Through Rule and locked and crossed markets provisions of Regulation NMS (S7-2026-20), the 24-hour trading roundtable (4-913), electronic delivery under the federal securities laws (S7-2026-25), and Regulation Crypto Assets (S7-2026-27), with each full comment letter as filed (PDF).",
    "faq": "SEC filings FAQ with direct answers: what Forms S-1, F-1, and 1-A are, EDGAR filing and Edgarization, Inline XBRL tagging, Forms 10-K, 10-Q, and 8-K, Section 16 Forms 3, 4, 5 and Schedules 13D/13G, Foreign Private Issuer status, and the ongoing reporting obligations after a listing.",
    "gallery": "Photo gallery of Andy Altahawi: at the New York Stock Exchange, the NASDAQ MarketSite in Times Square, on Wall Street, and at the cross-border desk in Dubai.",
    "sitemap": "Sitemap of andyaltahawisec.com: exchange listings, EDGAR filing services, the regulatory record, public SEC comments, gallery, and contact.",
}

TITLE = {
    "about": "About Andy Altahawi",
    "edgar-filing-services": "EDGAR Filing Services",
    "faq": "SEC Filings: Frequently Asked Questions",
    "direct-nasdaq-listings": "Direct NASDAQ Listings",
    "direct-nyse-listings": "Direct NYSE Listings",
    "equity-line-facility": "Equity Line Facility",
    "legal-affairs": "Legal Affairs",
    "record": "Record and Regulatory History",
    "record/longfin-statement": "The Longfin Matter: Statement",
    "sec-comments": "Andy Altahawi Public SEC Comments on Certain Regulations",
    "gallery": "Gallery",
    "sitemap": "Sitemap",
    "contact": "Contact",
}

# One figure per service page: the user's own photographs replace the Unsplash hotlinks.
IMG = {
    "about": ("andy-altahawi-boardroom-portrait.jpg", "Andy Altahawi, boardroom portrait"),
    "edgar-filing-services": ("andy-altahawi-executive-desk.jpg", "At the executive desk: where filings are prepared"),
    "direct-nasdaq-listings": ("andy-altahawi-nasdaq-marketsite.jpg", "At the NASDAQ MarketSite, Times Square"),
    "direct-nyse-listings": ("andy-altahawi-nyse-opening-bell.jpg", "At the New York Stock Exchange opening bell"),
    "equity-line-facility": ("andy-altahawi-exchange-wall.jpg", "At the exchange wall"),
    "legal-affairs": ("andy-altahawi-dubai-office.jpg", "At the cross-border desk in Dubai"),
}

VERBATIM = {"record", "record/longfin-statement"}  # regulatory pages: text untouched

# The regulatory pages mirror the primary publication on andyaltahawi.com and canonicalize there.
CANONICAL = {
    "record": "https://andyaltahawi.com/record/",
    "record/longfin-statement": "https://andyaltahawi.com/record/longfin-statement/",
}

OG_IMG = {"gallery": "andy-altahawi-nyse-opening-bell.jpg"}

# Board-like pages span the container; everything else reads as a centred document.
WIDE = {"gallery", "sitemap", "contact"}


def keywords():
    src = (PHP / "inc" / "seo-keywords.php").read_text(encoding="utf-8")
    body = src.split("return array(", 1)[1]
    return ", ".join(m.replace("\\'", "'") for m in re.findall(r"'((?:[^'\\]|\\.)+)',", body))


def clean_dashes(text):
    text = text.replace("&mdash;", "\u2014").replace("&ndash;", "\u2013")
    text = re.sub(r"(\d)\s*[\u2013\u2014]\s*(\d)", r"\1 to \2", text)
    text = re.sub(r"\s+[\u2013\u2014]\s+", ", ", text)
    text = text.replace("\u2014", ", ").replace("\u2013", ", ")
    return text


def swap_image(slug, content):
    """Strip the page's inline image out of the prose; it moves to the rail."""
    fig = ""
    if slug in IMG:
        f, cap = IMG[slug]
        fig = (f'<figure class="card"><img src="/img/gallery/{f}" alt="{cap}" loading="lazy" width="1600" height="1067">'
               f"<figcaption><b>{cap}</b></figcaption></figure>")
    content = re.sub(r'<figure class="img-frame">.*?</figure>', "", content, count=1, flags=re.S)
    return content, fig


RAIL_CARD = '''<div class="rail-card">
      <p class="rail-title">Talk to the desk</p>
      <p>Filings, listings and cross-border matters, in confidence.</p>
      <a class="btn" href="/contact/">Request a consultation</a>
      <div class="rail-links">
        <a href="mailto:info@directlylisted.com">info@directlylisted.com</a>
        <a href="https://wa.me/19495292500?text=Hello%20Mr.%20Altahawi%2C%20I%20would%20like%20to%20discuss%20a%20listing%20%2F%20filing%20matter.">WhatsApp +1 949-529-2500</a>
      </div>
    </div>'''


def faq_items():
    src = (PHP / "inc" / "page-content.php").read_text(encoding="utf-8")
    body = src.split("function aa_sec_faq_items", 1)[1].split("function aa_sec_faq_page_html", 1)[0]
    items = []
    for q, a in re.findall(r"'q' => '((?:[^'\\]|\\.)*)',\s*'a' => '((?:[^'\\]|\\.)*)',", body):
        items.append((q.replace("\\'", "'"), a.replace("\\'", "'")))
    return items


def faq_content():
    parts = ['<p><strong>Direct answers on SEC filings and the EDGAR process.</strong> The forms, the formats, and the obligations that follow a listing: each answer opens with the short version, then the detail. For the full service description, see <a href="/edgar-filing-services/">EDGAR Filing Services</a>.</p>']
    for q, a in faq_items():
        parts.append(f"<h2>{q}</h2>\n{a}")
    parts.append('<p><a href="/contact/">Ask a filing question</a>: include your form type and deadline, and mark urgent requests "RUSH".</p>')
    return "\n\n".join(parts)


def faq_jsonld():
    strip = lambda s: re.sub(r"<[^>]+>", "", clean_dashes(s)).strip()
    ents = [{"@type": "Question", "name": strip(q),
             "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faq_items()]
    g = {"@context": "https://schema.org", "@type": "FAQPage",
         "@id": "https://andyaltahawisec.com/faq/#faq", "mainEntity": ents}
    return '<script type="application/ld+json">' + json.dumps(g, ensure_ascii=False) + "</script>"


def gallery_photos():
    src = (PHP / "template-gallery.php").read_text(encoding="utf-8")
    pat = re.compile(r"array\(\s*'gallery/([^']+\.jpg)',\s*'((?:[^'\\]|\\.)*)',\s*'((?:[^'\\]|\\.)*)',\s*'([^']*)'\s*\)")
    return [(f, t.replace("\\'", "'"), c.replace("\\'", "'"), p.rstrip(";"))
            for f, t, c, p in pat.findall(src)]


def gallery_content():
    figs = []
    for f, t, c, p in gallery_photos():
        style = f' style="{p}"' if p else ""
        figs.append(f'<figure class="card"><img src="/img/gallery/{f}" alt="{html.escape(clean_dashes(t))}" loading="lazy"{style}>'
                    f"<figcaption><b>{clean_dashes(t)}</b><span>{clean_dashes(c)}</span></figcaption></figure>")
    intro = (SRC / "gallery.html").read_text(encoding="utf-8").strip()
    return clean_dashes(intro) + '\n<div class="gallery-grid">\n' + "\n".join(figs) + "\n</div>"


def sitemap_content():
    groups = [
        ("Practice", [("/", "Home")] + [(h, l) for h, l in NAV if l not in ("About", "The record", "Contact", "FAQ")] + [("/faq/", "SEC Filings FAQ")]),
        ("Firm", [("/about/", "About"), ("/gallery/", "Gallery"), ("/record/", "Record and Regulatory History"),
                  ("/record/longfin-statement/", "The Longfin Matter: Statement"), ("/sec-comments/", "Public SEC Comments")]),
        ("Contact", [("/contact/", "Contact"), ("mailto:info@directlylisted.com", "info@directlylisted.com"),
                     (WA, "WhatsApp +1 949-529-2500")]),
    ]
    cols = []
    for head, links in groups:
        lis = "\n".join(f'<li><a href="{h}">{l}</a></li>' for h, l in links)
        cols.append(f"<section>\n<h2>{head}</h2>\n<ul>\n{lis}\n</ul>\n</section>")
    return "<p>Every page on this site, in one place.</p>\n" + '<div class="sitemap-grid">\n' + "\n".join(cols) + "\n</div>"


def contact_content():
    return f'''<p>Consultations on exchange listings, EDGAR filings, cross-border transactions, and international disputes are confidential and without obligation. Nothing submitted here creates an attorney-client or advisory relationship.</p>
<div class="contact-actions">
<a class="btn" href="mailto:info@directlylisted.com">Email info@directlylisted.com</a>
<a class="btn btn--quiet" href="{WA}" target="_blank" rel="noopener">WhatsApp +1 949-529-2500</a>
</div>
<div class="contact-grid">
<section class="card"><h2>Direct</h2><p>Email <a href="mailto:info@directlylisted.com">info@directlylisted.com</a> or message <a href="{WA}" target="_blank" rel="noopener">+1 949-529-2500</a> on WhatsApp. A reply usually comes the same business day.</p></section>
<section class="card"><h2>Filing desk</h2><p>EDGAR filings are accepted around the clock, including rush and same-day submissions. Mark urgent filing requests "RUSH" in the subject line.</p></section>
<section class="card"><h2>Related</h2><p><a href="https://www.directlylisted.com" target="_blank" rel="noopener">directlylisted.com</a>, the direct listing advisory platform, and <a href="https://andyaltahawi.com" target="_blank" rel="noopener">andyaltahawi.com</a>, the official record site.</p></section>
</div>'''


def breadcrumb_jsonld(slug, h1, crumb_extra):
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://andyaltahawisec.com/"}]
    if crumb_extra:
        items.append({"@type": "ListItem", "position": 2, "name": crumb_extra[1],
                      "item": f"https://andyaltahawisec.com{crumb_extra[0]}"})
    items.append({"@type": "ListItem", "position": len(items) + 1, "name": h1,
                  "item": f"https://andyaltahawisec.com/{slug}/"})
    g = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}
    return '<script type="application/ld+json">' + json.dumps(g, ensure_ascii=False) + "</script>"


def shell(slug, h1, content, crumb_extra=None, extra_head=""):
    path = "/" if slug == "" else f"/{slug}/"
    canonical = CANONICAL.get(slug, f"https://andyaltahawisec.com{path}")
    title = f"{TITLE[slug]} | Andy Altahawi" if slug else TITLE[slug]
    og_file = OG_IMG.get(slug) or (IMG.get(slug) or ("andy-altahawi-boardroom-portrait.jpg",))[0]
    og_image = f"https://andyaltahawisec.com/img/gallery/{og_file}"
    desc_attr = html.escape(DESC[slug], quote=True)
    seo_head = f'''<meta name="keywords" content="{html.escape(keywords(), quote=True)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Andy Altahawi | SEC Filings and Capital Markets">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{desc_attr}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title, quote=True)}">
<meta name="twitter:description" content="{desc_attr}">
'''
    extra_head = seo_head + breadcrumb_jsonld(slug, h1, crumb_extra) + "\n" + extra_head
    nav_items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == path or (slug.startswith("record") and href == "/record/") else ""
        nav_items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    nav_html = "\n        ".join(nav_items)
    crumb = f'<a href="/">Home</a> / '
    if crumb_extra:
        crumb += f'<a href="{crumb_extra[0]}">{crumb_extra[1]}</a> / '
    crumb += h1
    head = f'''  <header class="page-head">
    <p class="crumb">{crumb}</p>
    <h1>{h1}</h1>
    <hr class="rule">
  </header>'''
    if slug in WIDE:
        body = f'{head}\n  <div class="page-body">\n{content}\n  </div>'
    else:
        content, fig = swap_image(slug, content)
        rail = ("    " + fig + "\n" if fig else "") + "    " + RAIL_CARD
        body = (f'{head}\n  <div class="doc-grid">\n  <div class="entry">\n{content}\n  </div>\n'
                f'  <aside class="doc-rail" aria-label="Contact">\n{rail}\n  </aside>\n  </div>')
    return f'''<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(DESC[slug], quote=True)}">
<link rel="icon" type="image/svg+xml" href="/img/logo.svg">
<link rel="canonical" href="{canonical}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@700&family=Onest:wght@400;500;700&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css">
<script>document.documentElement.classList.add('js');</script>
{extra_head}</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>

<header class="masthead">
  <div class="container">
    <a class="brand" href="/" aria-label="Andy Altahawi, home">
      <img src="/img/logo.svg" alt="" width="44" height="44">
      <span class="brand-text">
        <span class="brand-name">Andy Altahawi</span>
        <span class="brand-tag">SEC filings and capital markets</span>
      </span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav id="site-nav" class="masthead-nav" aria-label="Primary">
      <ul>
        {nav_html}
      </ul>
    </nav>
    <p class="masthead-contact">
      <a href="mailto:info@directlylisted.com">info@directlylisted.com</a>
      <a href="https://wa.me/19495292500?text=Hello%20Mr.%20Altahawi%2C%20I%20would%20like%20to%20discuss%20a%20listing%20%2F%20filing%20matter.">WhatsApp +1 949-529-2500</a>
    </p>
  </div>
</header>

<main id="main">
<div class="container">
{body}
</div>
</main>

{footer()}
<script src="/js/site.js" defer></script>
</body>
</html>
'''


def footer():
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-about">
        <h2>Andy Altahawi</h2>
        <p>International attorney, veteran investment banker, and capital markets consultant. Four decades at the intersection of U.S. securities practice, exchange qualification on NYSE and NASDAQ, SEC filing services, and cross-border corporate law.</p>
      </div>
      <div class="footer-col">
        <h2>Practice</h2>
        <ul>
          <li><a href="/edgar-filing-services/">EDGAR filing services</a></li>
          <li><a href="/direct-nasdaq-listings/">Direct NASDAQ listings</a></li>
          <li><a href="/direct-nyse-listings/">Direct NYSE listings</a></li>
          <li><a href="/equity-line-facility/">Equity line facility</a></li>
          <li><a href="/legal-affairs/">Legal affairs</a></li>
          <li><a href="/faq/">SEC filings FAQ</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h2>Firm</h2>
        <ul>
          <li><a href="/about/">About</a></li>
          <li><a href="/gallery/">Gallery</a></li>
          <li><a href="/record/">Record and regulatory history</a></li>
          <li><a href="/sec-comments/">Public SEC comments</a></li>
          <li><a href="/sitemap/">Sitemap</a></li>
        </ul>
      </div>
      <div class="footer-col footer-col--wide">
        <h2>Contact</h2>
        <ul>
          <li><a href="mailto:info@directlylisted.com">info@directlylisted.com</a></li>
          <li><a href="{WA}" target="_blank" rel="noopener">WhatsApp +1 949-529-2500</a></li>
          <li><a href="https://www.directlylisted.com" target="_blank" rel="noopener">directlylisted.com</a></li>
          <li><a href="https://andyaltahawi.com" target="_blank" rel="noopener">andyaltahawi.com</a></li>
        </ul>
      </div>
    </div>
    <p class="footer-disclaimer"><strong>Important message:</strong> Andy Altahawi is an international non-U.S. attorney and capital markets consultant. Neither he nor Adamson Brothers Corp. is a registered broker-dealer, investment adviser or funding portal. Matters requiring U.S. legal advice or legal opinions are handled by U.S.-admitted counsel. Nothing on this website constitutes legal, investment, or tax advice, an offer to sell securities, or a solicitation of an offer to buy securities. Visitors should consult their own qualified advisors before acting on any information presented here.</p>
    <div class="footer-copy">
      <span>&copy; 2026 Andy Altahawi, Adamson Brothers Corp. All rights reserved.</span>
      <span class="links"><a href="/gallery/">Gallery</a> <a href="/sitemap/">Sitemap</a> <a href="/record/">Regulatory history</a></span>
    </div>
  </div>
</footer>

<div class="float-actions">
  <a class="float-btn" href="mailto:info@directlylisted.com" aria-label="Email info@directlylisted.com" title="Email info@directlylisted.com">
    <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14"/><path d="M3 6.5l9 6.5 9-6.5"/></svg>
  </a>
  <a class="float-btn" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp +1 949-529-2500" title="WhatsApp +1 949-529-2500">
    <svg viewBox="0 0 32 32" width="26" height="26" fill="currentColor" aria-hidden="true"><path d="M16.004 3.2c-7.06 0-12.8 5.74-12.8 12.8 0 2.26.59 4.46 1.71 6.4L3.2 28.8l6.58-1.67a12.74 12.74 0 0 0 6.22 1.6h.01c7.06 0 12.79-5.74 12.79-12.8 0-3.42-1.33-6.63-3.75-9.05a12.72 12.72 0 0 0-9.05-3.68zm0 23.36h-.01a10.6 10.6 0 0 1-5.4-1.48l-.39-.23-4.02 1.02 1.07-3.92-.25-.4a10.55 10.55 0 0 1-1.63-5.65c0-5.86 4.77-10.63 10.64-10.63 2.84 0 5.51 1.11 7.52 3.12a10.57 10.57 0 0 1 3.11 7.52c0 5.87-4.77 10.65-10.64 10.65zm5.83-7.97c-.32-.16-1.89-.93-2.18-1.04-.29-.11-.5-.16-.72.16-.21.32-.82 1.04-1.01 1.25-.19.21-.37.24-.69.08-.32-.16-1.35-.5-2.57-1.59-.95-.85-1.59-1.9-1.78-2.22-.19-.32-.02-.49.14-.65.14-.14.32-.37.48-.56.16-.19.21-.32.32-.53.11-.21.05-.4-.03-.56-.08-.16-.72-1.73-.98-2.37-.26-.62-.52-.54-.72-.55l-.61-.01c-.21 0-.56.08-.85.4-.29.32-1.12 1.09-1.12 2.66 0 1.57 1.14 3.08 1.3 3.29.16.21 2.25 3.44 5.45 4.82.76.33 1.36.53 1.82.67.77.24 1.46.21 2.01.13.61-.09 1.89-.77 2.16-1.52.27-.75.27-1.38.19-1.52-.08-.13-.29-.21-.61-.37z"/></svg>
  </a>
</div>'''


def main():
    pages = {}
    for slug in ["about", "edgar-filing-services", "direct-nasdaq-listings", "direct-nyse-listings",
                 "equity-line-facility", "legal-affairs", "record", "sec-comments"]:
        pages[slug] = (SRC / f"{slug}.html").read_text(encoding="utf-8")
    pages["record/longfin-statement"] = (SRC / "record__longfin-statement.html").read_text(encoding="utf-8")
    pages["faq"] = faq_content()
    pages["gallery"] = gallery_content()
    pages["sitemap"] = sitemap_content()
    pages["contact"] = contact_content()

    for slug, content in pages.items():
        if slug not in VERBATIM:
            content = clean_dashes(content)
        extra = faq_jsonld() + "\n" if slug == "faq" else ""
        crumb_extra = ("/record/", "Record and Regulatory History") if slug == "record/longfin-statement" else None
        out = ROOT / slug / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(shell(slug, TITLE[slug], content.strip(), crumb_extra, extra), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
