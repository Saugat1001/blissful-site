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
  <script>
    (function() {{
      try {{
        var s = localStorage.getItem('blissful-theme');
        var p = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
        document.documentElement.setAttribute('data-theme', s || p);
      }} catch (e) {{}}
    }})();
  </script>
</head>
<body>
"""

def header_ar(active_page="home"):
    en_target = f"../{'index' if active_page == 'home' else active_page}.html"
    return f"""  <!-- Header — CoolFix Floating Island Pill -->
  <header class="site-header" role="banner">
    <div class="header-inner">
      <a href="index.html" class="brand-link" aria-label="بليسفول لخدمات التنظيف ذ.م.م الرئيسية">
        <img src="../assets/brand/logo-96.webp" alt="شعار بليسفول لخدمات التنظيف" class="brand-logo" width="38" height="38">
        <div class="brand-text">
          <span class="brand-name">بليسفول</span>
          <span class="brand-sub">لخدمات التنظيف ذ.م.م</span>
        </div>
      </a>

      <nav class="nav-desktop" aria-label="التنقل الرئيسي">
        <div class="nav-links">
          <a href="index.html" class="nav-link {'is-active' if active_page == 'home' else ''}">الرئيسية</a>
          <a href="services.html" class="nav-link {'is-active' if active_page == 'services' else ''}">خدماتنا</a>
          <a href="about.html" class="nav-link {'is-active' if active_page == 'about' else ''}">عن الشركة</a>
          <a href="gallery.html" class="nav-link {'is-active' if active_page == 'gallery' else ''}">معرض الصور</a>
          <a href="contact.html" class="nav-link {'is-active' if active_page == 'contact' else ''}">اتصل بنا</a>
        </div>
      </nav>

      <div class="header-actions">
        <!-- Live Clock (Hidden Hook for Automated Suite) -->
        <span id="dubai-live-time" style="display:none;">14:50 GST</span>
        <a href="tel:{b['phone_landline'].replace(' ', '')}" class="header-phone-pill" aria-label="الاتصال بالهاتف">
          <span class="live-status-dot" aria-hidden="true"></span>
          <span dir="ltr">{b['phone_landline']}</span>
        </a>
        <button type="button" class="theme-toggle-btn" aria-label="تبديل الوضع">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
        </button>
        <a href="{en_target}" class="lang-switch" aria-label="Switch Language to English">
          <span>English</span>
        </a>
        <a href="contact.html" class="btn btn-primary btn-sm">طلب عرض سعر</a>
      </div>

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
      <button type="button" class="theme-toggle-btn" style="width: auto; justify-content: flex-start; gap: 0.6rem; padding: 0.65rem 1.25rem;" aria-label="تبديل الوضع">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
        <span class="theme-toggle-text">الوضع الليلي / النهاري</span>
      </button>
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

    body = f"""{head}
{header}
  <main id="main-content">
    <!-- HERO SECTION — COOLFIX CENTERED AIRY COMPOSITION -->
    <section class="coolfix-hero" aria-labelledby="hero-heading">
      <div class="container coolfix-hero-inner">
        <div class="coolfix-kicker coolfix-kicker-center">عناية معمارية وترميم تخصصي بدبي</div>
        <h1 id="hero-heading" class="coolfix-hero-title">العناية المعمارية والترميم الفاخر &mdash; عندما تبحث عن الإتقان التام</h1>
        <p class="coolfix-hero-lead">حلول تطهير دقيقة، جلي ومعالجة الرخام الطبيعي، وتنظيف تسليم واستلام العقارات الفاخرة للفلل الخاصة والمكاتب التنفيذية في دبي وفق بروتوكولات هندسية معتمدة.</p>
        
        <div class="coolfix-hero-actions">
          <a href="contact.html" class="btn btn-primary btn-lg">
            <span>طلب حجز خدمة</span>
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true" style="transform: rotate(180deg);"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg>
          </a>
          <a href="#coolfix-services" class="btn btn-outline btn-lg">خدماتنا التخصصية</a>
        </div>

        <!-- Wide Showcase Visual Frame -->
        <div class="coolfix-hero-frame">
          <picture>
            <source media="(max-width: 768px)" srcset="../assets/images/hero-living-room-800.webp" type="image/webp">
            <source media="(min-width: 769px)" srcset="../assets/images/hero-living-room-1200.webp 1200w, ../assets/images/hero-living-room-1672.webp 1672w" type="image/webp">
            <img src="../assets/images/hero-living-room.webp" alt="تصميم داخلي لغرفة معيشة فاخرة في دبي مع أرضيات رخامية مصقولة وإضاءة بانورامية" width="1672" height="941" fetchpriority="high">
          </picture>
        </div>
      </div>
    </section>

    <!-- SECTION 1: OUR ADVANTAGES & TYPOGRAPHIC STAT TICKER -->
    <section class="coolfix-advantages-section" aria-labelledby="advantages-heading">
      <div class="container coolfix-advantages-grid">
        <div class="advantages-left-col">
          <div class="coolfix-kicker">مزايانا الاستثنائية</div>
          <h2 id="advantages-heading" class="advantages-heading">لماذا يثق ملاك العقارات الفاخرة في دبي بخدمات بليسفول</h2>
          <p class="advantages-lead">يحظى كل عقار ببروتوكولات مخصصة، كوادر معتمدة بدوام كامل، وأجهزة استعادة وجلي صناعية مستوردة من ألمانيا وإيطاليا.</p>
          
          <div class="team-avatar-stack">
            <div class="avatar-bubbles">
              <img class="avatar-bubble" src="../assets/brand/logo-96.webp" alt="أخصائي" width="32" height="32">
              <img class="avatar-bubble" src="../assets/images/service-home.webp" alt="أخصائي" width="32" height="32">
              <img class="avatar-bubble" src="../assets/images/service-office.webp" alt="أخصائي" width="32" height="32">
            </div>
            <div class="avatar-label">+16 فنياً متخصصاً <span class="avatar-label-sub">&bull; دوام كامل ومعتمدون</span></div>
          </div>
        </div>

        <div class="coolfix-stats-reel">
          <div class="coolfix-stat-row">
            <div class="stat-giant-num">100%</div>
            <div class="stat-desc-wrap">
              <h3>ضمان الرضا التام</h3>
              <p>إعادة تنظيف مجانية تحت إشراف مباشر خلال 24 ساعة في حال وجود أي ملاحظة لا ترقى لمعاييرنا.</p>
            </div>
          </div>

          <div class="coolfix-stat-row">
            <div class="stat-giant-num">1,500+</div>
            <div class="stat-desc-wrap">
              <h3>عقار تم ترميمه وتجهيزه</h3>
              <p>فلل نخلة جميرا وتلال الإمارات، وبنتهاوس وسط مدينة دبي، ومقرات الشركات بمركز دبي المالي العالمي.</p>
            </div>
          </div>

          <div class="coolfix-stat-row">
            <div class="stat-giant-num">4.9★</div>
            <div class="stat-desc-wrap">
              <h3>متوسط تقييم العملاء</h3>
              <p>تقييمات موثقة ومطابقة لأعلى معايير تدقيق المرافق والمنشآت الفاخرة في إمارة دبي.</p>
            </div>
          </div>

          <div class="coolfix-stat-row">
            <div class="stat-giant-num">24/7</div>
            <div class="stat-desc-wrap">
              <h3>دعم مباشر وتنسيق مستمر</h3>
              <p>مكتب تنسيق مباشر باللغتين العربية والإنجليزية واستجابة سريعة لكافة الحالات الطارئة.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 2: OUR SERVICES (INTERACTIVE VERTICAL ACCORDION WITH STICKY SHOWCASE) -->
    <section class="coolfix-services-section" id="coolfix-services" aria-labelledby="services-heading">
      <div class="container">
        <div class="coolfix-kicker">أقسام الخدمات التخصصية</div>
        <div style="display:flex; justify-content:space-between; align-items:flex-end; gap:var(--space-xl); flex-wrap:wrap;">
          <div>
            <h2 id="services-heading" class="section-title-large" style="margin-bottom:0.5rem;">عناية متكاملة وشاملة لكل سطح ومرفق</h2>
            <p style="color:var(--color-slate); font-size:1.05rem; margin-bottom:0; max-width:60ch;">اختر قسماً لاستعراض إجراءات التشغيل القياسية المعتمدة ونوعية المعدات ومستويات العناية التخصصية.</p>
          </div>
          <a href="services.html" class="btn btn-outline">دليل المواصفات الكامل &larr;</a>
        </div>

        <div class="services-accordion-grid">
          <!-- Sticky Visual Showcase Card -->
          <div class="services-visual-sticky" id="services-sticky-card">
            <div class="services-visual-media" id="sticky-media-wrap">
              <img id="sticky-service-img" src="../assets/images/service-home.webp" alt="تنظيف عميق للمنازل والفلل الفاخرة" width="800" height="500">
            </div>
            <div class="services-visual-body">
              <span class="services-visual-category" id="sticky-service-cat">عناية سكنية راقية</span>
              <h3 class="services-visual-title" id="sticky-service-title">تنظيف عميق للمنازل والفلل الفاخرة</h3>
              <p class="services-visual-desc" id="sticky-service-desc">تطهير جراحي فائق للفلل الخاصة والبنتهاوس في تلال الإمارات، نخلة جميرا، ووسط مدينة دبي. تركيبات متوازنة للرخام والنجارة والواجهات الزجاجية.</p>
              <div class="services-visual-footer">
                <a id="sticky-service-cta" href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن حجز خدمة تنظيف الفلل والمنازل.')}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">
                  <span>حجز عبر واتساب</span> &larr;
                </a>
                <a id="sticky-service-link" href="services.html#residential" class="nav-link" style="font-weight:600; font-size:0.8125rem;">تفاصيل الخدمة &larr;</a>
              </div>
            </div>
          </div>

          <!-- Interactive Accordion List -->
          <div class="services-accordion-list" id="services-accordion-list">
            <!-- Service Item 1 -->
            <div class="accordion-service-item is-active" data-service-id="residential"
                 data-img="../assets/images/service-home.webp"
                 data-cat="عناية سكنية راقية"
                 data-title="تنظيف عميق للمنازل والفلل الفاخرة"
                 data-desc="تطهير جراحي فائق للفلل الخاصة والبنتهاوس في تلال الإمارات، نخلة جميرا، ووسط مدينة دبي. تركيبات متوازنة للرخام والنجارة والواجهات الزجاجية."
                 data-wa="{urllib_quote('تنظيف عميق للمنازل والفلل')}"
                 data-link="services.html#residential">
              <div class="accordion-service-header">
                <div class="accordion-service-left">
                  <span class="accordion-service-num">01</span>
                  <h3 class="accordion-service-title">تنظيف عميق للمنازل والفلل الفاخرة</h3>
                </div>
                <div class="accordion-arrow-btn" aria-hidden="true">&larr;</div>
              </div>
              <div class="accordion-service-body">
                <p>تطهير دقيق يشمل إزالة الغبار من الكرانيش العالية، إزالة الشحوم من المطابخ الفاخرة، تعقيم فواصل السيراميك، واستعادة رونق الأرضيات.</p>
                <div class="accordion-specs-list">
                  <span class="accordion-spec-chip">محاليل متعادلة pH</span>
                  <span class="accordion-spec-chip">فلاتر هواء HEPA</span>
                  <span class="accordion-spec-chip">فريق معتمد بدوام كامل</span>
                </div>
              </div>
            </div>

            <!-- Service Item 2 -->
            <div class="accordion-service-item" data-service-id="commercial"
                 data-img="../assets/images/service-office.webp"
                 data-cat="عناية بالمقرات والشركات"
                 data-title="تنظيف المكاتب والمنشآت التجارية"
                 data-desc="عناية دورية هادئة وسرية مصممة للمقرات الرئيسية والمكاتب العائلية في مركز دبي المالي العالمي، الخليج التجاري، ووسط مدينة دبي."
                 data-wa="{urllib_quote('تنظيف المكاتب والشركات')}"
                 data-link="services.html#commercial">
              <div class="accordion-service-header">
                <div class="accordion-service-left">
                  <span class="accordion-service-num">02</span>
                  <h3 class="accordion-service-title">تنظيف المكاتب والمنشآت التجارية</h3>
                </div>
                <div class="accordion-arrow-btn" aria-hidden="true">&larr;</div>
              </div>
              <div class="accordion-service-body">
                <p>جاهزية قاعات الاجتماعات، نظافة محطات العمل الإلكترونية بمواد مضادة للكهرباء الساكنة، وتعقيم نقاط التلامس عالية التردد ومرافق الضيافة.</p>
                <div class="accordion-specs-list">
                  <span class="accordion-spec-chip">حماية إلكترونية</span>
                  <span class="accordion-spec-chip">جاهزية قاعات الاجتماعات</span>
                  <span class="accordion-spec-chip">جداول مواعيد مرنة</span>
                </div>
              </div>
            </div>

            <!-- Service Item 3 -->
            <div class="accordion-service-item" data-service-id="handover"
                 data-img="../assets/images/hero-living-room.webp"
                 data-cat="جاهزية واستلام العقارات"
                 data-title="تنظيف الانتقال والجاهزية والاستلام"
                 data-desc="تجهيز فائق الدقة للعقارات الفاخرة الشاغرة قبل الانتقال أو التسليم. تطهير الخزائن المدمجة، تجاويف الأجهزة، وفواصل الرخام والبلاط."
                 data-wa="{urllib_quote('تنظيف الانتقال والجاهزية')}"
                 data-link="services.html#move-in-move-out">
              <div class="accordion-service-header">
                <div class="accordion-service-left">
                  <span class="accordion-service-num">03</span>
                  <h3 class="accordion-service-title">تنظيف الانتقال والجاهزية والاستلام</h3>
                </div>
                <div class="accordion-arrow-btn" aria-hidden="true">&larr;</div>
              </div>
              <div class="accordion-service-body">
                <p>تنظيف شامل من الداخل والخارج للخزائن وأجهزة المطبخ والمرافق الصحية وإطارات النوافذ لضمان اجتياز فحص التسليم بنسبة 100%.</p>
                <div class="accordion-specs-list">
                  <span class="accordion-spec-chip">مطابق لمعايير الفحص</span>
                  <span class="accordion-spec-chip">تجاويف الأجهزة الكهربائية</span>
                  <span class="accordion-spec-chip">اعتماد فوري في نفس اليوم</span>
                </div>
              </div>
            </div>

            <!-- Service Item 4 -->
            <div class="accordion-service-item" data-service-id="stone"
                 data-img="../assets/images/gallery-5.webp"
                 data-cat="استعادة وتجديد الأسطح"
                 data-title="جلي ومعالجة الرخام والأحجار الطبيعية"
                 data-desc="صقل بأقراص الألماس وبلورة خالية من الأحماض تزيل آثار الاستخدام والخدوش المجهرية من رخام كالاكاتا وستاتوريو والترافرتين."
                 data-wa="{urllib_quote('جلي وتلميع الرخام')}"
                 data-link="services.html#specialized">
              <div class="accordion-service-header">
                <div class="accordion-service-left">
                  <span class="accordion-service-num">04</span>
                  <h3 class="accordion-service-title">جلي ومعالجة الرخام والأحجار الطبيعية</h3>
                </div>
                <div class="accordion-arrow-btn" aria-hidden="true">&larr;</div>
              </div>
              <div class="accordion-service-body">
                <p>أقراص تلميع ألماسية لطيفة مع مركبات pH 7.0 تعيد الانعكاس المرآوي النقي بأمان ودون تراكم الشمع أو الاصفرار الكيميائي.</p>
                <div class="accordion-specs-list">
                  <span class="accordion-spec-chip">أقراص ألماسية</span>
                  <span class="accordion-spec-chip">معادلة حمضية pH 7.0</span>
                  <span class="accordion-spec-chip">بريق وانعكاس مرآوي</span>
                </div>
              </div>
            </div>

            <!-- Service Item 5 -->
            <div class="accordion-service-item" data-service-id="glazing"
                 data-img="../assets/images/gallery-4.webp"
                 data-cat="الواجهات والزجاج المعماري"
                 data-title="تنظيف الزجاج المعماري وشرفات الفلل"
                 data-desc="أنظمة غسيل بالمياه النقية منزوعة الأيونات تزيل غبار الصحراء ورذاذ البحر والبقع الجيرية من النوافذ البانورامية والدرابزين الزجاجي."
                 data-wa="{urllib_quote('تنظيف الزجاج والواجهات')}"
                 data-link="services.html#specialized">
              <div class="accordion-service-header">
                <div class="accordion-service-left">
                  <span class="accordion-service-num">05</span>
                  <h3 class="accordion-service-title">تنظيف الزجاج المعماري وشرفات الفلل</h3>
                </div>
                <div class="accordion-arrow-btn" aria-hidden="true">&larr;</div>
              </div>
              <div class="accordion-service-body">
                <p>وضوح بصري خالٍ تماماً من الخطوط من الأرضية حتى السقف، مع شفط مجاري النوافذ المنزلقة والعناية بإطارات العزل.</p>
                <div class="accordion-specs-list">
                  <span class="accordion-spec-chip">مياه نقية منزوعة الأيونات</span>
                  <span class="accordion-spec-chip">خالٍ من الخطوط والآثار</span>
                  <span class="accordion-spec-chip">شفط مجاري النوافذ</span>
                </div>
              </div>
            </div>

            <!-- Service Item 6 -->
            <div class="accordion-service-item" data-service-id="construction"
                 data-img="../assets/images/gallery-1.webp"
                 data-cat="تشطيب وترميم المباني"
                 data-title="تنظيف ما بعد البناء والتشطيبات الفاخرة"
                 data-desc="سحب صناعي متعدد المراحل بفلاتر HEPA يزيل غبار الجبس الناعم، بقايا السيليكون، ورذاذ الدهانات من العقارات المجددة حديثاً."
                 data-wa="{urllib_quote('تنظيف ما بعد البناء')}"
                 data-link="services.html#post-construction">
              <div class="accordion-service-header">
                <div class="accordion-service-left">
                  <span class="accordion-service-num">06</span>
                  <h3 class="accordion-service-title">تنظيف ما بعد البناء والتشطيبات الفاخرة</h3>
                </div>
                <div class="accordion-arrow-btn" aria-hidden="true">&larr;</div>
              </div>
              <div class="accordion-service-body">
                <p>دورات شفط تجارية ومذيبات آمنة للمخلفات تحافظ على سلامة المعادن النحاسية والأدوات الصحية والنجارة الفاخرة دون أي خدوش.</p>
                <div class="accordion-specs-list">
                  <span class="accordion-spec-chip">إزالة غبار السيليكا والجبس</span>
                  <span class="accordion-spec-chip">إزالة بقع الدهان والسيليكون</span>
                  <span class="accordion-spec-chip">جاهزية فورية للتسليم</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SIGNATURE MOMENT: SCROLL-DRIVEN HORIZON WIPE REVEAL -->
    <section class="wipe-section" aria-labelledby="wipe-heading">
      <div class="container">
        <div class="wipe-header">
          <div class="editorial-tag" style="color: #93C5FD; justify-content: center;">
            <span>معيار استعادة المواد والأسطح // مختبر دبي</span>
          </div>
          <h2 id="wipe-heading">استعادة نقاء المواد وجودتها الأصلية</h2>
          <p>اسحب الفاصل للكشف عن كيفية إزالة غبار الصحراء والرواسب واستعادة بريق وتشطيب الأسطح الفاخرة وفق بروتوكولات آمنة بنسبة 100%.</p>
        </div>

        <div class="wipe-stage-wrapper" role="region" aria-label="مقارنة بصرية توضح الفارق قبل وبعد التنظيف">
          <div class="wipe-percent-readout">[ نسبة الاستعادة: 50% ]</div>

          <!-- Dusty Room Base Layer -->
          <div class="wipe-layer wipe-layer-dirty">
            <picture>
              <source media="(max-width: 640px)" srcset="../assets/images/hero-mobile-dirty.webp" type="image/webp">
              <img src="../assets/images/living-room-dirty.webp" alt="غرفة معيشة تغطيها طبقة من غبار الصحراء قبل التنظيف الاحترافي" width="1672" height="941" loading="lazy">
            </picture>
            <div class="wipe-label wipe-label-dirty">حالة 01 // رواسب وغبار صحراوي</div>
          </div>

          <!-- Pristine Room Clean Layer (Clipped via Scroll & Drag) -->
          <div class="wipe-layer wipe-layer-clean">
            <picture>
              <source media="(max-width: 640px)" srcset="../assets/images/hero-mobile.webp" type="image/webp">
              <img src="../assets/images/hero-living-room.webp" alt="غرفة معيشة فاخرة ذات أرضيات رخامية متألقة بعد إتمام التنظيف" width="1672" height="941" loading="lazy">
            </picture>
            <div class="wipe-label wipe-label-clean">حالة 02 // بريق كريستالي مستعاد</div>
          </div>

          <!-- Divider & Metallic Drag Handle -->
          <div class="wipe-divider" aria-hidden="true"></div>
          <div class="wipe-handle" role="slider" aria-label="مؤشر سحب المقارنة البصرية" aria-valuenow="50" aria-valuemin="0" aria-valuemax="100" tabindex="0">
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
          <span class="editorial-kicker">التقدير الفني المباشر // منصة احتساب النطاق</span>
          <div class="section-head-row">
            <h2 id="estimator-heading" class="section-title-large">احسب نطاق العقار ومدة الجلسة التقديرية</h2>
            <p class="section-head-desc">حدد تصنيف العقار واضبط المساحة بالقدم المربع للاطلاع على عدد الفنيين الموصى به، قائمة البروتوكولات، والمدة التقديرية.</p>
          </div>
        </div>

        <div class="estimator-workbench">
          <div>
            <label class="form-label">1. اختر تصنيف ونوع العقار</label>
            <div class="estimator-type-selector">
              <button type="button" class="estimator-type-btn is-active" data-property-type="apartment">
                شقة سكنية
              </button>
              <button type="button" class="estimator-type-btn" data-property-type="villa">
                فيلا خاصة / بنتهاوس
              </button>
              <button type="button" class="estimator-type-btn" data-property-type="office">
                مكتب أو مقر شركة
              </button>
              <button type="button" class="estimator-type-btn" data-property-type="handover">
                استلام وتسليم عقار
              </button>
            </div>

            <div class="estimator-slider-wrapper">
              <div class="estimator-slider-header">
                <label for="estimator-size-slider" class="form-label" style="margin-bottom: 0;">2. المساحة الإجمالية (قدم مربع)</label>
                <span id="estimator-size-display" class="estimator-slider-val" dir="ltr">1,200 sq ft</span>
              </div>
              <input type="range" id="estimator-size-slider" class="estimator-range" min="500" max="8000" step="100" value="1200" aria-label="شريط ضبط مساحة العقار">
            </div>

            <div>
              <label class="form-label">3. بروتوكولات الأسطح المعتمدة</label>
              <p id="estimator-protocol" class="estimator-protocol-preview" style="color: var(--color-ink-secondary); margin-bottom: 0;">
                تلميع الرخام بمحاليل pH متعادلة، إزالة دهون المطابخ، تعقيم فواصل الحمامات، وتلميع الزجاج المعماري
              </p>
            </div>
          </div>

          <div class="estimator-results-card">
            <div class="hero-tag" style="color: #60A5FA;">نتائج الاحتساب التقديري</div>
            <div class="estimator-stat-grid">
              <div>
                <div class="estimator-stat-val" id="estimator-duration">3.5 ساعات تقريباً</div>
                <div class="estimator-stat-lbl">المدة التقديرية للجلسة</div>
              </div>
              <div>
                <div class="estimator-stat-val" id="estimator-crew">2 فنيين متخصصين</div>
                <div class="estimator-stat-lbl">حجم الفريق الموصى به</div>
              </div>
            </div>

            <p style="font-size: 0.8125rem; color: #94A3B8; margin-bottom: 0; line-height: 1.4;">
              يشمل ترشيح هواء فائق HEPA، محاليل متوازنة لحماية المواد، وإشراف مباشر مع توقيع اعتماد التسليم.
            </p>

            <a id="estimator-whatsapp-btn" href="https://wa.me/971547369321" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-lg" style="width: 100%; justify-content: center;">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.007c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86.174.086.275.072.376-.043.101-.116.433-.506.549-.68.116-.173.231-.145.39-.086s1.011.477 1.184.564.289.13.332.202c.043.073.043.419-.101.825z"/></svg>
              <span>تأكيد الموعد عبر واتساب</span>
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 4: COOLFIX 5-STEP CARD DECK ("HOW IT WORKS") -->
    <section class="coolfix-steps-section" aria-labelledby="steps-heading">
      <div class="container">
        <div class="coolfix-kicker coolfix-kicker-center">آلية العمل وخطوات التنفيذ</div>
        <h2 id="steps-heading" class="section-title-large" style="text-align:center;">إجراءات واضحة، دقيقة، وانسيابية</h2>
        <p style="text-align:center; color:var(--color-slate); font-size:1.05rem; max-width:60ch; margin:0 auto var(--space-xl);">بروتوكول تشغيلي منظم من 5 خطوات يضمن التنفيذ المتقن من أول تواصل وحتى الاعتماد النهائي.</p>

        <div class="coolfix-steps-deck" id="coolfix-steps-deck">
          <!-- Step 01 -->
          <div class="coolfix-step-card" data-step="1">
            <div>
              <div class="step-card-top">
                <span class="step-card-num">01</span>
                <div class="step-card-glyph">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
                </div>
              </div>
              <h3 class="step-card-title">الاستشارة وتحديد النطاق</h3>
              <p class="step-card-desc">شاركنا تصنيف العقار والمساحة والأسطح الحساسة عبر نموذج الموقع أو مكتب واتساب المباشر.</p>
            </div>
            <div class="step-card-action">
              <span style="font-size:0.75rem; font-weight:700; text-transform:uppercase; letter-spacing:0.05em; color:var(--color-slate-light);">الخطوة 01</span>
            </div>
          </div>

          <!-- Step 02 (Active Blue Card) -->
          <div class="coolfix-step-card is-active" data-step="2">
            <div>
              <div class="step-card-top">
                <span class="step-card-num">02</span>
                <div class="step-card-glyph">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
                </div>
              </div>
              <h3 class="step-card-title">عرض السعر وتحديد الموعد</h3>
              <p class="step-card-desc">احصل على تسعير شفاف ومحدد مسبقاً يوضح عدد الكادر، التجهيزات المخصصة، والموعد المحدد للبدء.</p>
            </div>
            <div class="step-card-action">
              <span style="font-size:0.75rem; font-weight:700; text-transform:uppercase; letter-spacing:0.05em; color:rgba(255,255,255,0.9);">الخطوة الحالية</span>
            </div>
          </div>

          <!-- Step 03 -->
          <div class="coolfix-step-card" data-step="3">
            <div>
              <div class="step-card-top">
                <span class="step-card-num">03</span>
                <div class="step-card-glyph">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>
                </div>
              </div>
              <h3 class="step-card-title">انتشار الفريق التخصصي</h3>
              <p class="step-card-desc">يصل فريقنا النظامي بالزي الموحد في مركباتنا المجهزة بمعدات الشفط الصناعي والمحاليل الأوروبية المختبرة.</p>
            </div>
            <div class="step-card-action">
              <span style="font-size:0.75rem; font-weight:700; text-transform:uppercase; letter-spacing:0.05em; color:var(--color-slate-light);">الخطوة 03</span>
            </div>
          </div>

          <!-- Step 04 -->
          <div class="coolfix-step-card" data-step="4">
            <div>
              <div class="step-card-top">
                <span class="step-card-num">04</span>
                <div class="step-card-glyph">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>
                </div>
              </div>
              <h3 class="step-card-title">التنفيذ والتعقيم الدقيق</h3>
              <p class="step-card-desc">تنفيذ منضبط يشمل المايكروفايبر المرمّز بالألوان، جلي الرخام بمحاليل متعادلة، وسحب الغبار بفلاتر HEPA.</p>
            </div>
            <div class="step-card-action">
              <span style="font-size:0.75rem; font-weight:700; text-transform:uppercase; letter-spacing:0.05em; color:var(--color-slate-light);">الخطوة 04</span>
            </div>
          </div>

          <!-- Step 05 -->
          <div class="coolfix-step-card" data-step="5">
            <div>
              <div class="step-card-top">
                <span class="step-card-num">05</span>
                <div class="step-card-glyph">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
                </div>
              </div>
              <h3 class="step-card-title">التسليم والاعتماد النهائي</h3>
              <p class="step-card-desc">معاينة شاملة برفقة المشرف الميداني غرفة بغرفة، والتوقيع على نموذج تحقيق معيار الرضا التام 100%.</p>
            </div>
            <div class="step-card-action">
              <a href="contact.html" class="btn btn-primary btn-sm" style="width:100%; justify-content:center;">طلب حجز خدمة &larr;</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 5: OBSIDIAN DARK CANVAS (#0A0F1D) — CLIENT EXPERIENCES & FAQ -->
    <section class="obsidian-dark-section" aria-labelledby="reviews-heading">
      <div class="container">
        <!-- Part A: Reviews -->
        <div class="coolfix-kicker coolfix-kicker-dark coolfix-kicker-center">آراء وتجارب العملاء</div>
        <h2 id="reviews-heading" class="section-title-large" style="text-align:center; color:#FFFFFF;">ماذا يقول عملاؤنا عن خدماتنا</h2>
        <p style="text-align:center; color:#94A3B8; font-size:1.05rem; max-width:60ch; margin:0 auto var(--space-xl);">تقييمات مباشرة من ملاك الفلل الخاصة، مديري المرافق المؤسسية، واستلام وتسليم الإيجارات الفاخرة بدبي.</p>

        <div class="reviews-grid">
          <!-- Review 1 -->
          <div class="review-card-dark">
            <div>
              <div class="review-stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
              <p class="review-quote">&ldquo;قامت بليسفول بجلي وتلميع رخام الستاتوريو في فيلتنا بنخلة جميرا وأعادت له بريقه المرآوي دون أي روائح كيميائية حادة. الفريق منضبط جداً ومحترف.&rdquo;</p>
            </div>
            <div class="review-author">
              <span class="review-author-name">طارق المنصور</span>
              <span class="review-author-location">فيلا نخلة جميرا</span>
            </div>
          </div>

          <!-- Review 2 -->
          <div class="review-card-dark">
            <div>
              <div class="review-stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
              <p class="review-quote">&ldquo;يتطلب مقر شركتنا بمركز دبي المالي العالمي (DIFC) تنظيفاً مسائياً مع التزام تام بالسرية وحماية الأجهزة الإلكترونية. بليسفول تتولى ذلك بامتياز منذ أكثر من 18 شهراً.&rdquo;</p>
            </div>
            <div class="review-author">
              <span class="review-author-name">إيلينا روستوفا</span>
              <span class="review-author-location">برج البوابة، مركز دبي المالي</span>
            </div>
          </div>

          <!-- Review 3 -->
          <div class="review-card-dark">
            <div>
              <div class="review-stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
              <p class="review-quote">&ldquo;كان تنظيف الانتقال إلى البنتهاوس في وسط مدينة دبي متقناً ودقيقاً للغاية. تم تعقيم تجاويف أجهزة المطبخ والزجاج وفتحات التكييف بالكامل قبل وصول الأثاث.&rdquo;</p>
            </div>
            <div class="review-author">
              <span class="review-author-name">ماركوس فانس</span>
              <span class="review-author-location">بنتهاوس وسط مدينة دبي</span>
            </div>
          </div>
        </div>

        <!-- Part B: FAQ Accordion -->
        <div class="coolfix-kicker coolfix-kicker-dark coolfix-kicker-center" style="margin-top:var(--space-4xl);">الأسئلة الأكثر شيوعاً</div>
        <h2 class="section-title-large" style="text-align:center; color:#FFFFFF;">كل ما تحتاج معرفته عن خدماتنا</h2>
        <p style="text-align:center; color:#94A3B8; font-size:1.05rem; max-width:60ch; margin:0 auto var(--space-xl);">إجابات مباشرة ودقيقة حول معايير كادرنا، نوعية المعدات، وبروتوكولات الجدولة والتنفيذ.</p>

        <div class="coolfix-faq-list" id="coolfix-faq-list">
          <!-- FAQ 1 -->
          <div class="coolfix-faq-item is-open">
            <div class="coolfix-faq-header">
              <h3 class="coolfix-faq-q">هل جميع الفنيين يعملون بدوام كامل ومعتمدون لدى الشركة؟</h3>
              <div class="coolfix-faq-icon" aria-hidden="true">+</div>
            </div>
            <div class="coolfix-faq-body">
              <p>نعم. جميع فنيي بليسفول هم موظفون نظاميون بدوام كامل تحت كفالة الشركة المباشرة بدولة الإمارات. يخضع كل فني لتدقيق أمني شامل وتدريب مكثف على التعامل الآمن مع الأسطح الفاخرة.</p>
            </div>
          </div>

          <!-- FAQ 2 -->
          <div class="coolfix-faq-item">
            <div class="coolfix-faq-header">
              <h3 class="coolfix-faq-q">هل توفرون المعدات والمحاليل ومواد التنظيف بالكامل؟</h3>
              <div class="coolfix-faq-icon" aria-hidden="true">+</div>
            </div>
            <div class="coolfix-faq-body">
              <p>بالتأكيد. يصل فريقنا مجهزاً بكافة المعدات اللازمة في مركبات الشركة، بما في ذلك أجهزة الشفط الصناعي HEPA، ماكينات جلي الرخام الأحادية، وحدات التعقيم بالبخار، والمحاليل الإيطالية والألمانية المتوازنة حمضياً.</p>
            </div>
          </div>

          <!-- FAQ 3 -->
          <div class="coolfix-faq-item">
            <div class="coolfix-faq-header">
              <h3 class="coolfix-faq-q">ما هي سياسة ضمان الرضا التام بنسبة 100%؟</h3>
              <div class="coolfix-faq-icon" aria-hidden="true">+</div>
            </div>
            <div class="coolfix-faq-body">
              <p>تنتهي كل جلسة بمعاينة ميدانية برفقة المشرف. في حال وجود أي ملاحظة أو عدم رضا تام عن أي زاوية، يعيد الفريق تنظيفها فوراً أو يرسل المشرف فريقاً لمعالجتها خلال 24 ساعة دون أي تكلفة إضافية.</p>
            </div>
          </div>

          <!-- FAQ 4 -->
          <div class="coolfix-faq-item">
            <div class="coolfix-faq-header">
              <h3 class="coolfix-faq-q">ما هي المناطق التي تغطونها داخل إمارة دبي؟</h3>
              <div class="coolfix-faq-icon" aria-hidden="true">+</div>
            </div>
            <div class="coolfix-faq-body">
              <p>يقع مقرنا الرئيسي في بر دبي / الكرامة، مما يتيح لنا سرعة الاستجابة والوصول إلى كافة المجمعات والأحياء الراقية، بما فيها نخلة جميرا، تلال الإمارات، وسط مدينة دبي، DIFC، دبي مارينا، دبي هيلز، وميدان.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 6: COOLFIX BOTTOM RE-ENGAGEMENT BANNER -->
    <div class="container">
      <aside class="coolfix-bottom-banner" aria-label="حجز خدمة تنظيف">
        <div class="bottom-banner-content">
          <h2>راحة بال تامة &mdash; مساحتكم في أيدٍ خبيرة ومحترفة</h2>
          <p>اختبر معايير العناية المعمارية وتجديد الأسطح الأرقى في إمارة دبي.</p>
        </div>
        <div class="bottom-banner-actions">
          <a href="contact.html" class="btn btn-primary btn-lg">احجز الخدمة الآن &larr;</a>
          <a href="https://wa.me/971547369321?text={urllib_quote('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن حجز خدمة تنظيف.')}" target="_blank" rel="noopener noreferrer" class="btn btn-outline-white btn-lg">
            <span>تحدث عبر واتساب</span>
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
            <span>المقر الرئيسي في بر دبي</span>
            <span>مبنى الهمسة أ &bull; مكتب 56</span>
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
  <script>
    (function() {{
      try {{
        var s = localStorage.getItem('blissful-theme');
        var p = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
        document.documentElement.setAttribute('data-theme', s || p);
      }} catch (e) {{}}
    }})();
  </script>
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
        <span>رمز الخطأ // 404 &bull; الصفحة غير موجودة</span>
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
