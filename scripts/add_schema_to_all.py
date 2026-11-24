import os

schema_json = """  <!-- LocalBusiness Structured Data JSON-LD -->
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "LocalBusiness",
    "name": "Blissful Cleaning Services L.L.C",
    "alternateName": "بليسفول لخدمات التنظيف ذ.م.م",
    "image": "https://blissfulcleaning.ae/assets/brand/logo.png",
    "telephone": ["+97142312956", "+971547369321"],
    "email": "info.blissfulcleaningsrv@gmail.com",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "Al Hamsa A Building (Office Tower), 3rd Floor, Office 56, next to Ansar Gallery",
      "addressLocality": "Burdubai / Karama",
      "addressRegion": "Dubai",
      "addressCountry": "AE"
    },
    "geo": {
      "@type": "GeoCoordinates",
      "latitude": 25.2474,
      "longitude": 55.3047
    },
    "url": "https://blissfulcleaning.ae",
    "priceRange": "$$",
    "openingHoursSpecification": {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
      "opens": "08:00",
      "closes": "20:00"
    }
  }
  </script>
</head>"""

pages = ['services.html', 'about.html', 'gallery.html', 'contact.html']

for p in pages:
    if os.path.exists(p):
        with open(p, 'r', encoding='utf-8') as f:
            content = f.read()
        if 'application/ld+json' not in content:
            content = content.replace('</head>', schema_json)
            with open(p, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Added JSON-LD schema to {p}")
        else:
            print(f"JSON-LD schema already in {p}")
