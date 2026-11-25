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
  {'<link rel="preload" as="image" href="../assets/images/hero-living-room-800.webp" media="(max-width: 768px)" type="image/webp" fetchpriority="high">' if active_page == 'home' else ''}
  {'<link rel="preload" as="image" href="../assets/images/hero-living-room-1200.webp" media="(min-width: 769px)" type="image/webp" fetchpriority="high">' if active_page == 'home' else ''}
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
    return f"""  <!-- Top Corporate Business Bar -->
  <div class="top-bar">
    <div class="container top-bar-inner">
      <div class="top-bar-contact">
        <a href="tel:{b['phone_landline'].replace(' ', '')}" class="top-bar-item">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 1.72 12.84 12.84 0 0 0 0.7 2.81 2 2 0 0 1 -0.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11 -0.45 12.84 12.84 0 0 0 2.81 0.7A2 2 0 0 1 22 16.92z"/></svg>
          <span dir="ltr">{b['phone_landline']}</span>
        </a>
        <a href="https://wa.me/971547369321" target="_blank" rel="noopener noreferrer" class="top-bar-item">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.007c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86.174.086.275.072.376-.043.101-.116.433-.506.549-.68.116-.173.231-.145.39-.086s1.011.477 1.184.564.289.13.332.202c.043.073.043.419-.101.825z"/></svg>
          <span dir="ltr">{b['phone_mobile']}</span>
        </a>
      </div>
      <div class="top-bar-location">
        <span class="live-status-dot" aria-hidden="true"></span>
        <span>دبي <span id="dubai-live-time">14:50 GST</span> &bull; مركز عمليات بر دبي نشط</span>
      </div>
    </div>
  </div>

  <!-- Header -->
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
    <div style="display: flex; gap: var(--space-md); flex-direction: column; margin-top: var(--space-lg);">
      <a href="contact.html" class="btn btn-primary btn-lg">طلب تقدير مجاني</a>
      <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن خدماتكم.')}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-lg">تواصل عبر واتساب</a>
      <a href="{en_target}" class="lang-switch" style="align-self: flex-start;" aria-label="Switch to English website">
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
            <span class="stamp-caption">كيان تجاري مرخص رسمياً بدبي</span>
          </div>
        </div>

        <div>
          <h3 class="footer-heading">خدماتنا</h3>
          <ul class="footer-links">
            <li><a href="services.html#home-cleaning" class="footer-link">تنظيف المنازل</a></li>
            <li><a href="services.html#office-cleaning" class="footer-link">تنظيف المكاتب</a></li>
            <li><a href="services.html#move-in-move-out" class="footer-link">الانتقال والجاهزية</a></li>
            <li><a href="services.html#sofa-and-carpet" class="footer-link">الكنب والسجاد</a></li>
            <li><a href="services.html#windows-and-glass" class="footer-link">الزجاج والواجهات</a></li>
            <li><a href="services.html#post-construction" class="footer-link">ما بعد البناء</a></li>
          </ul>
        </div>

        <div>
          <h3 class="footer-heading">الشركة</h3>
          <ul class="footer-links">
            <li><a href="about.html" class="footer-link">عن الشركة</a></li>
            <li><a href="gallery.html" class="footer-link">معرض الصور</a></li>
            <li><a href="contact.html" class="footer-link">الاتصال والموقع</a></li>
            <li><a href="../index.html" class="footer-link">English Version</a></li>
          </ul>
        </div>

        <div>
          <h3 class="footer-heading">المقر الرئيسي والتواصل</h3>
          <address style="font-style: normal;">
            <div class="footer-contact-item">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
              <span>{b['address']['full_ar']}</span>
            </div>
            <div class="footer-contact-item">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 1.72 12.84 12.84 0 0 0 0.7 2.81 2 2 0 0 1 -0.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11 -0.45 12.84 12.84 0 0 0 2.81 0.7A2 2 0 0 1 22 16.92z"/></svg>
              <div>
                <a href="tel:{b['phone_landline'].replace(' ', '')}" class="footer-link" dir="ltr">{b['phone_landline']}</a> (الهاتف المكتبي)<br>
                <a href="tel:{b['phone_mobile'].replace(' ', '')}" class="footer-link" dir="ltr">{b['phone_mobile']}</a> (متحرك وواتساب)
              </div>
            </div>
            <div class="footer-contact-item">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
              <a href="mailto:{b['email']}" class="footer-link">{b['email']}</a>
            </div>
          </address>
        </div>
      </div>

      <div class="footer-bottom">
        <div>&copy; 2026 بليسفول لخدمات التنظيف ذ.م.م. جميع الحقوق محفوظة. مرخصة رسمياً بدبي.</div>
        <div>مبنى الهمسة أ &bull; بر دبي / الكرامة</div>
      </div>
    </div>
  </footer>

  <!-- Floating WhatsApp Button -->
  <a href="https://wa.me/971547369321?text={wa_msg}" target="_blank" rel="noopener noreferrer" class="floating-whatsapp" aria-label="تواصل معنا عبر واتساب">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.007c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86.174.086.275.072.376-.043.101-.116.433-.506.549-.68.116-.173.231-.145.39-.086s1.011.477 1.184.564.289.13.332.202c.043.073.043.419-.101.825z"/></svg>
    <span>واتساب</span>
  </a>

  <!-- Motion & Smooth Scroll Vendors (Deferred) -->
  <script src="../js/vendor/gsap.min.js" defer></script>
  <script src="../js/vendor/ScrollTrigger.min.js" defer></script>
  <script src="../js/vendor/lenis.min.js" defer></script>

  <!-- Application Modules -->
  <script type="module" src="../js/main.js"></script>
"""

