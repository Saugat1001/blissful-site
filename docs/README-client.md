# Blissful Cleaning Services L.L.C — Client Website Guide

Welcome to the client administration and maintenance guide for the **Blissful Cleaning Services L.L.C** website (`blissfulcleaning.ae`).

This website has been built as a bespoke, ultra-fast, multi-page static experience engineered specifically for luxury residential and commercial cleaning clients in Dubai, UAE. It requires no complex build steps, no databases, and no monthly server maintenance costs.

---

## 1. Quick Directory Overview

```text
/
├── index.html              # English Homepage (Hero, Wipe Reveal, Services, How It Works, Areas)
├── services.html           # Detailed Breakdown of 6 Service Verticals
├── about.html              # Corporate Profile, Burdubai Headquarters & Stamp
├── gallery.html            # High-Resolution Architectural Project Showcase
├── contact.html            # Quote Request Form, Google Maps Link, Phone Numbers
├── 404.html                # Custom Branded 404 Error Page
├── ar/                     # Dedicated Arabic RTL Pages (Mirrored Arabic Experience)
│   ├── index.html
│   ├── services.html
│   ├── about.html
│   ├── gallery.html
│   ├── contact.html
│   └── 404.html
├── css/
│   ├── styles.min.css      # Production Minified Single CSS Bundle (Ultra-Fast)
│   ├── variables.css       # Color Tokens (#0066DB Blue, #0C7A08 Green, Ink, Surfaces)
│   ├── base.css            # Base Typography, Layout, and Reset
│   ├── components.css      # Header, Footer, Buttons, Cards, Badges, Form Inputs
│   ├── pages.css           # Page-Specific Styling
│   └── rtl.css             # Arabic RTL Typography, Grid & Drawer Overrides
├── js/
│   ├── main.js             # Sticky Header, Mobile Drawer, Form Dispatcher, Gallery Modal
│   ├── wipe.js             # Signature "Dirty-to-Clean" Scroll & Drag Wipe Reveal
│   ├── smooth-scroll.js    # Lenis Smooth Scrolling Engine
│   └── vendor/             # Pinned Local GSAP, ScrollTrigger, and Lenis Libraries
├── content/
│   └── content.json        # Single Source of Truth for All English & Arabic Copy
├── assets/
│   ├── brand/              # Official Logo and Company Stamp Files
│   ├── fonts/              # Self-Hosted WOFF2 Fonts (Outfit, Plus Jakarta Sans, IBM Plex Sans Arabic)
│   └── images/             # Optimized WebP Interior & Responsive Assets
└── docs/                   # Design Plan, Iteration Log, Checklist & QA Documentation
```

---

## 2. How to Edit Copy & Text

All website copy is centralized in `content/content.json`. You can modify any text without needing to write HTML code.

1. Open `content/content.json` in any text editor (such as VS Code, Notepad++, or TextEdit).
2. Find the relevant section:
   - `"business"`: Company legal name, phones, email, physical office address.
   - `"services"`: Service titles, descriptions, and feature bullet points (in English and Arabic).
   - `"areas_served"`: Confirmed Dubai neighborhoods and coverage dispatch notes.
   - `"faqs"`: Questions and answers on the Services page.
3. Update the text while keeping the quotation marks intact.
4. Save the file. To update all static pages automatically, run:
   ```bash
   python scripts/sync_pages.py
   python scripts/generate_ar_pages.py
   ```
   Or edit the text directly in the respective `.html` files.

---

## 3. How to Update Phone Numbers & Contact Details

If your office phone or mobile number changes:
1. Open `content/content.json`.
2. Update the phone and WhatsApp values:
   ```json
   "phone_landline": "+971 4 231 2956",
   "phone_mobile": "+971 54 736 9321",
   "whatsapp": "971547369321",
   "email": "info.blissfulcleaningsrv@gmail.com"
   ```
