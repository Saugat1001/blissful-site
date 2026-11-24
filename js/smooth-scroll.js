/**
 * Blissful Cleaning Services L.L.C — Lenis Smooth Scrolling Engine
 */

export function initSmoothScroll() {
  if (typeof window.Lenis === 'undefined') return;

  const isReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (isReducedMotion) return;

  const lenis = new window.Lenis({
    duration: 1.3,
    easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
    orientation: 'vertical',
    gestureOrientation: 'vertical',
    smoothWheel: true,
    wheelMultiplier: 0.85,
    touchMultiplier: 1.2,
  });

  // Connect Lenis to GSAP ScrollTrigger if present
  if (typeof window.ScrollTrigger !== 'undefined') {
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

  console.log('[Blissful Cleaning] Lenis smooth scroll active');
}

document.addEventListener('DOMContentLoaded', initSmoothScroll);
