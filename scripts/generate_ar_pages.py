import json
import os
import urllib.parse

# Ensure ar/ directory exists
os.makedirs('ar', exist_ok=True)

with open('content/content.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

b = data['business']
services = data['services']
how_it_works = data['how_it_works']['ar']
areas = data['areas_served']
trust_facts = data['trust_facts']['ar']
faqs = data['faqs']['ar']

def urllib_quote(s):
    return urllib.parse.quote(s)

def common_head_ar(title, description, canonical_page, active_page="home"):
    en_canonical = f"https://blissfulcleaning.ae/{'index' if canonical_page == 'index' else canonical_page}.html"
    ar_canonical = f"https://blissfulcleaning.ae/ar/{'index' if canonical_page == 'index' else canonical_page}.html"
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{ar_canonical}">
  <link rel="alternate" hreflang="ar" href="{ar_canonical}">
  <link rel="alternate" hreflang="en" href="{en_canonical}">
  <link rel="alternate" hreflang="x-default" href="{en_canonical}">

  <!-- Open Graph / Facebook -->
  <meta property="og:type" content="website">
  <meta property="og:url" content="{ar_canonical}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="../assets/images/social-share.jpg">

  <!-- Twitter -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:url" content="{ar_canonical}">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="../assets/images/social-share.jpg">

  <!-- Favicons -->
  <link rel="icon" type="image/x-icon" href="../favicon.ico">
  <link rel="icon" type="image/png" sizes="32x32" href="../favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="../favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="../apple-touch-icon.png">

  <!-- Preload Fonts & Hero Media -->
  <link rel="preload" as="font" href="../assets/fonts/font-14.woff2" type="font/woff2" crossorigin>
  {'<link rel="preload" as="image" href="../assets/images/hero-mobile.webp" media="(max-width: 640px)" type="image/webp" fetchpriority="high">' if active_page == 'home' else ''}
  {'<link rel="preload" as="image" href="../assets/images/hero-living-room-1200.webp" media="(min-width: 641px)" type="image/webp" fetchpriority="high">' if active_page == 'home' else ''}
  <link rel="stylesheet" href="../css/styles.min.css">

  <!-- LocalBusiness Structured Data JSON-LD -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "LocalBusiness",
    "name": "بليسفول لخدمات التنظيف ذ.م.م",
    "alternateName": "Blissful Cleaning Services L.L.C",
    "image": "https://blissfulcleaning.ae/assets/brand/logo.png",
    "telephone": ["+97142312956", "+971547369321"],
    "email": "info.blissfulcleaningsrv@gmail.com",
    "address": {{
      "@type": "PostalAddress",
      "streetAddress": "مبنى الهمسة أ (برج المكاتب)، الطابق الثالث، مكتب 56، بجوار أنصار جاليري",
      "addressLocality": "بر دبي / الكرامة",
      "addressRegion": "دبي",
      "addressCountry": "AE"
    }},
    "geo": {{
      "@type": "GeoCoordinates",
      "latitude": 25.2474,
      "longitude": 55.3047
    }},
    "url": "https://blissfulcleaning.ae/ar/",
    "inLanguage": "ar-AE",
    "priceRange": "$$",
    "openingHoursSpecification": {{
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
      "opens": "08:00",
      "closes": "20:00"
    }}
  }}
  </script>
</head>
<body>
"""

def header_ar(active_page="home"):
    en_target = f"../{'index' if active_page == 'home' else active_page}.html"
    return f"""  <!-- Header -->
  <header class="site-header" role="banner">
    <div class="container header-inner">
      <a href="index.html" class="brand-link" aria-label="بليسفول لخدمات التنظيف ذ.م.م الرئيسية">
        <img src="../assets/brand/logo-96.webp" alt="شعار بليسفول لخدمات التنظيف" class="brand-logo" width="44" height="44">
        <div class="brand-text">
          <span class="brand-name">بليسفول</span>
          <span class="brand-sub">لخدمات التنظيف ذ.م.م</span>
        </div>
      </a>

      <nav class="nav-desktop" aria-label="التنقل الرئيسي">
        <ul class="nav-links">
          <li><a href="index.html" class="nav-link {'is-active' if active_page == 'home' else ''}">الرئيسية</a></li>
          <li><a href="services.html" class="nav-link {'is-active' if active_page == 'services' else ''}">خدماتنا</a></li>
          <li><a href="about.html" class="nav-link {'is-active' if active_page == 'about' else ''}">عن الشركة</a></li>
          <li><a href="gallery.html" class="nav-link {'is-active' if active_page == 'gallery' else ''}">معرض الصور</a></li>
          <li><a href="contact.html" class="nav-link {'is-active' if active_page == 'contact' else ''}">اتصل بنا</a></li>
        </ul>

        <div class="header-actions">
          <a href="{en_target}" class="lang-switch" aria-label="Switch Language to English">
            <span>English</span>
          </a>
          <a href="contact.html" class="btn btn-primary btn-sm">طلب عرض سعر</a>
        </div>
      </nav>

      <button type="button" class="nav-toggle" aria-label="فتح القائمة" aria-expanded="false">
        <span class="nav-toggle-bar"></span>
        <span class="nav-toggle-bar"></span>
        <span class="nav-toggle-bar"></span>
      </button>
    </div>
  </header>

  <!-- Mobile Menu -->
  <div class="mobile-menu" aria-label="قائمة الهاتف">
    <ul class="mobile-nav-links">
      <li><a href="index.html" class="mobile-nav-link {'is-active' if active_page == 'home' else ''}">الرئيسية</a></li>
      <li><a href="services.html" class="mobile-nav-link {'is-active' if active_page == 'services' else ''}">خدماتنا</a></li>
      <li><a href="about.html" class="mobile-nav-link {'is-active' if active_page == 'about' else ''}">عن الشركة</a></li>
      <li><a href="gallery.html" class="mobile-nav-link {'is-active' if active_page == 'gallery' else ''}">معرض الصور</a></li>
      <li><a href="contact.html" class="mobile-nav-link {'is-active' if active_page == 'contact' else ''}">اتصل بنا</a></li>
    </ul>
    <div style="display: flex; gap: var(--space-md); flex-direction: column;">
      <a href="contact.html" class="btn btn-primary btn-lg">طلب تقدير مجاني</a>
      <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن خدماتكم.')}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-lg">تواصل عبر واتساب</a>
      <a href="{en_target}" class="lang-switch" style="align-self: flex-start; margin-top: var(--space-md);" aria-label="Switch to English website">
        <span>Switch to English (EN)</span>
      </a>
    </div>
  </div>
