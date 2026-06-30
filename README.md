# NextStep Legal Solutions — Website

A fast, premium, fully **static** website (HTML/CSS/JS). No database or server needed — just upload the folder to any host. Pages are generated from `build_site.py` + `pages.py` so the design stays consistent.

**Live pages:** Home, About/Founder/Impact, Services, Who We Serve, Pricing, Resources, Contact, Privacy, Terms, Disclaimer, Accessibility, 404.

---

## Preview locally
- Quickest: double-click `index.html`.
- Best (paths/forms behave like production): run a local server in this folder, then open the URL it prints:
  - `python -m http.server 8000` → http://localhost:8000
  - or `npx serve`

## Deploy (pick one — all free tiers)
- **Netlify (easiest):** drag-and-drop this `website` folder onto <https://app.netlify.com/drop>. Live in seconds.
- **Vercel:** import the folder; framework preset = "Other".
- **Cloudflare Pages / GitHub Pages / any web host:** upload the contents of this folder to the web root.

## Connect the domain (`nextsteplegalsolutions.ca`)
1. Register the domain at a CIRA-certified `.ca` registrar (your Ontario incorporation satisfies the Canadian-Presence Requirement).
2. In your host, add the custom domain and follow its DNS steps. HTTPS is automatic on Netlify/Vercel/Cloudflare.

---

## ✅ Replace these placeholders before launch
1. **Contact + newsletter forms (Formspree):** forms post to `https://formspree.io/f/REPLACE_WITH_YOUR_FORM_ID`.
   - Create a free form at <https://formspree.io>, copy its endpoint, and replace `REPLACE_WITH_YOUR_FORM_ID` in `contact.html` and `resources.html` (or in `pages.py`, then rebuild).
   - Alternatives: Netlify Forms, or embed a HubSpot/CRM form.
2. **Booking calendar:** replace `REPLACE_WITH_YOUR_LINK` in `contact.html` with your Calendly / Cal.com link.
3. **LinkedIn URL:** confirm/replace `C["linkedin"]` in `build_site.py`.
4. **Founder photo (optional):** drop a headshot in `assets/img/` and add it where the comment marks the founder section in `pages.py`.
5. **Real testimonials / case studies / blog posts** when available (Resources shows tasteful "Coming soon" placeholders — no fabricated content, which matters for the visa file).
6. **Analytics (recommended):** add Google Analytics 4 + Search Console and submit `sitemap.xml`.

## Editing content
- **Direct:** edit the `.html` files (plain HTML).
- **Recommended (stays consistent):** edit `build_site.py` (home, layout, header/footer, contact details) or `pages.py` (other pages), then run `python build_site.py` to regenerate every page.

## File structure
```
website/
├── *.html                 ← built pages (deploy these)
├── assets/css/styles.css  ← design system
├── assets/js/script.js    ← nav + scroll reveal
├── assets/fonts/          ← self-hosted Inter + Cormorant Garamond
├── assets/img/            ← logo, favicon, icons
├── sitemap.xml, robots.txt
└── build_site.py, pages.py ← generator (for editing; not required on the host)
```

## What's built in
- **Responsive** mobile → desktop; **self-hosted** premium fonts (no external calls, fast & private).
- **SEO:** per-page titles/descriptions, Open Graph tags, canonical URLs, JSON-LD Organization schema, sitemap, robots.
- **Accessibility:** skip link, semantic headings, visible focus styles, `prefers-reduced-motion` support, ARIA labels, alt text (built toward WCAG 2.1 AA / AODA).
- **Compliance:** "education, not legal advice" disclaimer in every footer + a dedicated Disclaimer page.

> The `.py` files and this README don't need to be uploaded to your live host — they're for editing. Uploading them is harmless but unnecessary.
