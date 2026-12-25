# Blissful Cleaning Services L.L.C

Bilingual (English & Arabic RTL) website for **Blissful Cleaning Services L.L.C** — residential and commercial cleaning services in Dubai, UAE.

## Features

- **Bilingual Support**: Complete English (`LTR`) and Arabic (`RTL` under `ar/`) pages with one-click language switching.
- **Light & Dark Mode**: Persistent theme toggle across all pages.
- **Interactive Services Showcase**: Expandable 6-service accordion with live preview card.
- **Before / After Comparison**: Draggable horizon-wipe slider.
- **Scope Estimator**: Calculates recommended crew size and duration and opens WhatsApp with a prefilled inquiry.
- **Direct Lead Capture**: Quote request form and floating WhatsApp button with zero backend required.
- **Responsive & Optimized**: Mobile-friendly layout, self-hosted `.woff2` fonts, optimized WebP imagery, SEO metadata, and PWA manifest.

## Project Structure

```text
.
├── index.html, services.html, about.html, gallery.html, contact.html, 404.html
├── ar/                     # Arabic RTL mirror pages
├── assets/                 # Optimized WebP images, brand logo, self-hosted fonts
├── content/content.json    # Structured content source for Arabic page generation
├── css/                    # Source stylesheets + bundled styles.min.css
├── js/                     # Vanilla JS modules + GSAP & Lenis
├── scripts/
│   ├── bundle_css.py       # Bundles and minifies CSS into css/styles.min.css
│   ├── generate_ar_pages.py # Regenerates Arabic RTL pages from content.json
│   └── server.js           # Lightweight local preview server
├── robots.txt
├── site.webmanifest
└── sitemap.xml
```

## Local Preview & Maintenance

```bash
# Start local preview server (http://localhost:3000)
node scripts/server.js

# Re-bundle and minify CSS after editing files in css/
python scripts/bundle_css.py

# Regenerate Arabic RTL pages after editing content/content.json
python scripts/generate_ar_pages.py
```

## Deployment

Deployed as a static site on **Netlify** directly from the `main` branch. No build step or backend server is required.