"""

def footer_ar():
    wa_msg = urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن خدماتكم.')
    return f"""  <!-- Footer -->
  <footer class="site-footer" role="contentinfo">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <div class="brand-link" style="color: #FFFFFF;">
            <img src="../assets/brand/logo-96.webp" alt="شعار بليسفول لخدمات التنظيف" class="brand-logo" width="44" height="44">
            <div class="brand-text">
              <span class="brand-name" style="color: #FFFFFF;">بليسفول</span>
              <span class="brand-sub" style="color: #CBD5E1;">لخدمات التنظيف ذ.م.م</span>
            </div>
          </div>
          <p>بليسفول لخدمات التنظيف ذ.م.م<br>خدمات تنظيف احترافية للمساحات السكنية والتجارية في إمارة دبي، دولة الإمارات العربية المتحدة.</p>

          <div class="stamp-container">
            <img src="../assets/brand/stamp.png" alt="الختم الرسمي لشركة بليسفول لخدمات التنظيف" class="stamp-img" width="130" height="130" loading="lazy">
            <span class="stamp-caption">شركة مرخصة رسمياً بدبي</span>
          </div>
        </div>

        <div>
          <h3 class="footer-heading">خدماتنا</h3>
          <ul class="footer-links">
            <li><a href="services.html#home-cleaning" class="footer-link">تنظيف المنازل</a></li>
            <li><a href="services.html#office-cleaning" class="footer-link">تنظيف المكاتب والشركات</a></li>
            <li><a href="services.html#move-in-move-out" class="footer-link">تنظيف الانتقال والجاهزية</a></li>
            <li><a href="services.html#sofa-and-carpet" class="footer-link">تنظيف الكنب والسجاد</a></li>
            <li><a href="services.html#windows-and-glass" class="footer-link">تنظيف الزجاج والواجهات</a></li>
            <li><a href="services.html#post-construction" class="footer-link">تنظيف ما بعد البناء والتشطيب</a></li>
          </ul>
        </div>

        <div>
          <h3 class="footer-heading">عن الشركة</h3>
          <ul class="footer-links">
            <li><a href="about.html" class="footer-link">نبذة عنا</a></li>
            <li><a href="gallery.html" class="footer-link">معرض الصور</a></li>
            <li><a href="contact.html" class="footer-link">الموقع والاتصال</a></li>
            <li><a href="../index.html" class="footer-link">English Website</a></li>
          </ul>
        </div>

        <div>
          <h3 class="footer-heading">المقر الرئيسي والتواصل</h3>
          <address style="font-style: normal;">
            <div class="footer-contact-item">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
              <span>{b['address']['full_ar']}</span>
            </div>
            <div class="footer-contact-item">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 1.72 12.84 12.84 0 0 0 0.7 2.81 2 2 0 0 1 -0.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11 -0.45 12.84 12.84 0 0 0 2.81 0.7A2 2 0 0 1 22 16.92z"/></svg>
              <div>
                <a href="tel:{b['phone_landline'].replace(' ', '')}" class="footer-link">{b['phone_landline']}</a> (الهاتف الثابت)<br>
                <a href="tel:{b['phone_mobile'].replace(' ', '')}" class="footer-link">{b['phone_mobile']}</a> (متحرك وواتساب)
              </div>
            </div>
            <div class="footer-contact-item">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
              <a href="mailto:{b['email']}" class="footer-link">{b['email']}</a>
            </div>
          </address>
        </div>
      </div>

      <div class="footer-bottom">
        <div>&copy; 2026 بليسفول لخدمات التنظيف ذ.م.م. جميع الحقوق محفوظة. مرخصة رسمياً بدبي.</div>
        <div>بر دبي / الكرامة &bull; دبي، الإمارات العربية المتحدة</div>
      </div>
    </div>
  </footer>

  <!-- Floating WhatsApp Button -->
  <a href="https://wa.me/971547369321?text={wa_msg}" target="_blank" rel="noopener noreferrer" class="floating-whatsapp" aria-label="تواصل معنا عبر واتساب">
    <svg viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.007c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86.174.086.275.072.376-.043.101-.116.433-.506.549-.68.116-.173.231-.145.39-.086s1.011.477 1.184.564.289.13.332.202c.043.073.043.419-.101.825z"/></svg>
    <span>واتساب</span>
  </a>

  <!-- Vendor Scripts (Deferred for Performance) -->
  <script defer src="../js/vendor/gsap.min.js"></script>
  <script defer src="../js/vendor/ScrollTrigger.min.js"></script>
  <script defer src="../js/vendor/lenis.min.js"></script>

  <!-- Application Modules -->
  <script type="module">
    import {{ initApp }} from '../js/main.js';
    initApp();
  </script>
