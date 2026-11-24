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
  const heroActions = document.querySelector('.hero-actions');
  const heroTrust = document.querySelector('.hero-trust-bar');
  const heroVisual = document.querySelector('.hero-visual');

  if (heroTitle) {
    const tl = gsap.timeline({ defaults: { ease: 'power3.out' } });

    tl.fromTo(heroTitle, 
      { opacity: 0, y: 35 }, 
      { opacity: 1, y: 0, duration: 0.9, delay: 0.1 }
    );

    if (heroLead) {
      tl.fromTo(heroLead, 
        { opacity: 0, y: 20 }, 
        { opacity: 1, y: 0, duration: 0.7 }, 
        '-=0.6'
      );
    }

    if (heroActions) {
      tl.fromTo(heroActions, 
        { opacity: 0, y: 15 }, 
        { opacity: 1, y: 0, duration: 0.6 }, 
        '-=0.5'
      );
    }

    if (heroTrust) {
      tl.fromTo(heroTrust.children, 
        { opacity: 0, y: 10 }, 
        { opacity: 1, y: 0, duration: 0.5, stagger: 0.08 }, 
        '-=0.4'
      );
    }

    if (heroVisual) {
      tl.fromTo(heroVisual,
        { opacity: 0, scale: 0.96 },
        { opacity: 1, scale: 1, duration: 1.1, ease: 'power2.out' },
        '-=0.9'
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

  // 5. Desktop Subtle Magnetic Cursor
  if (isDesktop) {
    const cursorDot = document.createElement('div');
    cursorDot.className = 'custom-cursor-dot';
    const cursorRing = document.createElement('div');
    cursorRing.className = 'custom-cursor-ring';

    document.body.appendChild(cursorDot);
    document.body.appendChild(cursorRing);

    let mouseX = -100;
    let mouseY = -100;
    let ringX = -100;
    let ringY = -100;

    window.addEventListener('pointermove', (e) => {
      mouseX = e.clientX;
      mouseY = e.clientY;
      cursorDot.style.transform = `translate(${mouseX}px, ${mouseY}px)`;
    }, { passive: true });

    function renderCursor() {
      ringX += (mouseX - ringX) * 0.18;
      ringY += (mouseY - ringY) * 0.18;
      cursorRing.style.transform = `translate(${ringX}px, ${ringY}px)`;
      requestAnimationFrame(renderCursor);
    }
    requestAnimationFrame(renderCursor);

    // Interactive Hover States
    const interactives = document.querySelectorAll('a, button, .service-card, .benchmark-card, .wipe-handle');
    interactives.forEach(el => {
      el.addEventListener('mouseenter', () => cursorRing.classList.add('is-hovering'));
      el.addEventListener('mouseleave', () => cursorRing.classList.remove('is-hovering'));
    });
  }
}