3. The WhatsApp click-to-chat buttons link to:
   `https://wa.me/971547369321`
   To change the number, simply change `971547369321` to your new country code and mobile number (with no spaces, dashes, or plus signs).

---

## 4. How to Swap Images

All images are stored in `/assets/images/` in the modern **WebP** format for optimal compression.

To swap an image:
1. Prepare your photograph in high resolution (recommended width: 1200px to 1600px).
2. Save it as `.webp` using an image editor (Photoshop, Squoosh.app, or Python Pillow).
3. Name the file with the same filename as the existing image:
   - `assets/images/service-home.webp` (Home cleaning)
   - `assets/images/service-office.webp` (Office cleaning)
   - `assets/images/service-move-out.webp` (Move-in / Move-out)
   - `assets/images/service-sofa-carpet.webp` (Sofa & carpet)
   - `assets/images/service-windows.webp` (Windows & glass)
   - `assets/images/service-post-construction.webp` (Post-construction)
   - `assets/images/about-company.webp` (About page office visual)
4. Replace the file in `/assets/images/`.

---

## 5. How Placeholders Work (Zero-Hallucination Policy)

Per strict business facts, this site has **zero fabricated numbers, fake reviews, or invented awards**.

In `content/content.json`, unverified fields are marked with `TODO_*`:
```json
"placeholders": {
  "years_in_business": "TODO_YEARS_IN_BUSINESS",
  "client_count": "TODO_CLIENT_COUNT",
  "staff_count": "TODO_STAFF_COUNT",
  "certifications": "TODO_CERTIFICATIONS",
  "testimonials": "TODO_TESTIMONIALS",
  "reviews": "TODO_REVIEWS",
  "awards": "TODO_AWARDS"
}
```
Any block containing a `TODO_*` value is automatically hidden from live visitors by `js/main.js`. Once your company confirms real figures (for example, 500+ residential handovers or ISO 9001 certification), simply replace `TODO_CLIENT_COUNT` with `"500+"` in `content.json`, and the block will immediately appear live on the page.

---

## 6. How to Deploy to Free Static Hosting

Because this is a 100% pure static site, it can be hosted for **free** on **Cloudflare Pages** or **Netlify** with global CDN caching and free automatic SSL certificates.

### Option A: Cloudflare Pages (Recommended for UAE Speed)
1. Log in to [Cloudflare](https://dash.cloudflare.com/) and go to **Workers & Pages**.
2. Click **Create Application** &rarr; **Pages** &rarr; **Upload assets**.
3. Name your project (e.g., `blissful-cleaning`).
4. Drag and drop the entire `blissful-site` folder.
5. Click **Deploy site**. Your website is live worldwide in under 10 seconds!

### Option B: Netlify
1. Log in to [Netlify](https://app.netlify.com/).
2. Drag and drop the `blissful-site` folder into the **Sites** dashboard.
3. Your site is instantly published with a free `https://*.netlify.app` address.

---

## 7. How to Connect a Custom Domain (`blissfulcleaning.ae`)

Once deployed on Cloudflare Pages or Netlify:
1. Go to your domain registrar (where you registered `blissfulcleaning.ae`, such as AE Server, GoDaddy, or Tasjeel).
2. Add the DNS records instructed by your host:
   - For Cloudflare Pages: Point CNAME record `@` to `<your-project>.pages.dev`.
   - For Netlify: Point CNAME or ALIAS record to `<your-site>.netlify.app`.
3. SSL certificates (HTTPS) will be provisioned automatically within 15–30 minutes.

---

## 8. Support & Architecture Questions

- **Frameworks**: None (pure semantic HTML5, CSS3, ES6 modules).
- **Libraries**: GSAP (pinned locally, deferred), Lenis (pinned locally).
- **Browser Compatibility**: Fully tested across Chrome, Safari, Edge, Firefox, iOS Mobile Safari, and Android Chrome from 360px up to 1920px.