"""

# ==============================================================================
# 1. GENERATE ar/index.html
# ==============================================================================
def generate_index_ar():
    head = common_head_ar(
        title="بليسفول لخدمات التنظيف ذ.م.م — خدمات تنظيف احترافية في دبي",
        description="خدمات تنظيف راقية وموثوقة للمنازل والشركات في دبي. مقرنا في بر دبي / الكرامة. شركة مرخصة رسمياً تقدم أعلى معايير النظافة والبريق.",
        canonical_page="index",
        active_page="home"
    )
    header = header_ar("home")
    
    # Services cards markup
    services_markup = ""
    for s in services:
        services_markup += f"""        <article class="service-card">
          <div class="service-card-media">
            <img src="../{s['image'].replace('.webp', '-800.webp')}" alt="{s['alt_ar']}" width="800" height="600" loading="lazy">
          </div>
          <div class="service-card-body">
            <h3 class="service-card-title">{s['title_ar']}</h3>
            <p class="service-card-desc">{s['description_ar']}</p>
            <a href="services.html#{s['id']}" class="service-card-link">
              <span>تفاصيل الخدمة</span>
              <svg width="18" height="18" viewBox="0 0 20 20" fill="currentColor" style="transform: scaleX(-1);"><path fill-rule="evenodd" d="M10.293 3.293a1 1 0 011.414 0l6 6a1 1 0 010 1.414l-6 6a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-4.293-4.293a1 1 0 010-1.414z" clip-rule="evenodd"/></svg>
            </a>
          </div>
        </article>\n"""

    # How it works markup
    steps_markup = ""
    for step in how_it_works:
        steps_markup += f"""        <div class="how-it-works-step">
          <div class="step-num">{step['step']}</div>
          <h3 class="step-title">{step['title']}</h3>
          <p class="step-desc">{step['text']}</p>
        </div>\n"""

    # Areas markup
    areas_pills = ""
    for area in areas['confirmed_areas_ar']:
        areas_pills += f"""          <li class="area-pill">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
            <span>{area}</span>
          </li>\n"""

    # Trust facts markup
    trust_markup = ""
    for tf in trust_facts:
        trust_markup += f"""        <div class="trust-card">
          <div class="trust-card-icon">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
          </div>
          <h3 class="trust-card-title">{tf['title']}</h3>
          <p class="trust-card-detail">{tf['detail']}</p>
        </div>\n"""

    body = f"""{head}
{header}
  <main id="main-content">
    <!-- Hero Section -->
    <section class="hero-section" aria-label="مقدمة الموقع">
      <div class="hero-bg-wrapper">
        <picture>
          <source media="(max-width: 640px)" srcset="../assets/images/hero-mobile-600.webp 600w, ../assets/images/hero-mobile.webp 390w" type="image/webp">
          <source media="(min-width: 641px)" srcset="../assets/images/hero-living-room-800.webp 800w, ../assets/images/hero-living-room-1200.webp 1200w, ../assets/images/hero-living-room-1672.webp 1672w" type="image/webp">
          <img src="../assets/images/hero-living-room.webp" alt="غرفة معيشة فاخرة ومضيئة بنظافة استثنائية في دبي" class="hero-bg" width="1672" height="941" loading="eager" fetchpriority="high">
        </picture>
        <div class="hero-overlay"></div>
      </div>

      <div class="container hero-container">
        <div class="hero-content">
          <div class="badge badge-light" style="margin-bottom: var(--space-md);">
            <span>خدمات تنظيف احترافية في دبي</span>
          </div>
          <h1 class="hero-title">مساحات نقية تتلألأ ببريق الضوء والصفاء</h1>
          <p class="hero-subtitle">عناية فائقة للمساحات السكنية الراقية والمكاتب التنفيذية في إمارة دبي. فريق مدرب، ومواد آمنة على الأسطح، ومعايير لا تقبل المساومة.</p>
          <div class="hero-actions">
            <a href="contact.html" class="btn btn-primary btn-lg">طلب تقدير مجاني</a>
            <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن خدماتكم في دبي.')}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-lg">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.007c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86.174.086.275.072.376-.043.101-.116.433-.506.549-.68.116-.173.231-.145.39-.086s1.011.477 1.184.564.289.13.332.202c.043.073.043.419-.101.825z"/></svg>
              <span>واتساب: 9321 736 54 971+</span>
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- Signature Scroll Wipe Reveal Section -->
    <section class="wipe-section" aria-label="عرض مقارنة التنظيف">
      <div class="wipe-sticky-container">
        <div class="wipe-stage-wrapper">
          <!-- Dirty / Dusty Layer (Base) -->
          <div class="wipe-layer wipe-layer-dirty">
            <picture>
              <source media="(max-width: 640px)" srcset="../assets/images/hero-mobile-dirty.webp" type="image/webp">
              <img src="../assets/images/living-room-dirty-1200.webp" alt="غرفة معيشة قبل التنظيف وعليها آثار غبار" width="1200" height="675" loading="lazy">
            </picture>
            <div class="wipe-label wipe-label-dirty">قبل التنظيف (غبار وأتربة)</div>
          </div>

          <!-- Clean / Pristine Layer (Revealed via scroll scrub) -->
          <div class="wipe-layer wipe-layer-clean">
            <picture>
              <source media="(max-width: 640px)" srcset="../assets/images/hero-mobile.webp" type="image/webp">
              <img src="../assets/images/hero-living-room.webp" alt="غرفة المعيشة بعد إتمام التنظيف المتكامل ببريق ناصع" width="1672" height="941" loading="lazy">
            </picture>
            <div class="wipe-label wipe-label-clean">عناية بليسفول الفائقة</div>
          </div>

          <!-- Divider Scrub Line -->
          <div class="wipe-divider">
            <div class="wipe-handle" role="slider" aria-label="مقبض مقارنة التنظيف" aria-valuenow="50" aria-valuemin="0" aria-valuemax="100" tabindex="0">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5"/></svg>
            </div>
          </div>

          <!-- Sparkles Canvas Effect -->
          <canvas class="wipe-sparkles" aria-hidden="true"></canvas>
        </div>

        <div class="wipe-caption">
          <p>اسحب أو مرر للأسفل لمشاهدة تحول المساحة بفضل عناية فريقنا الدقيقة</p>
        </div>
      </div>
    </section>

    <!-- Services Overview Section -->
    <section class="services-overview-section" aria-label="خدماتنا المتخصصة">
      <div class="container">
        <div class="section-header text-center">
          <div class="badge badge-green" style="margin-bottom: var(--space-xs);">
            <span>مجالات الاختصاص</span>
          </div>
          <h2>خدمات متكاملة بمعايير عالمية</h2>
          <p class="lead">حلول تنظيف مصممة لحماية القيمة المعمارية وجمالية الأسطح الفاخرة في دبي.</p>
        </div>

        <div class="services-grid">
{services_markup}
        </div>
      </div>
    </section>

    <!-- How It Works Section (Sequence) -->
    <section class="how-it-works-section" aria-label="خطوات العمل">
      <div class="container">
        <div class="section-header text-center">
          <div class="badge" style="margin-bottom: var(--space-xs);">منهجية واضحة ومباشرة</div>
          <h2>ثلاث خطوات للحصول على مساحة نقية</h2>
          <p class="lead">خدمة منظمة وموثوقة من أول تواصل وحتى اعتماد التسليم النهائي.</p>
        </div>

        <div class="how-it-works-grid">
{steps_markup}
        </div>
      </div>
    </section>

    <!-- Areas We Serve Section -->
    <section class="areas-section" aria-label="المناطق المعتمدة في دبي">
      <div class="container">
        <div class="contact-layout" style="align-items: center;">
          <div>
            <div class="badge badge-green" style="margin-bottom: var(--space-xs);">نطاق التغطية والانتشار</div>
            <h2>نخدم كافة الأحياء السكنية والتجارية الرئيسية بدبي</h2>
            <p class="lead">انطلاقاً من مقرنا الرئيسي في بر دبي / الكرامة، يوفر أسطولنا استجابة منتظمة ودقيقة لكافة المناطق المؤكدة.</p>
            <p style="color: var(--color-slate); margin-bottom: var(--space-xl);">{areas['note_ar']}</p>
            <a href="contact.html" class="btn btn-primary">تحقق من التوفر في منطقتك</a>
          </div>

          <div>
            <ul class="areas-list" aria-label="قائمة المناطق المؤكدة">
{areas_pills}
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- Trust Block (Facts Only) -->
    <section class="trust-section" aria-label="حقائق الموثوقية">
      <div class="container">
        <div class="section-header text-center">
          <div class="badge" style="margin-bottom: var(--space-xs);">شفافية وموثوقية</div>
          <h2>لماذا يعتمد علينا عملاؤنا في دبي</h2>
          <p class="lead">حقائق تجارية وتشغيلية مثبتة دون أي ادعاءات غير موثقة.</p>
        </div>

        <div class="trust-grid">
{trust_markup}
        </div>
      </div>
    </section>

    <!-- Quote CTA Band -->
    <section class="cta-banner-section" aria-label="طلب عرض سعر مباشر">
      <div class="container">
        <aside class="cta-banner">
          <h2>هل مساحتكم جاهزة للتألق ببريق النظافة؟</h2>
          <p>تواصلوا مباشرة مع مركز عملياتنا في بر دبي عبر واتساب أو الهاتف واحصلوا على تقدير فوري يناسب احتياجاتكم.</p>
          <div class="cta-banner-actions">
            <a href="contact.html" class="btn btn-outline" style="border-color: #FFFFFF; color: #FFFFFF;">طلب تقدير مجاني عبر الموقع</a>
            <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن حجز خدمة تنظيف.')}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp">
              <span>محادثة واتساب مباشرة</span>
            </a>
          </div>
        </aside>
      </div>
    </section>
  </main>
{footer_ar()}
  <!-- Signature Scroll Wipe Initializer -->
  <script type="module" src="../js/wipe.js"></script>