# ==============================================================================
# 1. GENERATE ar/index.html
# ==============================================================================
def generate_index_ar():
    head = common_head_ar(
        title="بليسفول لخدمات التنظيف ذ.م.م — خدمات تنظيف تجارية وسكنية في دبي",
        description="خدمات تنظيف تجارية وسكنية معتمدة في دبي. مقرنا في بر دبي / الكرامة، مبنى الهمسة أ. شركة مرخصة رسمياً تقدم أعلى معايير النظافة والبريق.",
        canonical_page="index",
        active_page="home"
    )
    header = header_ar("home")
    
    # Services cards markup
    services_markup = ""
    for idx, s in enumerate(services):
        services_markup += f"""        <article class="service-card">
          <div class="service-card-media">
            <img src="../{s['image'].replace('.webp', '-800.webp')}" alt="{s['alt_ar']}" width="800" height="500" loading="lazy">
          </div>
          <div class="service-card-body">
            <div class="service-card-header">
              <span class="service-card-code">القسم 0{idx+1} // مواصفة معمارية</span>
            </div>
            <h3 class="service-card-title">{s['title_ar']}</h3>
            <div class="service-card-tagline">{s['tagline_ar']}</div>
            <p class="service-card-desc">{s['description_ar']}</p>
            <div class="service-card-cta">
              <a href="services.html#{s['id']}" class="service-card-link">تفاصيل الخدمة &larr;</a>
              <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود حجز خدمة ' + s['title_ar'])}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-sm">حجز واتساب</a>
            </div>
          </div>
        </article>\n"""

    body = f"""{head}
{header}
  <main id="main-content">
    <!-- Hero Section (Architectural Care & Dynamic Visual Showcase) -->
    <section class="hero-section" aria-labelledby="hero-heading">
      <div class="container hero-grid">
        <div class="hero-content">
          <h1 id="hero-heading" class="hero-title">خدمات تنظيف تجارية وسكنية <span class="hero-accent-text">بمستوى معماري</span> في دبي</h1>
          <p class="hero-lead">تقدم بليسفول لخدمات التنظيف ذ.م.م حلول نظافة دقيقة للمساحات السكنية الراقية، والمكاتب التنفيذية، واستلام وتسليم العقارات في إمارة دبي، وفق بروتوكولات هندسية تحمي خامات الرخام والزجاج المعماري.</p>

          <!-- Core Direct Service Fast-Pills -->
          <div class="hero-service-pills" aria-label="أقسام الخدمات الرئيسية">
            <a href="services.html#residential" class="hero-service-pill">
              <span class="pill-spark">✦</span>
              <span>فلل ومنازل راقية</span>
            </a>
            <a href="services.html#commercial" class="hero-service-pill">
              <span class="pill-spark">✦</span>
              <span>مكاتب تنفيذية</span>
            </a>
            <a href="services.html#post-construction" class="hero-service-pill">
              <span class="pill-spark">✦</span>
              <span>استلام وتسليم العقارات</span>
            </a>
            <a href="services.html#specialized" class="hero-service-pill">
              <span class="pill-spark">✦</span>
              <span>تلميع الرخام والواجهات</span>
            </a>
          </div>

          <div class="hero-actions">
            <a href="contact.html" class="btn btn-primary btn-lg">طلب تقدير للمساحة</a>
            <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود طلب عرض سعر.')}" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-lg">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.007c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86.174.086.275.072.376-.043.101-.116.433-.506.549-.68.116-.173.231-.145.39-.086s1.011.477 1.184.564.289.13.332.202c.043.073.043.419-.101.825z"/></svg>
              <span>تنسيق واتساب المباشر</span>
            </a>
          </div>

          <!-- Hero Ledger Grid with Direct Active Links -->
          <div class="hero-ledger-grid">
            <a href="tel:+97142312956" class="hero-ledger-cell" aria-label="الاتصال بالهاتف المكتبي">
              <span class="ledger-label">الهاتف المكتبي</span>
              <span class="ledger-value" dir="ltr">+971 4 231 2956</span>
              <span class="ledger-action">اتصال مباشر &larr;</span>
            </a>
            <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن خدماتكم.')}" target="_blank" rel="noopener noreferrer" class="hero-ledger-cell" aria-label="مراسلة واتساب">
              <span class="ledger-label">متحرك وواتساب</span>
              <span class="ledger-value" dir="ltr">+971 54 736 9321</span>
              <span class="ledger-action">محادثة واتساب &larr;</span>
            </a>
            <a href="https://maps.google.com/?q=Al+Hamsa+A+Building+Burdubai+Dubai" target="_blank" rel="noopener noreferrer" class="hero-ledger-cell" aria-label="موقع المقر المركزي في بر دبي على خرائط جوجل">
              <span class="ledger-label">المقر المركزي</span>
              <span class="ledger-value">مبنى الهمسة أ، بر دبي</span>
              <span class="ledger-action">عرض الخريطة &larr;</span>
            </a>
            <div class="hero-ledger-cell">
              <span class="ledger-label">الترخيص التجاري</span>
              <span class="ledger-value">شركة ذات مسؤولية محدودة</span>
              <span class="ledger-action">ترخيص دبي ساري &check;</span>
            </div>
          </div>
        </div>

        <!-- Hero Dynamic Visual Card (3D Tilt & Specular Luster) -->
        <div class="hero-frame-wrap">
          <div class="hero-visual-card">
            <div class="hero-visual">
              <picture>
                <source media="(max-width: 768px)" srcset="../assets/images/hero-living-room-800.webp" type="image/webp">
                <source media="(min-width: 769px)" srcset="../assets/images/hero-living-room-1200.webp 1200w, ../assets/images/hero-living-room-1672.webp 1672w" type="image/webp">
                <img src="../assets/images/hero-living-room.webp" alt="غرفة معيشة فاخرة بدبي بأرضيات رخامية وإضاءة نهارية صافية" width="1672" height="941" fetchpriority="high">
              </picture>
              <!-- Specular glass reflection sweep -->
              <div class="hero-glass-sweep" aria-hidden="true"></div>
            </div>

            <!-- Floating Quality Benchmark Glass Card -->
            <div class="hero-floating-card hero-floating-bottom" aria-hidden="true">
              <div class="floating-card-icon">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><polyline points="9 12 11 14 15 10"/></svg>
              </div>
              <div class="floating-card-content">
                <span class="floating-card-title">بروتوكول حماية الرخام والواجهات</span>
                <span class="floating-card-desc">مواد متعادلة &bull; بدون شوائب &bull; معايير هندسية</span>
              </div>
            </div>
          </div>

          <div class="hero-plate-caption">
            <span>لوحة 01.0 // تشطيب المساحات السكنية الفاخرة</span>
            <span>وسط مدينة دبي</span>
          </div>
        </div>
      </div>
    </section>

    <!-- SIGNATURE HORIZON WIPE REVEAL (Interactive & Scroll-Driven) -->
    <section class="wipe-section" aria-label="مقارنة مستوى النظافة قبل وبعد التدخل التخصصي">
      <div class="container">
        <div class="section-divider-line" aria-hidden="true"></div>
        <div class="wipe-header">
          <div class="editorial-tag" style="justify-content: center;">
            <span>معيار النقاء المعماري // مختبر دبي</span>
          </div>
          <h2>التحول الدقيق: استعادة نقاء السطح الأصلي</h2>
          <p>اسحب المؤشر أفقياً أو مرر الصفحة لرؤية تأثير معاييرنا الاحترافية في إزالة الغبار الدقيق وتلميع الرخام الإيطالي واستعادة نقاء المكان.</p>
        </div>

        <div class="wipe-stage-wrapper" role="region" aria-label="مقارنة بصرية بين حالة المكان قبل وبعد التنظيف">
          <div class="wipe-percent-readout">[ نسبة الإنجاز: 50% ]</div>

          <!-- Dusty Room Base Layer -->
          <div class="wipe-layer wipe-layer-dirty">
            <picture>
              <source media="(max-width: 640px)" srcset="../assets/images/hero-mobile-dirty.webp" type="image/webp">
              <img src="../assets/images/living-room-dirty.webp" alt="غرفة معيشة يعلوها غبار الصحراء الدقيق قبل التنظيف المتخصص" width="1672" height="941" loading="lazy">
            </picture>
            <div class="wipe-label wipe-label-dirty">الحالة 01 // ترسبات غبار الصحراء</div>
          </div>

          <!-- Pristine Room Clean Layer (Clipped via Scroll & Drag) -->
          <div class="wipe-layer wipe-layer-clean">
            <picture>
              <source media="(max-width: 640px)" srcset="../assets/images/hero-mobile.webp" type="image/webp">
              <img src="../assets/images/hero-living-room.webp" alt="غرفة معيشة متألقة بأرضيات رخامية ناصعة بعد إتمام التنظيف المتخصص" width="1672" height="941" loading="lazy">
            </picture>
            <div class="wipe-label wipe-label-clean">الحالة 02 // تشطيب متجدد ومصقول</div>
          </div>

          <!-- Divider & Metallic Drag Handle -->
          <div class="wipe-divider" aria-hidden="true"></div>
          <div class="wipe-handle" role="slider" aria-label="مؤشر سحب مقارنة مستوى النظافة" aria-valuenow="50" aria-valuemin="0" aria-valuemax="100" tabindex="0">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 7l-5 5 5 5V7zm8 0v10l5-5-5-5z"/></svg>
          </div>
        </div>
      </div>
    </section>

    <!-- INTERACTIVE SCOPE & DURATION ESTIMATOR WORKBENCH -->
    <section class="estimator-section" id="scope-estimator" aria-labelledby="estimator-heading">
      <div class="container">
        <div class="section-divider-line" aria-hidden="true"></div>
        <div class="section-head-editorial">
          <span class="editorial-kicker">التقدير الفني // حاسبة النطاق والوقت</span>
          <div class="section-head-row">
            <h2 id="estimator-heading" class="section-title-large">احسب نطاق تنظيف عقاركم والمدة التقديرية</h2>
            <p class="section-head-desc">اختر تصنيف عقاركم وحدد المساحة بالقدم المربع للاطلاع الفوري على حجم الطاقم المتخصص المقترح، والبروتوكول الفني المعتمد، والمدة الزمنية المتوقعة.</p>
          </div>
        </div>

        <div class="estimator-workbench">
          <div>
            <label class="form-label">1. اختر تصنيف العقار</label>
            <div class="estimator-type-selector">
              <button type="button" class="estimator-type-btn is-active" data-property-type="apartment">
                شقة سكنية
              </button>
              <button type="button" class="estimator-type-btn" data-property-type="villa">
                فيلا خاصة / بنتهاوس
              </button>
              <button type="button" class="estimator-type-btn" data-property-type="office">
                مكتب تجاري / شركة
              </button>
              <button type="button" class="estimator-type-btn" data-property-type="handover">
                تسليم واستلام / انتقال
              </button>
            </div>

            <div class="estimator-slider-wrapper">
              <div class="estimator-slider-header">
                <label for="estimator-size-slider" class="form-label" style="margin-bottom: 0;">2. المساحة التقريبية (قدم مربع)</label>
                <span id="estimator-size-display" class="estimator-slider-val">1,200 قدم²</span>
              </div>
              <input type="range" id="estimator-size-slider" class="estimator-range" min="500" max="8000" step="100" value="1200" aria-label="شريط تمرير تحديد مساحة العقار">
            </div>

            <div>
              <label class="form-label">3. البروتوكول الفني المخصص للأسطح</label>
              <p id="estimator-protocol" class="estimator-protocol-preview" style="color: var(--color-ink-secondary); margin-bottom: 0;">
                تلميع رخام بمحاليل محايدة، إزالة دهون المطبخ، تعقيم ترويبة الحمام، تنظيف زجاج كامل
              </p>
            </div>
          </div>

          <div class="estimator-results-card">
            <div class="hero-tag" style="color: #60A5FA;">التقدير الميداني</div>
            <div class="estimator-stat-grid">
              <div>
                <div class="estimator-stat-val" id="estimator-duration">3.5 ساعات تقريباً</div>
                <div class="estimator-stat-lbl">المدة الزمنية المتوقعة</div>
              </div>
              <div>
                <div class="estimator-stat-val" id="estimator-crew">2 فنيين متخصصين</div>
                <div class="estimator-stat-lbl">الطاقم المتخصص المقترح</div>
              </div>
            </div>

            <p style="font-size: 0.8125rem; color: #94A3B8; margin-bottom: 0; line-height: 1.4;">
              يشمل استخدام فلاتر HEPA عالية الكفاءة، ومركبات غير كاشطة، وإشراف ميداني كامل قبل اعتماد التسليم.
            </p>

            <a id="estimator-whatsapp-btn" href="https://wa.me/971547369321" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-lg" style="width: 100%; justify-content: center;">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.007c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86.174.086.275.072.376-.043.101-.116.433-.506.549-.68.116-.173.231-.145.39-.086s1.011.477 1.184.564.289.13.332.202c.043.073.043.419-.101.825z"/></svg>
              <span>تأكيد الموعد عبر واتساب</span>
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- ARCHITECTURAL MATERIAL STANDARDS (SURFACE CONSERVATION BENCHMARKS) -->
    <section class="benchmark-section" aria-labelledby="benchmark-heading">
      <div class="container">
        <div class="section-divider-line" aria-hidden="true"></div>
        <div class="section-head-editorial">
          <span class="editorial-kicker">سلامة المواد // معايير دبي الهندسية</span>
          <div class="section-head-row">
            <h2 id="benchmark-heading" class="section-title-large">معايير مخصصة للأسطح الفاخرة والرخام والواجهات المعمارية</h2>
            <p class="section-head-desc">تجمع بيئة دبي بين ذرات رمال الصحراء، ورطوبة السواحل، والأشعة فوق البنفسجية. نحن نضبط محاليل التنظيف وكثافة اللبادات وفقاً لنوع الحجر، والمعادن، وطبقات طلاء الزجاج في عقاركم.</p>
          </div>
        </div>

        <div class="standards-triptych">
          <!-- Benchmark 01: Natural Stone & Italian Marble -->
          <article class="standard-spec-card">
            <div class="standard-spec-header">
              <span class="spec-number">01</span>
              <span class="spec-tag">كالاكاتا &bull; ستاتواريو &bull; ترافيرتين</span>
            </div>
            <h3 class="standard-spec-title">الرخام الطبيعي والأحجار المصقولة</h3>
            <p class="standard-spec-desc">تتسبب الرمال الصحراوية الدقيقة والمياه عالية القلوية في خدوش مجهرية وتآكل كيميائي لأرضيات الرخام الفاخرة.</p>
            <div class="standard-protocol-box">
              <span class="protocol-box-label">بروتوكول بليسفول</span>
              <p>لبادات بلورة محايدة كيميائياً (pH 7.0)، وتلميع بأقراص الألماس المشبعة بالراتنج، ومعالجة مسامية تعيد البريق الطبيعي دون تراكم طبقات شمعية.</p>
            </div>
            <div class="standard-spec-footer">
              <span>خالٍ تماماً من الأحماض &bull; تشطيب مصقول ناعم</span>
            </div>
          </article>

          <!-- Benchmark 02: Architectural Glazing & Low-E Facades -->
          <article class="standard-spec-card">
            <div class="standard-spec-header">
              <span class="spec-number">02</span>
              <span class="spec-tag">واجهات LOW-E &bull; درابزينات زجاجية</span>
            </div>
            <h3 class="standard-spec-title">الواجهات الزجاجية المعمارية</h3>
            <p class="standard-spec-desc">يلتصق رذاذ ملح البحر وغبار المعادن الصحراوي بالزجاج تحت حرارة الشمس الشديدة مشكلاً طبقة ضبابية عنيدة يصعب إزالتها.</p>
            <div class="standard-protocol-box">
              <span class="protocol-box-label">بروتوكول بليسفول</span>
              <p>غسيل بمياه منزوعة الأيونات فائقة النقاوة، ومساحات مطاطية معايرة الضغط، وعناية بفواصل السيليكون لصفاء بصري تام من الأرضية إلى السقف بدون أي خطوط.</p>
            </div>
            <div class="standard-spec-footer">
              <span>مياه منزوعة الأيونات &bull; صفاء كريستالي خالٍ من الخطوط</span>
            </div>
          </article>

          <!-- Benchmark 03: Executive Joinery & Fine Textiles -->
          <article class="standard-spec-card">
            <div class="standard-spec-header">
              <span class="spec-number">03</span>
              <span class="spec-tag">ألياف طبيعية &bull; أخشاب ديكورية</span>
            </div>
            <h3 class="standard-spec-title">الأخشاب المعمارية والأقمشة الفاخرة</h3>
            <p class="standard-spec-desc">يؤدي تكييف الهواء المستمر لجفاف قشور الخشب الطبيعي، بينما يتغلغل الغبار الدقيق عميقاً في ألياف المخمل والحرير والصوف.</p>
            <div class="standard-protocol-box">
              <span class="protocol-box-label">بروتوكول بليسفول</span>
              <p>حقن وسحب منخفض الرطوبة، واختبار ثبات الألوان مسبقاً، وتطهير كهروستاتيكي يلتقط الأتربة الدقيقة ويحمي بنية النسيج من الانكماش.</p>
            </div>
            <div class="standard-spec-footer">
              <span>استخلاص منخفض الرطوبة &bull; آمن تماماً على الأنسجة</span>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- OPERATIONAL DIVISIONS (ASYMMETRICAL ATELIER SHOWCASE) -->
    <section class="services-section" aria-labelledby="services-heading">
      <div class="container">
        <div class="section-divider-line" aria-hidden="true"></div>
        <div class="section-head-editorial">
          <span class="editorial-kicker">الأقسام التشغيلية // إمارة دبي</span>
          <div class="section-head-row">
            <h2 id="services-heading" class="section-title-large">عناية متخصصة بالأسطح عبر ستة قطاعات احترافية</h2>
            <a href="services.html" class="btn btn-outline">كتالوج المواصفات الكامل &larr;</a>
          </div>
        </div>

        <!-- Flagship Feature 01: Private Villa & Penthouse -->
        <article class="flagship-service-row">
          <div class="flagship-service-content">
            <div class="division-code-badge">القسم 01 // العناية بالفلل والمساحات السكنية الراقية</div>
            <h3 class="flagship-service-title">الفلل الخاصة والبنتهاوس الفاخر</h3>
            <p class="flagship-service-lead">عناية دورية وعميقة مصممة خصيصاً للقصور والفلل الفاخرة في تلال الإمارات، نخلة جميرا، وداون تاون دبي.</p>
            <p class="flagship-service-body">تخضع كل غرفة لبروتوكول تطهير دقيق وحماية متقدمة للأسطح. نوفر فنيين متفرغين ومدربين مع محاليل مخصصة للرخام المتطابق، وخزائن اللاكيه المخصصة، والواجهات الزجاجية ذات الارتفاعات المزدوجة.</p>
            
            <div class="flagship-specs-grid">
              <div class="flagship-spec-item">
                <span class="spec-bullet">&bull;</span>
                <div>
                  <strong>صيانة وتلميع الرخام:</strong>
                  <span>تلميع متعادل الحموضة، تطهير ترويبة البلاط، واستعادة اللمعان غير القابل للانزلاق.</span>
                </div>
              </div>
              <div class="flagship-spec-item">
                <span class="spec-bullet">&bull;</span>
                <div>
                  <strong>تعقيم أجنحة الطهي والمطابخ:</strong>
                  <span>إزالة دهون الأجهزة بالحرارة العالية، عناية بأجهزة Sub-Zero و Gaggenau، وتعقيم كامل للخزائن.</span>
                </div>
              </div>
              <div class="flagship-spec-item">
                <span class="spec-bullet">&bull;</span>
                <div>
                  <strong>سحب الغبار من الارتفاعات:</strong>
                  <span>التقاط كهروستاتيكي للأتربة من الثريات الفاخرة، وتجاويف إضاءة LED، وشبكات التكييف.</span>
                </div>
              </div>
            </div>

            <div class="flagship-service-actions">
              <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن خدمة تنظيف الفلل الخاصة.')}" target="_blank" rel="noopener noreferrer" class="btn btn-primary">
                <span>حجز خدمة الفلل عبر واتساب</span>
                <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><line x1="19" y1="12" x2="5" y2="12"></line><polyline points="12 19 5 12 12 5"></polyline></svg>
              </a>
              <a href="services.html#home-cleaning" class="nav-link" style="font-weight: 600;">تفاصيل القسم بالكامل &larr;</a>
            </div>
          </div>

          <div class="flagship-service-visual">
            <div class="flagship-visual-frame">
              <picture>
                <source media="(max-width: 768px)" srcset="../assets/images/service-home.webp" type="image/webp">
                <img src="../assets/images/service-home.webp" alt="مطبخ راق وصالة طعام رخامية بعد خدمة التنظيف السكني من بليسفول" width="800" height="560" loading="lazy">
              </picture>
            </div>
            <div class="hero-plate-caption">
              <span>لوحة 02.1 // مواصفة العناية بالفلل السكنية</span>
              <span>تلال الإمارات &bull; نخلة جميرا</span>
            </div>
          </div>
        </article>

        <!-- Flagship Feature 02: Executive Corporate Suites -->
        <article class="flagship-service-row is-reversed">
          <div class="flagship-service-visual">
            <div class="flagship-visual-frame">
              <picture>
                <source media="(max-width: 768px)" srcset="../assets/images/service-office.webp" type="image/webp">
                <img src="../assets/images/service-office.webp" alt="غرفة اجتماعات تنفيذية وممر زجاجي في شركة بدبي بعد التنظيف التجاري" width="800" height="560" loading="lazy">
              </picture>
            </div>
            <div class="hero-plate-caption">
              <span>لوحة 02.2 // مقرات الشركات وبيئات العمل</span>
              <span>مركز دبي المالي (DIFC) &bull; الخليج التجاري</span>
            </div>
          </div>

          <div class="flagship-service-content">
            <div class="division-code-badge">القسم 02 // مقرات الشركات والمكاتب التجارية</div>
            <h3 class="flagship-service-title">الأجنحة والمكاتب التنفيذية للشركات</h3>
            <p class="flagship-service-lead">نظافة دورية هادئة وسرية مصممة للشركات والمكاتب العائلية ومقرات الأعمال في مركز دبي المالي، داون تاون دبي، والخليج التجاري.</p>
            <p class="flagship-service-body">جدول زمني مرن ومنسق تماماً خارج ساعات العمل الرسمية لضمان عدم التأثير إطلاقاً على سير العمل، مع جاهزية تامة لقاعات الاجتماعات ونظافة مضادة للشحنات الساكنة للأجهزة الإلكترونية.</p>
            
            <div class="flagship-specs-grid">
              <div class="flagship-spec-item">
                <span class="spec-bullet">&bull;</span>
                <div>
                  <strong>عناية مضادة للشحنات بأجهزة العمل:</strong>
                  <span>تنظيف دقيق للحواسيب والشاشات بمواد آمنة خالية من المواد المسببة للتآكل.</span>
                </div>
              </div>
              <div class="flagship-spec-item">
                <span class="spec-bullet">&bull;</span>
                <div>
                  <strong>جاهزية غرف الاجتماعات التنفيذية:</strong>
                  <span>تلميع الفواصل الزجاجية العازلة للصوت بدون خطوط، وترطيب طاولات الخشب الطبيعي، وتعقيم أجهزة العرض.</span>
                </div>
              </div>
              <div class="flagship-spec-item">
                <span class="spec-bullet">&bull;</span>
                <div>
                  <strong>بيئة الضيافة ونقاء الهواء:</strong>
                  <span>تمريرات شفط بفلاتر HEPA، وإزالة دهون ركن القهوة، وتعقيم نقاط التلامس المتكررة.</span>
                </div>
              </div>
            </div>

            <div class="flagship-service-actions">
              <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن خدمة تنظيف المكاتب والشركات.')}" target="_blank" rel="noopener noreferrer" class="btn btn-primary">
                <span>حجز خدمة المكاتب عبر واتساب</span>
                <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><line x1="19" y1="12" x2="5" y2="12"></line><polyline points="12 19 5 12 12 5"></polyline></svg>
              </a>
              <a href="services.html#office-cleaning" class="nav-link" style="font-weight: 600;">تفاصيل القسم التجاري &larr;</a>
            </div>
          </div>
        </article>

        <!-- Specialized Divisions Architectural Directory Ledger -->
        <div class="specialized-ledger-wrap">
          <div class="specialized-ledger-header">
            <span class="ledger-header-code">الأقسام 03 - 06 // الدليل الفني للخدمات التخصصية</span>
            <span class="ledger-header-note">جاهزية الانطلاق من بر دبي</span>
          </div>

          <div class="specialized-ledger-list">
            <!-- Row 03 -->
            <div class="specialized-ledger-row">
              <div class="ledger-col-id">القسم 03</div>
              <div class="ledger-col-info">
                <h4 class="ledger-row-title">تنظيف وتجهيز عقارات الانتقال والتسليم (Move-In / Move-Out)</h4>
                <p class="ledger-row-desc">تنظيف شامل وتجهيز عميق للعقارات السكنية الشاغرة. تعقيم الخزائن المدمجة، ومناطق الأجهزة، وترويبة الأرضيات لضمان تسليم سلس بين المالك والمستأجر.</p>
              </div>
              <div class="ledger-col-meta">
                <span class="ledger-tag">عقارات شاغرة</span>
                <span class="ledger-tag">جاهزية التسليم</span>
              </div>
              <div class="ledger-col-action">
                <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول، أود حجز خدمة تنظيف الانتقال والتسليم.')}" target="_blank" rel="noopener noreferrer" class="btn btn-sm btn-outline">حجز عبر واتساب &nwarr;</a>
              </div>
            </div>

            <!-- Row 04 -->
            <div class="specialized-ledger-row">
              <div class="ledger-col-id">القسم 04</div>
              <div class="ledger-col-info">
                <h4 class="ledger-row-title">تنظيف واستخلاص أقمشة الكنب والسجاد</h4>
                <p class="ledger-row-desc">استخلاص عميق منخفض الرطوبة يزيل ذرات الغبار الصحراوي والبقع ومسببات الحساسية من الأثاث والمفروشات دون إتلاف النسيج أو بهتان الألوان.</p>
              </div>
              <div class="ledger-col-meta">
                <span class="ledger-tag">ألياف طبيعية</span>
                <span class="ledger-tag">رطوبة منخفضة</span>
              </div>
              <div class="ledger-col-action">
                <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول، أود حجز خدمة غسيل الكنب والسجاد.')}" target="_blank" rel="noopener noreferrer" class="btn btn-sm btn-outline">حجز عبر واتساب &nwarr;</a>
              </div>
            </div>

            <!-- Row 05 -->
            <div class="specialized-ledger-row">
              <div class="ledger-col-id">القسم 05</div>
              <div class="ledger-col-info">
                <h4 class="ledger-row-title">تنظيف النوافذ والواجهات الزجاجية البانورامية</h4>
                <p class="ledger-row-desc">غسيل بمياه منزوعة الأيونات للزجاج الممتد من الأرضية للسقف، والشرفات الزجاجية، ومجاري النوافذ المنزلقة، لإزالة الضباب والأملاح نهائياً.</p>
              </div>
              <div class="ledger-col-meta">
                <span class="ledger-tag">مياه نقية</span>
                <span class="ledger-tag">بدون خطوط</span>
              </div>
              <div class="ledger-col-action">
                <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول، أود حجز خدمة تنظيف الواجهات والنوافذ.')}" target="_blank" rel="noopener noreferrer" class="btn btn-sm btn-outline">حجز عبر واتساب &nwarr;</a>
              </div>
            </div>

            <!-- Row 06 -->
            <div class="specialized-ledger-row">
              <div class="ledger-col-id">القسم 06</div>
              <div class="ledger-col-info">
                <h4 class="ledger-row-title">تنظيف ما بعد البناء وأعمال التشطيب والترميم</h4>
                <p class="ledger-row-desc">شفط احترافي متعدد المراحل بفلاتر HEPA لإزالة غبار الجبس، ورذاذ الدهانات، والأتربة الدقيقة من العقارات والشركات المجددة حديثاً.</p>
              </div>
              <div class="ledger-col-meta">
                <span class="ledger-tag">فلاتر HEPA</span>
                <span class="ledger-tag">إزالة الأتربة</span>
              </div>
              <div class="ledger-col-action">
                <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول، أود حجز خدمة تنظيف ما بعد البناء والتشطيب.')}" target="_blank" rel="noopener noreferrer" class="btn btn-sm btn-outline">حجز عبر واتساب &nwarr;</a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- OPERATIONAL TIMELINE PROTOCOL (3-PHASE EXECUTION) -->
    <section class="workflow-section" aria-labelledby="sequence-heading">
      <div class="container">
        <div class="section-divider-line" aria-hidden="true"></div>
        <div class="section-head-editorial">
          <span class="editorial-kicker">دقة التنفيذ // بروتوكول التشغيل الثلاثي</span>
          <div class="section-head-row">
            <h2 id="sequence-heading" class="section-title-large">منهجية العمل والتشغيل الميداني</h2>
            <p class="section-head-desc">من تحديد المواصفات عبر المنصة إلى التوقيع النهائي مع المشرف الميداني، يلتزم كل مشروع بمعايير قياسية صارمة تضمن أعلى درجات الإتقان.</p>
          </div>
        </div>

        <div class="timeline-protocol-grid">
          <!-- Phase 01 -->
          <div class="timeline-phase-item">
            <div class="phase-indicator-bar">
              <span class="phase-number-node">01</span>
              <div class="phase-track-line" aria-hidden="true"></div>
            </div>
            <div class="phase-meta-label">المرحلة 01 // التدقيق والمواصفة</div>
            <h3 class="phase-title">التدقيق وتحديد نطاق الأسطح</h3>
            <p class="phase-desc">حدد نوع عقاركم، والمساحة، ونوعية الأسطح الحساسة عبر حاسبة التقدير الإلكترونية أو التنسيق المباشر مع مسؤول العمليات عبر واتساب.</p>
            <ul class="phase-checkpoints">
              <li>&bull; فحص أولي للمواد والأسطح</li>
              <li>&bull; تخصيص الطاقم المتخصص والمعدات</li>
              <li>&bull; تقدير واضح وتكلفة ثابتة وشفافة</li>
            </ul>
          </div>

          <!-- Phase 02 -->
          <div class="timeline-phase-item">
            <div class="phase-indicator-bar">
              <span class="phase-number-node">02</span>
              <div class="phase-track-line" aria-hidden="true"></div>
            </div>
            <div class="phase-meta-label">المرحلة 02 // الانتشار الميداني</div>
            <h3 class="phase-title">انطلاق لوجستي دقيق بالمواعيد</h3>
            <p class="phase-desc">انطلاق فريقنا المعتمد من مركزنا اللوجستي في بر دبي بمركبات الشركة المجهزة بأجهزة HEPA الاحترافية والمحاليل المتوافقة تماماً مع أسطحكم.</p>
            <ul class="phase-checkpoints">
              <li>&bull; فريق متفرغ ومؤهل بزي رسمي موحد</li>
              <li>&bull; التزام صارم بالألياف الملونة حسب المنطقة</li>
              <li>&bull; محاليل محايدة وآمنة غير كاشطة</li>
            </ul>
          </div>

          <!-- Phase 03 -->
          <div class="timeline-phase-item">
            <div class="phase-indicator-bar">
              <span class="phase-number-node">03</span>
              <div class="phase-track-line" aria-hidden="true"></div>
            </div>
            <div class="phase-meta-label">المرحلة 03 // التسليم والاعتماد</div>
            <h3 class="phase-title">المعاينة واعتماد الجودة مع العميل</h3>
            <p class="phase-desc">قبل مغادرة الموقع، يُجري المشرف الميداني جولة تفقدية شاملة معكم غرفة بغرفة للتأكد من مطابقة كافة الأسطح للمعيار الفندقي الفاخر.</p>
            <ul class="phase-checkpoints">
              <li>&bull; قائمة تفقدية غرفة بغرفة</li>
              <li>&bull; استجابة فورية لأي طلب إضافي</li>
              <li>&bull; اعتماد وتسليم رسمي للموقع</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- AREAS WE SERVE: OPERATIONS HUB & EMIRATE COVERAGE -->
    <section class="areas-section" aria-labelledby="areas-heading">
      <div class="container">
        <div class="section-divider-line" aria-hidden="true"></div>
        <div class="section-head-editorial">
          <span class="editorial-kicker">لوجستيات الإمارة // نطاق التغطية</span>
          <div class="section-head-row">
            <h2 id="areas-heading" class="section-title-large">مركز عمليات بر دبي مع انتشار لكافة مناطق دبي</h2>
            <p class="section-head-desc">يقع مكتب إدارة عملياتنا في قلب بر دبي / الكرامة، مما يتيح استجابة سريعة وانطلاقاً منظماً لكافة المجمعات الراقية في دبي.</p>
          </div>
        </div>

        <div class="territory-command-layout">
          <!-- Left: Burdubai Logistics Hub Card -->
          <div class="hub-command-card">
            <div>
              <div class="hub-command-status">
                <span class="live-pulse-dot" style="display: inline-block; width: 8px; height: 8px; background: #10B981; border-radius: 50%;"></span>
                <span>المركز الرئيسي للانطلاق &bull; نشط</span>
              </div>
              <h3 class="hub-command-title">مبنى الهمسة أ، بر دبي</h3>
              <p class="hub-command-address">برج المكاتب، الطابق 3، مكتب 56، بجوار أنصار جاليري، بر دبي / الكرامة، دبي، الإمارات</p>
              <div class="hub-command-coords">
                <span>الإحداثيات:</span>
                <code>25.2474&deg; N, 55.3047&deg; E</code>
              </div>
            </div>
            <div class="hub-command-links">
              <a href="https://maps.google.com/?q=Al+Hamsa+A+Building+Burdubai+Dubai" target="_blank" rel="noopener noreferrer" class="btn btn-outline" style="border-color: rgba(255, 255, 255, 0.3); color: #FFFFFF;">
                <span>الموقع على الخريطة &nwarr;</span>
              </a>
              <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول، أود الاستفسار عن نطاق الانطلاق والخدمة.')}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp">
                <span>تواصل مع العمليات &nwarr;</span>
              </a>
            </div>
          </div>

          <!-- Right: Territory Sectors Matrix -->
          <div class="territory-sectors-grid">
            <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول، أحتاج خدمة تنظيف في داون تاون دبي أو مركز دبي المالي.')}" target="_blank" rel="noopener noreferrer" class="territory-sector-cell">
              <div class="sector-code">قطاع 01 // مالي وتجاري ووسط المدينة</div>
              <div class="sector-name">وسط مدينة دبي (داون تاون) &bull; مركز دبي المالي (DIFC) &bull; الخليج التجاري</div>
              <div class="sector-action">حجز عبر واتساب &nwarr;</div>
            </a>

            <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول، أحتاج خدمة تنظيف في نخلة جميرا أو دبي مارينا.')}" target="_blank" rel="noopener noreferrer" class="territory-sector-cell">
              <div class="sector-code">قطاع 02 // ساحلي وجزر</div>
              <div class="sector-name">نخلة جميرا &bull; دبي مارينا &bull; JBR &bull; بلوواترز</div>
              <div class="sector-action">حجز عبر واتساب &nwarr;</div>
            </a>

            <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول، أحتاج خدمة تنظيف في تلال الإمارات أو دبي هيلز.')}" target="_blank" rel="noopener noreferrer" class="territory-sector-cell">
              <div class="sector-code">قطاع 03 // مجمعات الفلل الراقية</div>
              <div class="sector-name">تلال الإمارات &bull; دبي هيلز استيت &bull; جميرا &bull; أم سقيم</div>
              <div class="sector-action">حجز عبر واتساب &nwarr;</div>
            </a>

            <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول، أحتاج خدمة تنظيف في بر دبي أو الكرامة.')}" target="_blank" rel="noopener noreferrer" class="territory-sector-cell">
              <div class="sector-code">قطاع 04 // مركزي والخور</div>
              <div class="sector-name">بر دبي &bull; الكرامة &bull; خور دبي &bull; ميدان</div>
              <div class="sector-action">حجز عبر واتساب &nwarr;</div>
            </a>

            <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول، أود حجز خدمة تنظيف في دبي.')}" target="_blank" rel="noopener noreferrer" class="territory-sector-cell is-span-all">
              <div class="sector-code">قطاع 05 // تغطية إمارة دبي الشاملة</div>
              <div class="sector-name">المرابع العربية &bull; قرية جميرا الدائرية (JVC) &bull; داماك هيلز &bull; انتشار شامل لكافة مناطق دبي</div>
              <div class="sector-action">الاستفسار عبر واتساب &nwarr;</div>
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- CORPORATE GOVERNANCE & OFFICIAL REGISTER DOSSIER -->
    <section class="section" aria-labelledby="trust-heading" style="background-color: var(--color-surface-subtle); border-bottom: 1px solid var(--color-border); padding-block: var(--space-4xl);">
      <div class="container">
        <div class="section-divider-line" aria-hidden="true"></div>
        <div class="section-head-editorial">
          <span class="editorial-kicker">الحوكمة // الشفافية المؤسسية</span>
          <div class="section-head-row">
            <h2 id="trust-heading" class="section-title-large">بيانات تجارية موثقة ومعتمدة في إمارة دبي</h2>
            <p class="section-head-desc">نعتمد الصدق والمهنية التامة. بدون تقييمات وهمية أو أرقام مصطنعة. ترخيص تجاري قانوني ووجود ميداني حقيقي في بر دبي، الإمارات.</p>
          </div>
        </div>

        <div class="dossier-grid">
          <div class="dossier-card">
            <h3 style="font-family: var(--font-display); font-size: 1.5rem; color: var(--color-ink); margin-bottom: var(--space-xs);">السجل التجاري المعتمد</h3>
            <p style="color: var(--color-slate); font-size: 0.95rem; line-height: 1.6; margin-bottom: var(--space-lg);">شركة بليسفول لخدمات التنظيف ذ.م.م مسجلة ومرخصة تجارياً وتعمل تحت المظلة القانونية لدائرة الاقتصاد والسياحة (DED) بحكومة دبي.</p>

            <div class="dossier-ledger">
              <div class="dossier-cell">
                <span class="dossier-cell-lbl">الكيان القانوني</span>
                <span class="dossier-cell-val">شركة بليسفول لخدمات التنظيف ذ.م.م</span>
              </div>
              <div class="dossier-cell">
                <span class="dossier-cell-lbl">الاسم بالإنجليزية</span>
                <span class="dossier-cell-val" dir="ltr">Blissful Cleaning Services L.L.C</span>
              </div>
              <div class="dossier-cell">
                <span class="dossier-cell-lbl">المقر الرئيسي</span>
                <span class="dossier-cell-val">مبنى الهمسة أ، بر دبي / الكرامة</span>
              </div>
              <div class="dossier-cell">
                <span class="dossier-cell-lbl">أرقام التواصل والعمليات</span>
                <span class="dossier-cell-val" dir="ltr">+971 4 231 2956 &bull; +971 54 736 9321</span>
              </div>
            </div>
          </div>

          <div class="dossier-stamp-showcase">
            <div class="stamp-display-frame">
              <img src="../assets/brand/stamp.png" alt="الختم التجاري الرسمي لشركة بليسفول لخدمات التنظيف ذ.م.م دبي" class="stamp-img-large" width="140" height="140" loading="lazy">
              <div class="stamp-meta">
                <strong>الختم التجاري الرسمي المعتمد</strong>
                <span>مرخص بحكومة دبي &bull; المقر الرئيسي بر دبي</span>
              </div>
            </div>
            <div class="dossier-guarantees">
              <div class="guarantee-item">
                <span class="guarantee-bullet">&bull;</span>
                <div>
                  <strong>فريق تنسيق ثنائي اللغة:</strong>
                  <span>تواصل وتنسيق مباشر باللغتين العربية والإنجليزية لضمان دقة المواعيد وأدق تفاصيل التنفيذ.</span>
                </div>
              </div>
              <div class="guarantee-item">
                <span class="guarantee-bullet">&bull;</span>
                <div>
                  <strong>تركيبات آمنة معتمدة:</strong>
                  <span>منتجات غير كاشطة مخصصة لحماية الرخام الإيطالي، والباركيه، والواجهات الزجاجية المعالجة.</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Quote CTA Band (Solid Obsidian Canvas) -->
    <div class="container" style="padding-block: var(--space-4xl);">
      <aside class="cta-banner" aria-label="حجز خدمة تنظيف">
        <div class="cta-banner-content">
          <h2>ابدأ استشارة العناية بعقاركم في دبي</h2>
          <p>تواصل مع مكتب العمليات في بر دبي للحصول على مواصفة مخصصة وعناية استثنائية بالفلل الفاخرة، والبنتهاوس، ومقرات الشركات في دبي.</p>
        </div>
        <div class="cta-banner-actions">
          <a href="contact.html" class="btn btn-outline" style="border-color: rgba(255, 255, 255, 0.4); color: #FFFFFF;">طلب عرض سعر إلكتروني</a>
          <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن حجز خدمة تنظيف.')}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.007c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86.174.086.275.072.376-.043.101-.116.433-.506.549-.68.116-.173.231-.145.39-.086s1.011.477 1.184.564.289.13.332.202c.043.073.043.419-.101.825z"/></svg>
            <span>واتساب: 9321 736 54 971+</span>
          </a>
        </div>
      </aside>
    </div>
  </main>
{footer_ar()}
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
                <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z"/></svg>
                <span>{feat}</span>
              </li>\n""" for feat in s['features_ar']])

        wa_service_msg = urllib_quote(f"مرحباً بليسفول لخدمات التنظيف، أود الاستفسار وحجز خدمة ({s['title_ar']}).")

        order_attr_text = " style='order: 2;'" if idx % 2 == 1 else ""
        order_attr_media = " style='order: 1;'" if idx % 2 == 1 else ""

        services_detail_markup += f"""        <!-- {idx+1}. {s['title_ar']} -->
        <article id="{s['id']}" class="service-detail-row">
          <div{order_attr_text}>
            <div class="editorial-tag">
              <span>القسم 0{idx+1} // مواصفة معمارية</span>
            </div>
            <h2 style="font-family: var(--font-display); font-size: 2.2rem; color: var(--color-ink); margin-bottom: var(--space-xs);">{s['title_ar']}</h2>
            <p class="lead" style="font-size: 1.05rem; margin-bottom: var(--space-md);">{s['description_ar']}</p>
            <ul class="service-features-list" style="margin-block: var(--space-lg);">
{features_li}
            </ul>
            <div style="display: flex; gap: var(--space-md); flex-wrap: wrap;">
              <a href="https://wa.me/971547369321?text={wa_service_msg}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">
                <span>طلب حجز عبر واتساب</span>
              </a>
              <a href="contact.html#{s['id']}" class="btn btn-outline btn-sm">
                <span>طلب عرض سعر مفصل</span>
              </a>
            </div>
          </div>

          <div{order_attr_media}>
            <div class="service-detail-media">
              <img src="../{s['image'].replace('.webp', '-800.webp')}" alt="{s['alt_ar']}" width="800" height="500" loading="lazy">
            </div>
            <div class="plate-caption">
              <span>لوحة 02.0{idx+1} // مواصفة التشطيب المعماري</span>
              <span>دبي</span>
            </div>
          </div>
        </article>\n"""

    faqs_markup = "".join([f"""        <div>
          <h3 style="font-size: 1.125rem; margin-bottom: var(--space-xs); color: var(--color-ink);">{faq['q']}</h3>
          <p style="color: var(--color-slate); font-size: 0.95rem; line-height: 1.6;">{faq['a']}</p>
        </div>\n""" for faq in faqs])

    body = f"""{head}
{header}
  <main id="main-content" style="padding-top: var(--space-3xl);">
    <section class="container page-header">
      <div class="editorial-meta">
        <span class="live-dot" aria-hidden="true"></span>
        <span>سجل المواصفات المعمارية // 6 أقسام تشغيلية &bull; دبي</span>
      </div>
      <h1 class="page-title">أقسام التنظيف <span class="font-serif">التجاري والسكني</span></h1>
      <p class="lead" style="max-width: 760px; color: var(--color-slate); font-size: 1.125rem; line-height: 1.6;">خدمات هندسية متكاملة مصممة للحفاظ على القيمة المعمارية وجمالية الأسطح الفاخرة للفلل والشقق والمكاتب في دبي.</p>
    </section>

    <!-- Services Breakdown -->
    <div class="container">
      <div style="display: flex; flex-direction: column; gap: var(--space-3xl);">
{services_detail_markup}
      </div>
    </div>

    <!-- INTERACTIVE SCOPE & DURATION ESTIMATOR WORKBENCH -->
    <section class="estimator-section" id="scope-estimator" aria-labelledby="estimator-heading" style="margin-top: var(--space-4xl);">
      <div class="container">
        <div class="section-divider-line" aria-hidden="true"></div>
        <div class="section-head-editorial">
          <span class="editorial-kicker">التقدير الفني // حاسبة النطاق والوقت</span>
          <div class="section-head-row">
            <h2 id="estimator-heading" class="section-title-large">احسب نطاق تنظيف عقاركم والمدة التقديرية</h2>
            <p class="section-head-desc">اختر تصنيف عقاركم وحدد المساحة بالقدم المربع للاطلاع الفوري على حجم الطاقم المتخصص المقترح، والبروتوكول الفني المعتمد، والمدة الزمنية المتوقعة.</p>
          </div>
        </div>

        <div class="estimator-workbench">
          <div>
            <label class="form-label">1. اختر تصنيف العقار</label>
            <div class="estimator-type-selector">
              <button type="button" class="estimator-type-btn is-active" data-property-type="apartment">
                شقة سكنية
              </button>
              <button type="button" class="estimator-type-btn" data-property-type="villa">
                فيلا خاصة / بنتهاوس
              </button>
              <button type="button" class="estimator-type-btn" data-property-type="office">
                مكتب تجاري / شركة
              </button>
              <button type="button" class="estimator-type-btn" data-property-type="handover">
                تسليم واستلام / انتقال
              </button>
            </div>

            <div class="estimator-slider-wrapper">
              <div class="estimator-slider-header">
                <label for="estimator-size-slider" class="form-label" style="margin-bottom: 0;">2. المساحة التقريبية (قدم مربع)</label>
                <span id="estimator-size-display" class="estimator-slider-val">1,200 قدم²</span>
              </div>
              <input type="range" id="estimator-size-slider" class="estimator-range" min="500" max="8000" step="100" value="1200" aria-label="شريط تمرير تحديد مساحة العقار">
            </div>

            <div>
              <label class="form-label">3. البروتوكول الفني المخصص للأسطح</label>
              <p id="estimator-protocol" class="estimator-protocol-preview" style="color: var(--color-slate); margin-bottom: 0;">
                تلميع رخام بمحاليل محايدة، إزالة دهون المطبخ، تعقيم ترويبة الحمام، تنظيف زجاج كامل
              </p>
            </div>
          </div>

          <div class="estimator-results-card">
            <div class="editorial-tag" style="margin-bottom: 0;">
              <span style="color: #60A5FA;">التقدير الميداني الهندسي</span>
            </div>
            <div class="estimator-stat-grid">
              <div>
                <div class="estimator-stat-val" id="estimator-duration">3.5 ساعات تقريباً</div>
                <div class="estimator-stat-lbl">المدة الزمنية المتوقعة</div>
              </div>
              <div>
                <div class="estimator-stat-val" id="estimator-crew">2 فنيين متخصصين</div>
                <div class="estimator-stat-lbl">الطاقم المتخصص المقترح</div>
              </div>
            </div>

            <p style="font-size: 0.8125rem; color: #94A3B8; margin-bottom: 0; line-height: 1.4;">
              يشمل استخدام فلاتر HEPA عالية الكفاءة، ومركبات غير كاشطة، وإشراف ميداني كامل قبل اعتماد التسليم.
            </p>

            <a id="estimator-whatsapp-btn" href="https://wa.me/971547369321" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-lg" style="width: 100%; justify-content: center;">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.007c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86.174.086.275.072.376-.043.101-.116.433-.506.549-.68.116-.173.231-.145.39-.086s1.011.477 1.184.564.289.13.332.202c.043.073.043.419-.101.825z"/></svg>
              <span>تأكيد الموعد عبر واتساب</span>
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- FAQ Section -->
    <section class="section" style="background-color: #FFFFFF; border-top: 1px solid var(--color-border); margin-top: var(--space-4xl);">
      <div class="container" style="max-width: 860px;">
        <div class="editorial-tag">
          <span>الأسئلة الشائعة // الاستفسارات الفنية</span>
        </div>
        <h2 style="font-family: var(--font-display); font-size: 2.2rem; color: var(--color-ink); margin-bottom: var(--space-2xl);">إجابات على استفساراتكم المتكررة</h2>
        <div style="display: flex; flex-direction: column; gap: var(--space-xl);">
{faqs_markup}
        </div>
      </div>
    </section>

    <!-- Bottom CTA Banner -->
    <div class="container" style="padding-block: var(--space-3xl);">
      <aside class="cta-banner" style="background: #0E131F; border: 1px solid rgba(255, 255, 255, 0.12);" aria-label="حجز خدمة تنظيف">
        <div class="editorial-tag" style="margin-bottom: var(--space-xs);">
          <span style="color: #60A5FA;">حجز مباشر // تأكيد فوري</span>
        </div>
        <h2>احجز موعد التنظيف لمساحتكم في دبي</h2>
        <p style="color: #CBD5E1;">فريقنا في بر دبي مستعد للإجابة على كافة متطلباتكم والتنسيق الفوري لمساحتكم.</p>
        <div class="cta-banner-actions">
          <a href="contact.html" class="btn btn-outline" style="border-color: rgba(255, 255, 255, 0.4); color: #FFFFFF;">نموذج طلب السعر</a>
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
  <main id="main-content" style="padding-top: var(--space-3xl);">
    <!-- About Hero -->
    <section class="container page-header">
      <div class="editorial-meta">
        <span class="live-dot" aria-hidden="true"></span>
        <span>الملف المؤسسي // كيان تجاري مرخص &bull; دبي</span>
      </div>
      <h1 class="page-title">عن بليسفول <span class="font-serif">لخدمات التنظيف ذ.م.م</span></h1>
      <p class="lead" style="max-width: 760px; color: var(--color-slate); font-size: 1.125rem; line-height: 1.6;">تقدم بليسفول لخدمات التنظيف ذ.م.م (Blissful Cleaning Services L.L.C) مستويات متفوقة من النظافة الهادئة والمشرقة للفلل والشقق السكنية الفاخرة والمكاتب التنفيذية في إمارة دبي.</p>
    </section>

    <!-- Operational Hub Showcase -->
    <section class="container" style="margin-bottom: var(--space-4xl);">
      <div class="dossier-grid">
        <div>
          <div class="service-detail-media">
            <img src="../assets/images/about-company.webp" alt="مقر وصالة الاستقبال والعمليات لشركة بليسفول لخدمات التنظيف" width="800" height="534" loading="lazy">
          </div>
          <div class="plate-caption">
            <span>لوحة 03.1 // مركز العمليات واللوجستيات</span>
            <span>بر دبي / الكرامة &bull; مبنى الهمسة أ</span>
          </div>
        </div>

        <div class="dossier-card">
          <div class="editorial-tag">
            <span>المواصفة المؤسسية والترخيص // دائرة الاقتصاد بدبي</span>
          </div>
          <h2 style="font-family: var(--font-display); font-size: 2.2rem; color: var(--color-ink); margin-bottom: var(--space-sm);">موقع استراتيجي في قلب بر دبي</h2>
          <p style="color: var(--color-slate); font-size: 0.95rem; line-height: 1.6; margin-bottom: var(--space-md);">يقع مقرنا الرئيسي في مبنى الهمسة أ (برج المكاتب)، الطابق الثالث، مكتب 56، بجوار أنصار جاليري في منطقة بر دبي / الكرامة. يتيح لنا هذا الموقع الاستراتيجي انطلاقاً منظماً وسريعاً لكافة المناطق والأحياء في إمارة دبي.</p>
          <p style="color: var(--color-slate); font-size: 0.95rem; line-height: 1.6; margin-bottom: var(--space-lg);">نعتز بتوفير قنوات اتصال نشطة وشفافة باللغتين العربية والإنجليزية، والالتزام بمواعيد دقيقة وبروتوكولات تنظيف تراعي سلامة الرخام الطبيعي، والمفروشات الفاخرة، والواجهات الزجاجية المعمارية.</p>

          <!-- Company Stamp Presentation -->
          <div style="display: flex; align-items: center; gap: var(--space-lg); padding: var(--space-lg); background-color: var(--color-surface-subtle); border: 1px solid var(--color-border); border-radius: var(--radius-xs);">
            <div class="stamp-container" style="margin: 0; background: none; border: none; padding: 0;">
              <img src="../assets/brand/stamp.png" alt="الختم الرسمي لشركة بليسفول لخدمات التنظيف ذ.م.م" class="stamp-img" width="90" height="90" loading="lazy">
            </div>
            <div>
              <div style="font-family: var(--font-mono); font-size: 0.75rem; letter-spacing: 0.06em; text-transform: uppercase; color: var(--color-primary); margin-bottom: 0.25rem;">سجل المنشأة المعتمد</div>
              <div style="font-weight: 700; color: var(--color-ink); font-size: 1rem; margin-bottom: 0.2rem;">شركة ذات مسؤولية محدودة مرخصة بدبي</div>
              <div style="font-size: 0.8125rem; color: var(--color-slate); line-height: 1.5;">امتثال قانوني وتجاري كامل وفق ضوابط واشتراطات دائرة الاقتصاد والسياحة في حكومة دبي.</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Core Operational Principles -->
    <section class="section" style="background-color: var(--color-surface-subtle); border-top: 1px solid var(--color-border); border-bottom: 1px solid var(--color-border);">
      <div class="container">
        <div class="section-head">
          <div class="section-head-content">
            <div class="editorial-tag">
              <span>ركائز العمل والالتزام // الميثاق التشغيلي</span>
            </div>
            <h2 style="font-family: var(--font-display); font-size: 2.2rem; color: var(--color-ink);">معاييرنا الثابتة في كل زيارة</h2>
            <p style="color: var(--color-slate);">نلتزم بالوضوح والانضباط والجودة الملموسة دون أي مبالغات تسويقية.</p>
          </div>
        </div>

        <div class="trust-facts-grid">
          <div class="trust-fact-card">
            <span class="trust-fact-code">مبدأ 01 // سلامة الخامات</span>
            <h3>مواد آمنة ومعتمدة</h3>
            <p>نستخدم تركيبات منظفة خالية من المواد الكاوية الضارة، مخصصة لحماية الرخام الإيطالي، والأخشاب الطبيعية، والمعادن المصقولة.</p>
          </div>
          <div class="trust-fact-card">
            <span class="trust-fact-code">مبدأ 02 // الانضباط</span>
            <h3>انضباط والتزام بالمواعيد</h3>
            <p>جدولة مرنة تناسب أوقاتكم مع تأكيد مسبق للوصول والانتهاء في الوقت المحدد دون تعطيل لجدول أعمالكم.</p>
          </div>
          <div class="trust-fact-card">
            <span class="trust-fact-code">مبدأ 03 // المهنية</span>
            <h3>فريق محترف وموثوق</h3>
            <p>طاقم مؤهل تم تدريبه على أعلى معايير اللباقة وحفظ الخصوصية والتعامل الاحترافي مع تفاصيل الممتلكات.</p>
          </div>
          <div class="trust-fact-card">
            <span class="trust-fact-code">مبدأ 04 // الجودة الميدانية</span>
            <h3>معاينة مشتركة قبل الانصراف</h3>
            <p>مراجعة دقيقة لكافة الأعمال المنجزة لضمان استيفاء كافة المواصفات المتفق عليها قبل مغادرة الموقع.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Bottom CTA -->
    <div class="container" style="padding-block: var(--space-3xl);">
      <aside class="cta-banner" style="background: #0E131F; border: 1px solid rgba(255, 255, 255, 0.12);" aria-label="تواصل معنا">
        <div class="editorial-tag" style="margin-bottom: var(--space-xs);">
          <span style="color: #60A5FA;">حجز مباشر // تأكيد فوري</span>
        </div>
        <h2>احجز موعد التنظيف لمساحتكم في دبي</h2>
        <p style="color: #CBD5E1;">تفضلوا بالتواصل مع مكتبنا في بر دبي أو مراسلتنا مباشرة عبر واتساب.</p>
        <div class="cta-banner-actions">
          <a href="contact.html" class="btn btn-outline" style="border-color: rgba(255, 255, 255, 0.4); color: #FFFFFF;">تفاصيل الاتصال والموقع</a>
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
        ("../assets/images/hero-living-room-800.webp", "غرفة معيشة مضيئة في دبي بأرضيات رخامية ناصعة", "لوحة 01.1 // تشطيب صالات الاستقبال", "وسط مدينة دبي"),
        ("../assets/images/service-home-800.webp", "مطبخ عصري أنيق بأسطح براقة خالية من الشوائب", "لوحة 01.2 // تلميع رخام المطابخ", "تلال الإمارات"),
        ("../assets/images/service-office-800.webp", "قاعة اجتماعات تنفيذية جاهزة للعمل والاستقبال", "لوحة 01.3 // قاعات ومكاتب تنفيذية", "مركز دبي المالي (DIFC)"),
        ("../assets/images/service-move-out-800.webp", "شقة سكنية فاخرة جاهزة للتسليم والانتقال الفوري", "لوحة 01.4 // جاهزية تسليم العقارات", "دبي مارينا"),
        ("../assets/images/service-sofa-carpet-800.webp", "مفروشات وسجاد بعد الاستخلاص العميق والتنقية", "لوحة 01.5 // استخلاص الأقمشة والسجاد", "نخلة جميرا"),
        ("../assets/images/service-windows-800.webp", "واجهات زجاجية كريستالية تطل على أفق مدينة دبي", "لوحة 01.6 // تنظيف الواجهات الزجاجية", "الخليج التجاري"),
        ("../assets/images/service-post-construction-800.webp", "مساحة بعد إتمام أعمال التنظيف لما بعد البناء", "لوحة 01.7 // إزالة مخلفات البناء الدقيقة", "سيتي ووك"),
        ("../assets/images/about-company-800.webp", "صالة الاستقبال ومركز العمليات في بر دبي", "لوحة 01.8 // مركز العمليات ببر دبي", "مبنى الهمسة أ"),
        ("../assets/images/texture-water-light-800.webp", "تأثيرات انعكاس الضوء والماء على الأسطح النظيفة", "لوحة 01.9 // نقاء انعكاس الضوء والرخام", "بريق الأسطح")
    ]

    gallery_markup = "".join([f"""        <div class="gallery-plate-item gallery-item">
          <div class="gallery-plate-media">
            <img src="{item[0]}" alt="{item[1]}" width="800" height="600" loading="lazy">
          </div>
          <div class="plate-caption">
            <span>{item[2]}</span>
            <span>{item[3]}</span>
          </div>
        </div>\n""" for item in gallery_items])

    body = f"""{head}
{header}
  <main id="main-content" style="padding-top: var(--space-3xl);">
    <section class="container page-header">
      <div class="editorial-meta">
        <span class="live-dot" aria-hidden="true"></span>
        <span>أرشيف التشطيب المعماري // دليل المعايير البصرية &bull; دبي</span>
      </div>
      <h1 class="page-title">معرض معايير <span class="font-serif">وتشطيب المساحات</span></h1>
      <p class="lead" style="max-width: 760px; color: var(--color-slate); font-size: 1.125rem; line-height: 1.6;">نتائج ملموسة تعكس دقة المعايير في الفلل والشقق والمقرات التنفيذية في إمارة دبي.</p>

      <!-- Transparency Note -->
      <div style="padding: var(--space-md) var(--space-lg); background-color: var(--color-surface-subtle); border-right: 3px solid var(--color-primary); border-top: 1px solid var(--color-border); border-left: 1px solid var(--color-border); border-bottom: 1px solid var(--color-border); border-radius: var(--radius-xs); margin-top: var(--space-lg); font-size: 0.8125rem; color: var(--color-slate); line-height: 1.5;">
        <strong style="color: var(--color-ink); font-family: var(--font-mono); font-size: 0.75rem; letter-spacing: 0.05em; text-transform: uppercase;">ملاحظة الشفافية التوثيقية:</strong> توضح هذه اللوحات المصورة المعايير الهندسية وجودة التشطيب التي تلتزم بليسفول لخدمات التنظيف بتقديمها. ويتم توثيق صور المواقع قبل وبعد التنظيف لعملائنا وفق الموافقات الرسمية للمشاريع المستمرة.
      </div>
    </section>

    <!-- Gallery Grid -->
    <section class="container" style="margin-bottom: var(--space-4xl);">
      <div class="gallery-grid">
{gallery_markup}
      </div>
    </section>

    <!-- Bottom CTA -->
    <div class="container" style="padding-block: var(--space-3xl);">
      <aside class="cta-banner" style="background: #0E131F; border: 1px solid rgba(255, 255, 255, 0.12);" aria-label="طلب خدمة">
        <div class="editorial-tag" style="margin-bottom: var(--space-xs);">
          <span style="color: #60A5FA;">حجز مباشر // تأكيد فوري</span>
        </div>
        <h2>احجز موعد التنظيف لمساحتكم في دبي</h2>
        <p style="color: #CBD5E1;">احجز جلسة تنظيف مخصصة أو تواصل مع فريقنا في بر دبي اليوم.</p>
        <div class="cta-banner-actions">
          <a href="contact.html" class="btn btn-outline" style="border-color: rgba(255, 255, 255, 0.4); color: #FFFFFF;">طلب عرض سعر</a>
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
  <main id="main-content" style="padding-top: var(--space-3xl);">
    <section class="container page-header">
      <div class="editorial-meta">
        <span class="live-dot" aria-hidden="true"></span>
        <span>مكتب العمليات واللوجستيات // بر دبي &bull; 25.2474&deg; N, 55.3047&deg; E</span>
      </div>
      <h1 class="page-title">طلب تقدير مجاني <span class="font-serif">وتواصل مباشر</span></h1>
      <p class="lead" style="max-width: 760px; color: var(--color-slate); font-size: 1.125rem; line-height: 1.6;">حدد تفاصيل المساحة المطلوبة لإنشاء رسالة استفسار مسبقة الإعداد عبر واتساب، أو تفضل بالاتصال بمقرنا الرئيسي مباشرة.</p>
    </section>

    <section class="container" style="margin-bottom: var(--space-4xl);">
      <div class="contact-layout">
        <!-- Direct Contacts & Office Map Link -->
        <div>
          <div class="contact-info-card" style="margin-bottom: var(--space-xl);">
            <div class="editorial-tag">
              <span>الملف المكتبي واللوجستي // بر دبي والكرامة</span>
            </div>
            <h2 style="font-family: var(--font-display); font-size: 2rem; color: var(--color-ink); margin-bottom: var(--space-lg);">بيانات المقر الرئيسي</h2>
            
            <div style="display: flex; flex-direction: column; gap: var(--space-lg);">
              <div class="footer-contact-item" style="color: var(--color-ink);">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="var(--color-primary)" stroke-width="2" style="flex-shrink: 0;" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
                <div style="font-size: 0.9375rem; line-height: 1.5;">
                  <strong style="font-family: var(--font-mono); font-size: 0.75rem; letter-spacing: 0.06em; text-transform: uppercase; color: var(--color-slate); display: block; margin-bottom: 0.2rem;">العنوان الفعلي والإحداثيات:</strong>
                  مبنى الهمسة أ (برج المكاتب)، الطابق الثالث، مكتب 56<br>
                  بجوار أنصار جاليري، بر دبي / الكرامة<br>
                  دبي، الإمارات العربية المتحدة
                </div>
              </div>

              <!-- Clickable Google Maps Link -->
              <div style="padding-right: 1.75rem;">
                <a href="https://maps.google.com/?q=Al+Hamsa+A+Building+Burdubai+Dubai+UAE" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
                  <span>عرض الموقع على خرائط جوجل &larr;</span>
                </a>
              </div>

              <div class="footer-contact-item" style="color: var(--color-ink);">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="var(--color-primary)" stroke-width="2" style="flex-shrink: 0;" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 1.72 12.84 12.84 0 0 0 0.7 2.81 2 2 0 0 1 -0.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11 -0.45 12.84 12.84 0 0 0 2.81 0.7A2 2 0 0 1 22 16.92z"/></svg>
                <div style="font-size: 0.9375rem; line-height: 1.5;">
                  <strong style="font-family: var(--font-mono); font-size: 0.75rem; letter-spacing: 0.06em; text-transform: uppercase; color: var(--color-slate); display: block; margin-bottom: 0.2rem;">أرقام الهاتف المباشرة:</strong>
                  <a href="tel:+97142312956" style="color: var(--color-ink); font-family: var(--font-mono); font-weight: 600;" dir="ltr">+971 4 231 2956</a> <span style="font-size: 0.8125rem; color: var(--color-slate);">(الهاتف المكتبي)</span><br>
                  <a href="tel:+971547369321" style="color: var(--color-ink); font-family: var(--font-mono); font-weight: 600;" dir="ltr">+971 54 736 9321</a> <span style="font-size: 0.8125rem; color: var(--color-slate);">(هاتف متحرك وواتساب)</span>
                </div>
              </div>

              <div class="footer-contact-item" style="color: var(--color-ink);">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="var(--color-primary)" stroke-width="2" style="flex-shrink: 0;" aria-hidden="true"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
                <div style="font-size: 0.9375rem; line-height: 1.5;">
                  <strong style="font-family: var(--font-mono); font-size: 0.75rem; letter-spacing: 0.06em; text-transform: uppercase; color: var(--color-slate); display: block; margin-bottom: 0.2rem;">البريد الإلكتروني للعمليات:</strong>
                  <a href="mailto:info.blissfulcleaningsrv@gmail.com" style="color: var(--color-ink); font-family: var(--font-mono); font-weight: 600;">info.blissfulcleaningsrv@gmail.com</a>
                </div>
              </div>
            </div>
          </div>

          <!-- Official Stamp Placement -->
          <div class="stamp-container" style="background-color: var(--color-surface-subtle); border: 1px solid var(--color-border); border-radius: var(--radius-xs); padding: var(--space-lg); display: flex; align-items: center; gap: var(--space-md); margin-top: 0;">
            <img src="../assets/brand/stamp.png" alt="ختم شركة بليسفول لخدمات التنظيف ذ.م.م" class="stamp-img" width="84" height="84" loading="lazy">
            <div>
              <div style="font-family: var(--font-mono); font-size: 0.6875rem; letter-spacing: 0.06em; text-transform: uppercase; color: var(--color-primary); margin-bottom: 0.2rem;">الاعتماد التجاري</div>
              <div style="font-weight: 700; color: var(--color-ink); font-size: 0.9375rem;">شركة ذات مسؤولية محدودة مرخصة بدبي</div>
              <div style="font-size: 0.8125rem; color: var(--color-slate);">كيان تجاري مرخص ومسجل في إمارة دبي، دولة الإمارات.</div>
            </div>
          </div>
        </div>

        <!-- Quote Form -->
        <div class="quote-card">
          <div class="editorial-tag">
            <span>المواصفة الإلكترونية // توجيه مباشر</span>
          </div>
          <h2 style="font-family: var(--font-display); font-size: 2rem; color: var(--color-ink); margin-bottom: var(--space-xs);">إرسال طلب تقدير</h2>
          <p style="font-size: 0.9375rem; color: var(--color-slate); margin-bottom: var(--space-xl); line-height: 1.5;">حدد تفاصيل الخدمة؛ الضغط على الإرسال يفتح محادثة واتساب مع رسالة جاهزة تتضمن كافة البيانات.</p>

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

            <div class="form-row">
              <div class="form-group">
                <label for="client-name-ar" class="form-label">الاسم الكريم *</label>
                <input type="text" id="client-name-ar" name="name" class="form-control" placeholder="الاسم الكامل أو اسم المنشأة" required>
              </div>
              <div class="form-group">
                <label for="client-phone-ar" class="form-label">رقم الهاتف / الواتساب *</label>
                <input type="tel" id="client-phone-ar" name="phone" class="form-control" placeholder="+971 50 000 0000" required>
              </div>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label for="client-area-ar" class="form-label">المنطقة أو الحي في دبي *</label>
                <input type="text" id="client-area-ar" name="area" class="form-control" placeholder="مثال: وسط مدينة دبي، بر دبي، دبي مارينا" required>
              </div>
              <div class="form-group">
                <label for="client-date-ar" class="form-label">الموعد المفضل</label>
                <input type="date" id="client-date-ar" name="date" class="form-control">
              </div>
            </div>

            <div class="form-group">
              <label for="client-notes-ar" class="form-label">تفاصيل العقار أو ملاحظات خاصة</label>
              <textarea id="client-notes-ar" name="notes" rows="3" class="form-control" placeholder="مثال: شقة غرفتين وصالة مع زجاج الشرفة، وأرضيات رخام..."></textarea>
            </div>

            <button type="submit" class="btn btn-primary btn-md" style="width: 100%; justify-content: center;">
              <span>إرسال الطلب عبر واتساب</span>
            </button>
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
      <div class="editorial-meta" style="justify-content: center; margin-bottom: var(--space-sm);">
        <span class="live-dot" aria-hidden="true"></span>
        <span>رمز الخطأ // المسار غير متوفر &bull; مركز عمليات بر دبي</span>
      </div>
      <h1 style="font-family: var(--font-display); font-size: clamp(4rem, 8vw, 7rem); font-weight: 400; line-height: 1; margin-bottom: var(--space-xs); color: var(--color-ink);">404</h1>
      <h2 style="font-family: var(--font-display); font-size: 2rem; margin-bottom: var(--space-xs); color: var(--color-primary);"><span class="font-serif">الصفحة غير موجودة في السجل</span></h2>
      <p style="color: var(--color-slate); font-size: 1rem; max-width: 48ch; margin-inline: auto; margin-bottom: var(--space-2xl); line-height: 1.6;">لم نتمكن من العثور على الصفحة المطلوبة، ربما تم تغيير مسارها أو نقلها. يمكنك العودة إلى الصفحة الرئيسية أو التواصل معنا مباشرة.</p>
      
      <div style="display: flex; gap: var(--space-md); justify-content: center; flex-wrap: wrap;">
        <a href="index.html" class="btn btn-primary btn-md">العودة للرئيسية</a>
        <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، لدي استفسار.')}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-md">مراسلة عبر واتساب</a>
      </div>
    </div>
  </main>

  <footer class="site-footer" style="padding-block: var(--space-xl);">
    <div class="container text-center" style="text-align: center; color: #CBD5E1; font-size: 0.85rem;">
      &copy; 2026 بليسفول لخدمات التنظيف ذ.م.م. مبنى الهمسة أ، بر دبي / الكرامة، دبي، الإمارات العربية المتحدة.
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
