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
      { opacity: 0, y: 30 }, 
      { opacity: 1, y: 0, duration: 0.65, delay: 0.05 }
    );

    if (heroLead) {
      tl.fromTo(heroLead, 
        { opacity: 0, y: 15 }, 
        { opacity: 1, y: 0, duration: 0.5 }, 
        '-=0.45'
      );
    }

    if (heroPills.length > 0) {
      tl.fromTo(heroPills,
        { opacity: 0, y: 12, scale: 0.96 },
        { opacity: 1, y: 0, scale: 1, duration: 0.4, stagger: 0.05 },
        '-=0.35'
      );
    }

    if (heroActions) {
      tl.fromTo(heroActions, 
        { opacity: 0, y: 12 }, 
        { opacity: 1, y: 0, duration: 0.45 }, 
        '-=0.3'
      );
    }

    if (heroLedgerCells.length > 0) {
      tl.fromTo(heroLedgerCells, 
        { opacity: 0, y: 10 }, 
        { opacity: 1, y: 0, duration: 0.4, stagger: 0.04 }, 
        '-=0.3'
      );
    }

    if (heroVisualCard) {
      tl.fromTo(heroVisualCard,
        { opacity: 0, scale: 0.96, y: 15 },
        { opacity: 1, scale: 1, y: 0, duration: 0.75, ease: 'power2.out' },
        '-=0.65'
      );
    }

    if (heroFloatingCard) {
      tl.fromTo(heroFloatingCard,
        { opacity: 0, y: 15, scale: 0.96 },
        { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: 'back.out(1.2)' },
        '-=0.4'
      );
      // Subtle ambient hover float
      gsap.to(heroFloatingCard, {
        y: '-=4',
        duration: 3.2,
        repeat: -1,
        yoyo: true,
        ease: 'sine.inOut',
        delay: 0.6
      });
    }

    if (heroFloatingBadge) {
      tl.fromTo(heroFloatingBadge,
        { opacity: 0, y: -10, scale: 0.96 },
        { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: 'power2.out' },
        '-=0.5'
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
  }

  // 5. Desktop Hero Interactive 3D Perspective Tilt & Lighting
  if (isDesktop && !isReducedMotion) {
    const heroSection = document.querySelector('.hero-section');
    const heroCard = document.querySelector('.hero-visual-card');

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
        targetTiltX = -deltaY * 5.0; // Subtle, elegant architectural tilt
        targetTiltY = deltaX * 6.0;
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