</body>
</html>"""
    with open('ar/index.html', 'w', encoding='utf-8') as out:
        out.write(body)
    print("Generated ar/index.html")

# ==============================================================================
# 2. GENERATE ar/services.html
# ==============================================================================
def generate_services_ar():
    head = common_head_ar(
        title="خدماتنا — بليسفول لخدمات التنظيف ذ.م.م دبي",
        description="استكشف خدمات التنظيف التخصصية للمنازل والشركات في دبي: تنظيف المنازل، المكاتب، الانتقال والجاهزية، الكنب والسجاد، النوافذ، وما بعد البناء والتشطيب.",
        canonical_page="services",
        active_page="services"
    )
    header = header_ar("services")

    services_detail_markup = ""
    for idx, s in enumerate(services):
        features_li = "".join([f"""              <li class="service-feature-item">
                <svg viewBox="0 0 20 20"><path d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z"/></svg>
                <span>{feat}</span>
              </li>\n""" for feat in s['features_ar']])

        wa_service_msg = urllib_quote(f"مرحباً بليسفول لخدمات التنظيف، أود الاستفسار وحجز خدمة ({s['title_ar']}).")

        order_style = "flex-direction: row-reverse;" if idx % 2 == 1 else ""

        services_detail_markup += f"""        <!-- {idx+1}. {s['title_ar']} -->
        <article id="{s['id']}" class="contact-layout" style="align-items: center; {order_style}">
          <div>
            <div class="badge" style="margin-bottom: var(--space-xs);">{s['tagline_ar']}</div>
            <h2>{s['title_ar']}</h2>
            <p class="lead">{s['description_ar']}</p>
            <ul class="service-features-list" style="margin-block: var(--space-lg);">
{features_li}
            </ul>
            <div style="display: flex; gap: var(--space-md); flex-wrap: wrap;">
              <a href="https://wa.me/971547369321?text={wa_service_msg}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp">
                <span>طلب حجز عبر واتساب</span>
              </a>
              <a href="contact.html#{s['id']}" class="btn btn-outline">
                <span>طلب عرض سعر مفصل</span>
              </a>
            </div>
          </div>

          <div style="border-radius: var(--radius-xl); overflow: hidden; box-shadow: var(--shadow-md);">
            <img src="../{s['image'].replace('.webp', '-800.webp')}" alt="{s['alt_ar']}" width="800" height="600" loading="lazy">
          </div>
        </article>\n"""

    faqs_markup = "".join([f"""        <div style="background-color: var(--color-surface); border: 1px solid var(--color-border); border-radius: var(--radius-lg); padding: var(--space-xl);">
          <h3 style="font-size: 1.15rem; margin-bottom: var(--space-xs); color: var(--color-ink);">{faq['q']}</h3>
          <p style="color: var(--color-slate); font-size: 0.95rem;">{faq['a']}</p>
        </div>\n""" for faq in faqs])

    body = f"""{head}
{header}
  <main id="main-content" style="padding-top: calc(var(--header-height) + var(--space-2xl));">
    <section class="container" style="margin-bottom: var(--space-3xl);">
      <div class="badge badge-green" style="margin-bottom: var(--space-xs);">
        <span>قدرات تخصصية</span>
      </div>
      <h1>خدمات التنظيف الاحترافية في دبي</h1>
      <p class="lead">خدمات هندسية متكاملة مصممة للحفاظ على القيمة المعمارية وجمالية الأسطح الفاخرة للفلل والشقق والمكاتب في دبي.</p>
    </section>

    <!-- Services Breakdown -->
    <div class="container">
      <div style="display: flex; flex-direction: column; gap: var(--space-4xl);">
{services_detail_markup}
      </div>
    </div>

    <!-- FAQ Section -->
    <section class="container" style="margin-top: var(--space-5xl); margin-bottom: var(--space-4xl);">
      <div class="section-header text-center">
        <div class="badge" style="margin-bottom: var(--space-xs);">الأسئلة الشائعة</div>
        <h2>إجابات على استفساراتكم المتكررة</h2>
      </div>

      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: var(--space-xl); max-width: 1000px; margin-inline: auto;">
{faqs_markup}
      </div>
    </section>

    <!-- Bottom CTA Banner -->
    <div class="container" style="margin-bottom: var(--space-3xl);">
      <aside class="cta-banner" aria-label="حجز خدمة تنظيف">
        <h2>هل ترغب في تحديد موعد أو طلب استشارة؟</h2>
        <p>فريقنا في بر دبي مستعد للإجابة على كافة متطلباتكم والتنسيق الفوري لمساحتكم.</p>
        <div class="cta-banner-actions">
          <a href="contact.html" class="btn btn-outline" style="border-color: #FFFFFF; color: #FFFFFF;">نموذج طلب السعر</a>
          <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن حجز موعد تنظيف.')}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp">
            <span>تواصل عبر واتساب: 9321 736 54 971+</span>
          </a>
        </div>
      </aside>
    </div>
  </main>
{footer_ar()}
</body>
</html>"""
    with open('ar/services.html', 'w', encoding='utf-8') as out:
        out.write(body)
    print("Generated ar/services.html")

# ==============================================================================
# 3. GENERATE ar/about.html
# ==============================================================================
def generate_about_ar():
    head = common_head_ar(
        title="عن الشركة — بليسفول لخدمات التنظيف ذ.م.م دبي",
        description="تعرف على شركة بليسفول لخدمات التنظيف ذ.م.م: شركة مرخصة في إمارة دبي تعمل انطلاقاً من بر دبي / الكرامة وتكرس جهودها لتقديم خدمات تنظيف فائقة ومواد آمنة على الأسطح.",
        canonical_page="about",
        active_page="about"
    )
    header = header_ar("about")

    body = f"""{head}
{header}
  <main id="main-content" style="padding-top: calc(var(--header-height) + var(--space-2xl));">
    <!-- About Hero -->
    <section class="container" style="margin-bottom: var(--space-3xl);">
      <div class="badge badge-green" style="margin-bottom: var(--space-xs);">
        <span>الملف التعريفي للشركة</span>
      </div>
      <h1>ملتزمون بأعلى معايير النظافة والصفاء في دبي</h1>
      <p class="lead">تقدم بليسفول لخدمات التنظيف ذ.م.م (Blissful Cleaning Services L.L.C) مستويات متفوقة من النظافة الهادئة والمشرقة للفلل والشقق السكنية الفاخرة والمكاتب التنفيذية في إمارة دبي.</p>
    </section>

    <!-- Operational Hub Showcase -->
    <section class="container" style="margin-bottom: var(--space-4xl);">
      <div class="contact-layout" style="align-items: center;">
        <div style="border-radius: var(--radius-xl); overflow: hidden; box-shadow: var(--shadow-md);">
          <img src="../assets/images/about-company.webp" alt="مقر وصالة الاستقبال والعمليات لشركة بليسفول لخدمات التنظيف" width="800" height="534" loading="lazy">
        </div>
        <div>
          <div class="badge" style="margin-bottom: var(--space-xs);">مقر العمليات الرئيسي</div>
          <h2>موقع استراتيجي في قلب بر دبي</h2>
          <p>يقع مقرنا الرئيسي في مبنى الهمسة أ (برج المكاتب)، الطابق الثالث، مكتب 56، بجوار أنصار جاليري في منطقة بر دبي / الكرامة. يتيح لنا هذا الموقع الاستراتيجي انطلاقاً منظماً وسريعاً لكافة المناطق والأحياء في إمارة دبي.</p>
          <p>نعتز بتوفير قنوات اتصال نشطة وشفافة باللغتين العربية والإنجليزية، والالتزام بمواعيد دقيقة وبروتوكولات تنظيف تراعي سلامة الرخام الطبيعي، والمفروشات الفاخرة، والواجهات الزجاجية المعمارية.</p>

          <!-- Company Stamp Presentation -->
          <div style="margin-top: var(--space-xl); display: flex; align-items: center; gap: var(--space-lg); flex-wrap: wrap;">
            <div class="stamp-container">
              <img src="../assets/brand/stamp.png" alt="الختم الرسمي لشركة بليسفول لخدمات التنظيف ذ.م.م" class="stamp-img" width="140" height="140" loading="lazy">
              <span class="stamp-caption">كيان تجاري مرخص</span>
            </div>
            <div>
              <div style="font-weight: 700; color: var(--color-ink);">شركة ذات مسؤولية محدودة مرخصة بدبي</div>
              <div style="font-size: 0.9rem; color: var(--color-slate);">امتثال قانوني وتجاري كامل وفق ضوابط واشتراطات دائرة الاقتصاد والسياحة في حكومة دبي.</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Core Operational Principles -->
    <section class="container" style="margin-bottom: var(--space-5xl);">
      <div class="section-header text-center">
        <div class="badge" style="margin-bottom: var(--space-xs);">ركائز العمل والالتزام</div>
        <h2>معاييرنا الثابتة في كل زيارة</h2>
      </div>

      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: var(--space-xl);">
        <div class="trust-card">
          <div class="trust-card-icon">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
          </div>
          <h3 class="trust-card-title">مواد آمنة ومعتمدة</h3>
          <p class="trust-card-detail">نستخدم تركيبات منظفة خالية من المواد الكاوية الضارة، مخصصة لحماية الرخام الإيطالي، والأخشاب الطبيعية، والمعادن المصقولة.</p>
        </div>

        <div class="trust-card">
          <div class="trust-card-icon">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
          </div>
          <h3 class="trust-card-title">انضباط والتزام بالمواعيد</h3>
          <p class="trust-card-detail">جدولة مرنة تناسب أوقاتكم مع تأكيد مسبق للوصول والانتهاء في الوقت المحدد دون تعطيل لجدول أعمالكم.</p>
        </div>

        <div class="trust-card">
          <div class="trust-card-icon">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
          </div>
          <h3 class="trust-card-title">فريق محترف وموثوق</h3>
          <p class="trust-card-detail">طاقم مؤهل تم تدريبه على أعلى معايير اللباقة وحفظ الخصوصية والتعامل الاحترافي مع تفاصيل الممتلكات.</p>
        </div>
      </div>
    </section>

    <!-- Bottom CTA -->
    <div class="container" style="margin-bottom: var(--space-3xl);">
      <aside class="cta-banner" aria-label="تواصل معنا">
        <h2>نرحب بزيارتكم واستفساراتكم</h2>
        <p>تفضلوا بالتواصل مع مكتبنا في بر دبي أو مراسلتنا مباشرة عبر واتساب.</p>
        <div class="cta-banner-actions">
          <a href="contact.html" class="btn btn-outline" style="border-color: #FFFFFF; color: #FFFFFF;">تفاصيل الاتصال والموقع</a>
          <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن خدماتكم.')}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp">
            <span>محادثة واتساب: 9321 736 54 971+</span>
          </a>
        </div>
      </aside>
    </div>
  </main>
{footer_ar()}
</body>
</html>"""
    with open('ar/about.html', 'w', encoding='utf-8') as out:
        out.write(body)
    print("Generated ar/about.html")

# ==============================================================================
# 4. GENERATE ar/gallery.html
# ==============================================================================
def generate_gallery_ar():
    head = common_head_ar(
        title="معرض الصور — بليسفول لخدمات التنظيف ذ.م.م دبي",
        description="معرض صور المساحات السكنية والتجارية الفاخرة التي تعكس معايير النظافة والبريق لدى بليسفول لخدمات التنظيف في دبي.",
        canonical_page="gallery",
        active_page="gallery"
    )
    header = header_ar("gallery")

    gallery_items = [
        ("../assets/images/hero-living-room-800.webp", "غرفة معيشة مضيئة في دبي بأرضيات رخامية ناصعة"),
        ("../assets/images/service-home-800.webp", "مطبخ عصري أنيق بأسطح براقة خالية من الشوائب"),
        ("../assets/images/service-office-800.webp", "قاعة اجتماعات تنفيذية جاهزة للعمل والاستقبال"),
        ("../assets/images/service-move-out-800.webp", "شقة سكنية فاخرة جاهزة للتسليم والانتقال الفوري"),
        ("../assets/images/service-sofa-carpet-800.webp", "مفروشات وسجاد بعد الاستخلاص العميق والتنقية"),
        ("../assets/images/service-windows-800.webp", "واجهات زجاجية كريستالية تطل على أفق مدينة دبي"),
        ("../assets/images/service-post-construction-800.webp", "مساحة بعد إتمام أعمال التنظيف لما بعد البناء"),
        ("../assets/images/about-company-800.webp", "صالة الاستقبال ومركز العمليات في بر دبي"),
        ("../assets/images/texture-water-light-800.webp", "تأثيرات انعكاس الضوء والماء على الأسطح النظيفة")
    ]

    gallery_markup = "".join([f"""        <div class="gallery-item">
          <img src="{item[0]}" alt="{item[1]}" width="800" height="600" loading="lazy">
        </div>\n""" for item in gallery_items])

    body = f"""{head}
{header}
  <main id="main-content" style="padding-top: calc(var(--header-height) + var(--space-2xl));">
    <section class="container" style="margin-bottom: var(--space-2xl);">
      <div class="badge badge-green" style="margin-bottom: var(--space-xs);">
        <span>معرض المساحات المعمارية</span>
      </div>
      <h1>معرض المشاريع والمساحات</h1>
      <p class="lead">نتائج ملموسة تعكس دقة المعايير في الفلل والشقق والمقرات التنفيذية في إمارة دبي.</p>

      <!-- Transparency Note -->
      <div style="padding: var(--space-md) var(--space-lg); background-color: var(--color-surface-subtle); border-right: 4px solid var(--color-primary); border-radius: var(--radius-md); margin-top: var(--space-lg); font-size: 0.9rem; color: var(--color-slate);">
        <strong style="color: var(--color-ink);">ملاحظة الشفافية:</strong> توضح هذه الصور المعايير الهندسية وجودة التشطيب التي تلتزم بليسفول لخدمات التنظيف بتقديمها. ويتم توثيق صور المواقع قبل وبعد التنظيف لعملائنا وفق الموافقات الرسمية للمشاريع المستمرة.
      </div>
    </section>

    <!-- Gallery Grid -->
    <section class="container" style="margin-bottom: var(--space-4xl);">
      <div class="gallery-grid">
{gallery_markup}
      </div>
    </section>

    <!-- Bottom CTA -->
    <div class="container" style="margin-bottom: var(--space-3xl);">
      <aside class="cta-banner" aria-label="طلب خدمة">
        <h2>امنح عقارك هذا المستوى من التألق</h2>
        <p>احجز جلسة تنظيف مخصصة أو تواصل مع فريقنا في بر دبي اليوم.</p>
        <div class="cta-banner-actions">
          <a href="contact.html" class="btn btn-outline" style="border-color: #FFFFFF; color: #FFFFFF;">طلب عرض سعر</a>
          <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، شاهدت معرض الصور وأود حجز خدمة.')}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp">
            <span>واتساب: 9321 736 54 971+</span>
          </a>
        </div>
      </aside>
    </div>
  </main>
{footer_ar()}
</body>
</html>"""
    with open('ar/gallery.html', 'w', encoding='utf-8') as out:
        out.write(body)
    print("Generated ar/gallery.html")

# ==============================================================================
# 5. GENERATE ar/contact.html
# ==============================================================================
def generate_contact_ar():
    head = common_head_ar(
        title="اتصل بنا — بليسفول لخدمات التنظيف ذ.م.م دبي",
        description="تواصل مع شركة بليسفول لخدمات التنظيف في بر دبي / الكرامة. اطلب عرض سعر فوري عبر واتساب أو الهاتف لمساحتك في دبي.",
        canonical_page="contact",
        active_page="contact"
    )
    header = header_ar("contact")

    body = f"""{head}
{header}
  <main id="main-content" style="padding-top: calc(var(--header-height) + var(--space-2xl));">
    <section class="container" style="margin-bottom: var(--space-2xl);">
      <div class="badge badge-green" style="margin-bottom: var(--space-xs);">
        <span>مركز العمليات والتواصل في بر دبي</span>
      </div>
      <h1>طلب تقدير مجاني وتواصل مباشر</h1>
      <p class="lead">حدد تفاصيل المساحة المطلوبة لإنشاء رسالة استفسار مسبقة الإعداد عبر واتساب، أو تفضل بالاتصال بمقرنا الرئيسي مباشرة.</p>
    </section>

    <section class="container" style="margin-bottom: var(--space-4xl);">
      <div class="contact-layout">
        <!-- Direct Contacts & Office Map Link -->
        <div>
          <div style="background-color: var(--color-surface); border: 1px solid var(--color-border); border-radius: var(--radius-xl); padding: var(--space-2xl); box-shadow: var(--shadow-sm); margin-bottom: var(--space-xl);">
            <h2 style="font-size: 1.5rem; margin-bottom: var(--space-lg);">بيانات المقر الرئيسي</h2>
            
            <div style="display: flex; flex-direction: column; gap: var(--space-lg);">
              <div class="footer-contact-item" style="color: var(--color-ink);">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="var(--color-primary)" stroke-width="2" style="flex-shrink: 0;"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
                <div>
                  <strong>العنوان الفعلي:</strong><br>
                  مبنى الهمسة أ (برج المكاتب)، الطابق الثالث، مكتب 56<br>
                  بجوار أنصار جاليري، بر دبي / الكرامة<br>
                  دبي، الإمارات العربية المتحدة
                </div>
              </div>

              <!-- Clickable Google Maps Link -->
              <div style="margin-top: -0.5rem; padding-right: 2rem;">
                <a href="https://maps.google.com/?q=Al+Hamsa+A+Building+Burdubai+Dubai+UAE" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
                  <span>عرض الموقع على خرائط جوجل &larr;</span>
                </a>
              </div>

              <div class="footer-contact-item" style="color: var(--color-ink);">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="var(--color-primary)" stroke-width="2" style="flex-shrink: 0;"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 1.72 12.84 12.84 0 0 0 0.7 2.81 2 2 0 0 1 -0.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11 -0.45 12.84 12.84 0 0 0 2.81 0.7A2 2 0 0 1 22 16.92z"/></svg>
                <div>
                  <strong>أرقام الهاتف المباشرة:</strong><br>
                  <a href="tel:+97142312956" style="color: var(--color-primary); font-weight: 600;">+971 4 231 2956</a> (الهاتف المكتبي الثابت)<br>
                  <a href="tel:+971547369321" style="color: var(--color-primary); font-weight: 600;">+971 54 736 9321</a> (هاتف متحرك وواتساب)
                </div>
              </div>

              <div class="footer-contact-item" style="color: var(--color-ink);">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="var(--color-primary)" stroke-width="2" style="flex-shrink: 0;"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
                <div>
                  <strong>البريد الإلكتروني الرسمي:</strong><br>
                  <a href="mailto:info.blissfulcleaningsrv@gmail.com" style="color: var(--color-primary); font-weight: 600;">info.blissfulcleaningsrv@gmail.com</a>
                </div>
              </div>
            </div>
          </div>

          <!-- Official Stamp Placement -->
          <div class="stamp-container">
            <img src="../assets/brand/stamp.png" alt="ختم شركة بليسفول لخدمات التنظيف ذ.م.م" class="stamp-img" width="140" height="140" loading="lazy">
            <span class="stamp-caption">شركة مرخصة رسمياً بدبي</span>
          </div>
        </div>

        <!-- Interactive Quote Form -->
        <div class="quote-card">
          <h2 style="font-size: 1.5rem; margin-bottom: var(--space-xs);">إرسال طلب تقدير فوري</h2>
          <p style="font-size: 0.95rem; margin-bottom: var(--space-xl);">اختر الخدمة والمواصفات؛ الضغط على الإرسال يفتح محادثة واتساب مع رسالة جاهزة تتضمن كافة البيانات.</p>

          <form id="quote-form-ar">
            <div class="form-group">
              <label for="service-select-ar" class="form-label">الخدمة المطلوبة *</label>
              <select id="service-select-ar" name="service" class="form-control" required>
                <option value="تنظيف المنازل">تنظيف المنازل (الفلل والشقق السكنية)</option>
                <option value="تنظيف المكاتب والشركات">تنظيف المكاتب والشركات (المساحات التجارية)</option>
                <option value="تنظيف الانتقال والجاهزية">تنظيف الانتقال والجاهزية (تسليم واستلام العقارات)</option>
                <option value="تنظيف الكنب والسجاد">تنظيف الكنب والسجاد (استخلاص عميق للأقمشة)</option>
                <option value="تنظيف الزجاج والواجهات">تنظيف الزجاج والواجهات (تلميع صفاء تام)</option>
                <option value="تنظيف ما بعد البناء والتشطيب">تنظيف ما بعد البناء والتشطيب (إزالة المخلفات الدقيقة)</option>
              </select>
            </div>

            <div class="form-group">
              <label for="client-name-ar" class="form-label">الاسم الكريم *</label>
              <input type="text" id="client-name-ar" name="name" class="form-control" placeholder="مثال: عبد الله المري" required>
            </div>

            <div class="form-group">
              <label for="client-phone-ar" class="form-label">رقم الهاتف / الواتساب *</label>
              <input type="tel" id="client-phone-ar" name="phone" class="form-control" placeholder="+971 50 000 0000" required>
            </div>

            <div class="form-group">
              <label for="client-area-ar" class="form-label">المنطقة أو الحي في دبي *</label>
              <input type="text" id="client-area-ar" name="area" class="form-control" placeholder="مثال: وسط مدينة دبي، بر دبي، دبي مارينا" required>
            </div>

            <div class="form-group">
              <label for="client-date-ar" class="form-label">الموعد المفضل</label>
              <input type="date" id="client-date-ar" name="date" class="form-control">
            </div>

            <div class="form-group">
              <label for="client-notes-ar" class="form-label">تفاصيل العقار أو ملاحظات خاصة</label>
              <textarea id="client-notes-ar" name="notes" rows="3" class="form-control" placeholder="مثال: شقة غرفتين وصالة مع زجاج الشرفة، وأرضيات رخام..."></textarea>
            </div>

            <div style="display: flex; gap: var(--space-md); flex-wrap: wrap; margin-top: var(--space-xl);">
              <button type="submit" class="btn btn-whatsapp btn-lg" style="flex-grow: 1;">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.007c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86.174.086.275.072.376-.043.101-.116.433-.506.549-.68.116-.173.231-.145.39-.086s1.011.477 1.184.564.289.13.332.202c.043.073.043.419-.101.825z"/></svg>
                <span>إرسال الطلب عبر واتساب</span>
              </button>
              <a href="mailto:info.blissfulcleaningsrv@gmail.com?subject={urllib_quote('طلب عرض سعر تنظيف — بليسفول')}" class="btn btn-outline btn-lg">
                <span>المراسلة بالبريد</span>
              </a>
            </div>
          </form>
        </div>
      </div>
    </section>
  </main>
{footer_ar()}
  <script type="module">
    // Arabic Quote Form submission handler
    const formAr = document.getElementById('quote-form-ar');
    if (formAr) {{
      formAr.addEventListener('submit', (e) => {{
        e.preventDefault();
        const service = formAr.querySelector('[name="service"]')?.value || 'تنظيف';
        const name = formAr.querySelector('[name="name"]')?.value || 'عميل';
        const phone = formAr.querySelector('[name="phone"]')?.value || '';
        const area = formAr.querySelector('[name="area"]')?.value || 'دبي';
        const date = formAr.querySelector('[name="date"]')?.value || 'في أقرب موعد';
        const notes = formAr.querySelector('[name="notes"]')?.value || 'لا توجد ملاحظات إضافية';

        const lines = [
          'مرحباً بليسفول لخدمات التنظيف،',
          '',
          'أود طلب عرض سعر:',
          '- الخدمة المطلوبة: ' + service,
          '- الاسم: ' + name,
          '- رقم التواصل: ' + phone,
          '- المنطقة / العنوان بدبي: ' + area,
          '- الموعد المفضل: ' + date,
          '- ملاحظات إضافية: ' + notes,
          '',
          'شكراً لكم!'
        ];
        const msg = lines.join(String.fromCharCode(10));
        
        const url = 'https://wa.me/971547369321?text=' + encodeURIComponent(msg);
        window.open(url, '_blank', 'noopener,noreferrer');
      }});
    }}
  </script>
