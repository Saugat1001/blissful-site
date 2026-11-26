/**
 * Blissful Cleaning Services L.L.C — Creative Motion Engine
 * High-craft animations powered by GSAP, ScrollTrigger & Lenis
 */

export function initAnimations() {
  const isReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isDesktop = window.matchMedia('(min-width: 1024px) and (pointer: fine)').matches;
  const isRTL = document.documentElement.getAttribute('dir') === 'rtl';

  // 1. Live Dubai Local Time & Operations Status
  const timeContainer = document.getElementById('dubai-live-time');
  if (timeContainer) {
    const updateTime = () => {
      try {
        const now = new Date();
        const options = {
          timeZone: 'Asia/Dubai',
          hour: '2-digit',
          minute: '2-digit',
          hour12: false
        };
        const timeStr = new Intl.DateTimeFormat('en-GB', options).format(now);
        timeContainer.textContent = `${timeStr} GST`;
      } catch (err) {
        timeContainer.textContent = 'Dubai (UTC+4)';
      }
    };
    updateTime();
    setInterval(updateTime, 30000);
  }

  // 2. Lenis Smooth Scrolling
  let lenis = null;
  if (!isReducedMotion && typeof window.Lenis !== 'undefined') {
    lenis = new window.Lenis({
      duration: 1.2,
      easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
      orientation: 'vertical',
      gestureOrientation: 'vertical',
      smoothWheel: true,
      wheelMultiplier: 0.9,
      touchMultiplier: 1.1
    });

    if (typeof window.ScrollTrigger !== 'undefined' && typeof window.gsap !== 'undefined') {
      lenis.on('scroll', window.ScrollTrigger.update);
      window.gsap.ticker.add((time) => {
        lenis.raf(time * 1000);
      });
      window.gsap.ticker.lagSmoothing(0);
    } else {
      function raf(time) {
        lenis.raf(time);
        requestAnimationFrame(raf);
      }
      requestAnimationFrame(raf);
    }
  }

  // Return early if animations disabled or GSAP unavailable
  if (isReducedMotion || typeof window.gsap === 'undefined') {
    return;
  }

  const { gsap } = window;
  if (typeof window.ScrollTrigger !== 'undefined') {
    gsap.registerPlugin(window.ScrollTrigger);
  }

  // 3. Hero Entrance Choreography
  const heroTitle = document.querySelector('.hero-title');
  const heroLead = document.querySelector('.hero-lead');
  const heroPills = document.querySelectorAll('.hero-service-pill');
  const heroActions = document.querySelector('.hero-actions');
  const heroLedgerCells = document.querySelectorAll('.hero-ledger-cell');
  const heroVisualCard = document.querySelector('.hero-visual-card');
  const heroFloatingCard = document.querySelector('.hero-floating-card');
  const heroFloatingBadge = document.querySelector('.hero-floating-badge');

  if (heroTitle) {
    const tl = gsap.timeline({ defaults: { ease: 'power3.out' } });

    tl.fromTo(heroTitle,
      { opacity: 0, y: 35 },
      { opacity: 1, y: 0, duration: 0.9, delay: 0.1 }
    );

    if (heroLead) {
      tl.fromTo(heroLead,
        { opacity: 0, y: 20 },
        { opacity: 1, y: 0, duration: 0.65 },
        '-=0.65'
      );
    }

    if (heroPills.length > 0) {
      tl.fromTo(heroPills,
        { opacity: 0, y: 15, scale: 0.95 },
        { opacity: 1, y: 0, scale: 1, duration: 0.5, stagger: 0.06 },
        '-=0.5'
      );
    }

    if (heroActions) {
      tl.fromTo(heroActions,
        { opacity: 0, y: 15 },
        { opacity: 1, y: 0, duration: 0.6 },
        '-=0.4'
      );
    }

    if (heroLedgerCells.length > 0) {
      tl.fromTo(heroLedgerCells,
        { opacity: 0, y: 12 },
        { opacity: 1, y: 0, duration: 0.5, stagger: 0.06 },
        '-=0.45'
      );
    }

    if (heroVisualCard) {
      tl.fromTo(heroVisualCard,
        { opacity: 0, scale: 0.94, y: 20 },
        { opacity: 1, scale: 1, y: 0, duration: 1.1, ease: 'power2.out' },
        '-=1.0'
      );
    }

    if (heroFloatingCard) {
      tl.fromTo(heroFloatingCard,
        { opacity: 0, y: 25, scale: 0.95 },
        { opacity: 1, y: 0, scale: 1, duration: 0.75, ease: 'back.out(1.4)' },
        '-=0.5'
      );
      // Subtle ambient hover float
      gsap.to(heroFloatingCard, {
        y: '-=4',
        duration: 3.2,
        repeat: -1,
        yoyo: true,
        ease: 'sine.inOut',
        delay: 1.2
      });
    }

    if (heroFloatingBadge) {
      tl.fromTo(heroFloatingBadge,
        { opacity: 0, y: -15, scale: 0.95 },
        { opacity: 1, y: 0, scale: 1, duration: 0.65, ease: 'power2.out' },
        '-=0.6'
      );
    }
  }

  // 4. ScrollTriggered Section Hairline Draws
  if (typeof window.ScrollTrigger !== 'undefined') {
    const dividerLines = document.querySelectorAll('.section-divider-line');
    dividerLines.forEach(line => {
      gsap.fromTo(line,
        { scaleX: 0, transformOrigin: isRTL ? 'right center' : 'left center' },
        {
          scaleX: 1,
          duration: 1.0,
          ease: 'power2.out',
          scrollTrigger: {
            trigger: line,
            start: 'top 85%'
          }
        }
      );
    });

    // Staggered Cards Reveal
    const serviceCards = document.querySelectorAll('.services-grid .service-card');
    if (serviceCards.length > 0) {
      gsap.fromTo(serviceCards,
        { opacity: 0, y: 30 },
        {
          opacity: 1,
          y: 0,
          duration: 0.7,
          stagger: 0.12,
          ease: 'power3.out',
          scrollTrigger: {
            trigger: '.services-grid',
            start: 'top 80%'
          }
        }
      );
    }

    // Benchmark Cards Reveal
    const benchmarkCards = document.querySelectorAll('.benchmark-card');
    if (benchmarkCards.length > 0) {
      gsap.fromTo(benchmarkCards,
        { opacity: 0, y: 25 },
        {
          opacity: 1,
          y: 0,
          duration: 0.8,
          stagger: 0.15,
          ease: 'power2.out',
          scrollTrigger: {
            trigger: '.benchmark-grid',
            start: 'top 80%'
          }
        }
      );
    }

    // Sequence Step Numbers
    const steps = document.querySelectorAll('.sequence-step');
    if (steps.length > 0) {
      gsap.fromTo(steps,
        { opacity: 0, y: 25 },
        {
          opacity: 1,
          y: 0,
          duration: 0.6,
          stagger: 0.15,
          ease: 'power2.out',
          scrollTrigger: {
            trigger: '.sequence-grid',
            start: 'top 85%'
          }
        }
      );
    }

    // 6. CoolFix Stat Numbers Slide-Up
    const statNums = document.querySelectorAll('.stat-giant-num');
    if (statNums.length > 0) {
      gsap.fromTo(statNums,
        { opacity: 0, y: 35 },
        {
          opacity: 1,
          y: 0,
          duration: 0.8,
          stagger: 0.1,
          ease: 'power3.out',
          scrollTrigger: {
            trigger: '.coolfix-stats-reel',
            start: 'top 85%'
          }
        }
      );
    }

    // CoolFix Steps Deck Reveal
    const stepCards = document.querySelectorAll('.coolfix-step-card');
    if (stepCards.length > 0) {
      gsap.fromTo(stepCards,
        { opacity: 0, y: 30 },
        {
          opacity: 1,
          y: 0,
          duration: 0.7,
          stagger: 0.08,
          ease: 'power3.out',
          scrollTrigger: {
            trigger: '.coolfix-steps-deck',
            start: 'top 85%'
          }
        }
      );
    }
  }

  // 7. CoolFix Services Interactive Vertical Accordion
  const accordionItems = document.querySelectorAll('.accordion-service-item');
  const stickyMediaWrap = document.getElementById('sticky-media-wrap');
  const stickyImg = document.getElementById('sticky-service-img');
  const stickyCat = document.getElementById('sticky-service-cat');
  const stickyTitle = document.getElementById('sticky-service-title');
  const stickyDesc = document.getElementById('sticky-service-desc');
  const stickyCta = document.getElementById('sticky-service-cta');
  const stickyLink = document.getElementById('sticky-service-link');

  if (accordionItems.length > 0) {
    accordionItems.forEach(item => {
      item.addEventListener('click', () => {
        if (item.classList.contains('is-active')) return;

        accordionItems.forEach(i => i.classList.remove('is-active'));
        item.classList.add('is-active');

        // Extract dataset
        const img = item.getAttribute('data-img');
        const cat = item.getAttribute('data-cat');
        const title = item.getAttribute('data-title');
        const desc = item.getAttribute('data-desc');
        const wa = item.getAttribute('data-wa');
        const link = item.getAttribute('data-link');

        // Smooth image cross-fade
        if (stickyMediaWrap && stickyImg && img) {
          stickyMediaWrap.classList.add('is-fading');
          setTimeout(() => {
            stickyImg.src = img;
            stickyImg.alt = title || '';
            stickyMediaWrap.classList.remove('is-fading');
          }, 180);
        }

        if (stickyCat && cat) stickyCat.textContent = cat;
        if (stickyTitle && title) stickyTitle.innerHTML = title;
        if (stickyDesc && desc) stickyDesc.textContent = desc;
        if (stickyCta && wa) {
          const isAr = document.documentElement.lang === 'ar';
          if (isAr) {
            stickyCta.href = `https://wa.me/971547369321?text=${encodeURIComponent('مرحباً بليسفول لخدمات التنظيف، أود الاستفسار عن حجز خدمة ' + decodeURIComponent(wa))}`;
          } else {
            stickyCta.href = `https://wa.me/971547369321?text=Hello%20Blissful%20Cleaning,%20I%20would%20like%20to%20inquire%20about%20${wa}.`;
          }
        }
        if (stickyLink && link) stickyLink.href = link;
      });
    });
  }

  // 8. CoolFix 5-Step Card Deck Interactive Active State
  const stepDeckCards = document.querySelectorAll('.coolfix-step-card');
  if (stepDeckCards.length > 0) {
    stepDeckCards.forEach(card => {
      card.addEventListener('mouseenter', () => {
        stepDeckCards.forEach(c => c.classList.remove('is-active'));
        card.classList.add('is-active');
      });
      card.addEventListener('click', () => {
        stepDeckCards.forEach(c => c.classList.remove('is-active'));
        card.classList.add('is-active');
      });
    });
  }

  // 9. CoolFix Dark FAQ Accordion
  const faqItems = document.querySelectorAll('.coolfix-faq-item');
  if (faqItems.length > 0) {
    faqItems.forEach(item => {
      const header = item.querySelector('.coolfix-faq-header');
      if (header) {
        header.addEventListener('click', () => {
          const isOpen = item.classList.contains('is-open');
          faqItems.forEach(i => i.classList.remove('is-open'));
          if (!isOpen) {
            item.classList.add('is-open');
          }
        });
      }
    });
  }

  // 10. Desktop Hero Interactive 3D Perspective Tilt & Lighting
  if (isDesktop && !isReducedMotion) {
    const heroSection = document.querySelector('.hero-section, .coolfix-hero, .coolfix-hero-canvas');
    const heroCard = document.querySelector('.hero-visual-card, .coolfix-hero-frame, .hero-canvas-img');

    if (heroSection && heroCard) {
      let currentTiltX = 0;
      let currentTiltY = 0;
      let targetTiltX = 0;
      let targetTiltY = 0;

      heroSection.addEventListener('mousemove', (e) => {
        const rect = heroCard.getBoundingClientRect();
        const cardCenterX = rect.left + rect.width / 2;
        const cardCenterY = rect.top + rect.height / 2;
        const deltaX = (e.clientX - cardCenterX) / (window.innerWidth / 2);
        const deltaY = (e.clientY - cardCenterY) / (window.innerHeight / 2);
        targetTiltX = -deltaY * 3.5;
        targetTiltY = deltaX * 4.0;
      }, { passive: true });

      heroSection.addEventListener('mouseleave', () => {
        targetTiltX = 0;
        targetTiltY = 0;
      });

      function renderHeroTilt() {
        currentTiltX += (targetTiltX - currentTiltX) * 0.1;
        currentTiltY += (targetTiltY - currentTiltY) * 0.1;
        heroCard.style.transform = `perspective(1100px) rotateX(${currentTiltX.toFixed(2)}deg) rotateY(${currentTiltY.toFixed(2)}deg)`;
        requestAnimationFrame(renderHeroTilt);
      }
      requestAnimationFrame(renderHeroTilt);
    }
  }
}
