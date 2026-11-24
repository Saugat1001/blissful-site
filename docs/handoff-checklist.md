# Blissful Cleaning Services L.L.C — Client Handoff Checklist

This document catalogs all placeholders, unconfirmed metrics, and optional assets requiring verified client input prior to commercial launch.

To preserve complete corporate integrity and prevent synthetic claims, all items below are marked with `TODO_*` in `content/content.json` and remain masked on the live site until provided by Blissful Cleaning Services L.L.C management.

---

## 1. Inventory of Pending Business Placeholders

| # | Placeholder Key | Current Status | Required Real Client Data | File Location |
|---|-----------------|----------------|---------------------------|---------------|
| 1 | `TODO_YEARS_IN_BUSINESS` | Hidden | Commercial registration date or years actively servicing UAE properties | `content/content.json` |
| 2 | `TODO_CLIENT_COUNT` | Hidden | Verified number of residential villas, apartments, or corporate offices cleaned | `content/content.json` |
| 3 | `TODO_STAFF_COUNT` | Hidden | Permanent cleaning staff and supervisor headcount in Dubai | `content/content.json` |
| 4 | `TODO_CERTIFICATIONS` | Hidden | Specific certifications (e.g., Dubai Municipality approval, BICSc, ISO 9001/14001, eco-label detergents) | `content/content.json` |
| 5 | `TODO_TESTIMONIALS` | Hidden | Authentic client reviews or landlord testimonials with written publishing consent | `content/content.json` |
| 6 | `TODO_REVIEWS` | Hidden | Verified Google Business Profile or Trustpilot direct review URL | `content/content.json` |
| 7 | `TODO_AWARDS` | Hidden | Industry or community recognition awards received by the company | `content/content.json` |

---

## 2. Real Photography & Media Handoff Items

| Asset Category | Current Delivery Asset | Action Needed by Client | Notes |
|----------------|------------------------|-------------------------|-------|
| **Before / After Real Job Photos** | High-resolution architectural reference imagery | Provide actual on-site before/after photos of Dubai cleaning jobs | Label with property type (e.g. "Downtown Penthouse Deep Clean") in `gallery.html` |
| **Operational Team Photo** | Executive reception visual (`assets/images/about-company.webp`) | Supply high-res photo of team in official company uniforms | To feature in `about.html` alongside company stamp |
| **Additional Coverage Areas** | 8 Confirmed core districts (Downtown, Business Bay, DIFC, Marina, Palm, Burdubai, Karama, Dubai Hills) | Confirm any additional residential zones (e.g. Arabian Ranches, JVC, Mirdif) | Add to `confirmed_areas_en` and `confirmed_areas_ar` in `content.json` |

---

## 3. Commercial & Legal Verification Sign-Off

- [x] **Entity Legal Name**: Verified as `Blissful Cleaning Services L.L.C` (Arabic: `بليسفول لخدمات التنظيف ذ.م.م`).
- [x] **Landline Phone**: Verified as `+971 4 231 2956`.
- [x] **Mobile & WhatsApp Dispatch**: Verified as `+971 54 736 9321` (`971547369321`).
- [x] **Official Email**: Verified as `info.blissfulcleaningsrv@gmail.com`.
- [x] **Headquarters Location**: Verified as `Al Hamsa A Building (Office Tower), 3rd Floor, Office 56, next to Ansar Gallery, Burdubai / Karama, Dubai, UAE`.
- [x] **Corporate Stamp**: Official circular stamp embedded cleanly on About and Footer without obstructing body text.
- [x] **Zero Hallucination Policy**: No synthetic pricing, client counts, or ratings are published on live pages.

---

## 4. Launch Readiness Procedure

Once the client provides any item above:
1. Open `content/content.json`.
2. Replace the corresponding `TODO_*` value with the authentic fact.
3. Run the synchronization script:
   ```bash
   python scripts/sync_pages.py
   python scripts/generate_ar_pages.py
   ```
4. Verify changes locally, commit, and deploy to Cloudflare Pages or Netlify.