</body>
</html>"""
    with open('ar/contact.html', 'w', encoding='utf-8') as out:
        out.write(body)
    print("Generated ar/contact.html")

# ==============================================================================
# 6. GENERATE ar/404.html
# ==============================================================================
def generate_404_ar():
    head = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <title>404 الصفحة غير موجودة — بليسفول لخدمات التنظيف ذ.م.م</title>
  <meta name="description" content="الصفحة المطلوبة غير متوفرة أو تم نقلها. يرجى العودة إلى الصفحة الرئيسية أو التواصل معنا عبر واتساب.">
  <link rel="canonical" href="https://blissfulcleaning.ae/ar/404.html">
  <link rel="icon" type="image/x-icon" href="../favicon.ico">
  <link rel="stylesheet" href="../css/styles.min.css">
</head>
<body style="min-height: 100vh; display: flex; flex-direction: column;">
"""
    body = f"""{head}
  <!-- Header -->
  <header class="site-header" role="banner">
    <div class="container header-inner">
      <a href="index.html" class="brand-link" aria-label="بليسفول لخدمات التنظيف ذ.م.م">
        <img src="../assets/brand/logo-96.webp" alt="شعار بليسفول لخدمات التنظيف" class="brand-logo" width="44" height="44">
        <div class="brand-text">
          <span class="brand-name">بليسفول</span>
          <span class="brand-sub">لخدمات التنظيف ذ.م.م</span>
        </div>
      </a>
      <a href="index.html" class="btn btn-outline btn-sm">العودة للرئيسية</a>
    </div>
  </header>

  <main id="main-content" style="flex-grow: 1; display: flex; align-items: center; justify-content: center; padding-block: var(--space-4xl);">
    <div class="container text-center" style="max-width: 640px; text-align: center;">
      <div class="badge badge-green" style="margin-bottom: var(--space-md);">خطأ 404</div>
      <h1 style="font-size: clamp(3rem, 6vw, 5.5rem); margin-bottom: var(--space-xs); color: var(--color-primary);">404</h1>
      <h2>هذه المساحة فارغة ولامعة تماماً</h2>
      <p style="margin-inline: auto; margin-bottom: var(--space-2xl);">لم نتمكن من العثور على الصفحة المطلوبة، ربما تم تغيير مسارها أو حذفها. دعنا نرشدك إلى صفحاتنا الأساسية.</p>
      
      <div style="display: flex; gap: var(--space-md); justify-content: center; flex-wrap: wrap;">
        <a href="index.html" class="btn btn-primary btn-lg">الصفحة الرئيسية</a>
        <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، لدي استفسار.')}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-lg">مراسلة عبر واتساب</a>
      </div>
    </div>
  </main>

  <footer class="site-footer" style="padding-block: var(--space-xl);">
    <div class="container text-center" style="text-align: center; color: #CBD5E1; font-size: 0.85rem;">
      &copy; 2026 بليسفول لخدمات التنظيف ذ.م.م. بر دبي / الكرامة، دبي، الإمارات العربية المتحدة.
    </div>
  </footer>
</body>
</html>"""
    with open('ar/404.html', 'w', encoding='utf-8') as out:
        out.write(body)
    print("Generated ar/404.html")

generate_index_ar()
generate_services_ar()
generate_about_ar()
generate_gallery_ar()
generate_contact_ar()
generate_404_ar()
print("All 6 Arabic RTL pages generated successfully.")
