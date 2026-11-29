/**
 * Blissful Cleaning Services L.L.C — Architectural Horizon Wipe Reveal
 * Dual Interactive Drag & Touch + Seamless Viewport Scrubbing
 */

export function initWipe() {
  const wipeSection = document.querySelector('.wipe-section');
  const wipeStage = document.querySelector('.wipe-stage-wrapper');
  const cleanLayer = document.querySelector('.wipe-layer-clean');
  const divider = document.querySelector('.wipe-divider');
  const handle = document.querySelector('.wipe-handle');
  const percentBadge = document.querySelector('.wipe-percent-readout');

  if (!wipeStage || !cleanLayer || !divider) return;

  const isReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isRTL = document.documentElement.getAttribute('dir') === 'rtl';

  if (isReducedMotion) {
    cleanLayer.style.clipPath = 'polygon(0 0, 100% 0, 100% 100%, 0 100%)';
    divider.style.display = 'none';
    if (handle) handle.style.display = 'none';
    return;
  }

  let currentPercent = 50;
  let userHasInteracted = false;
  let isDragging = false;

  function updateWipe(percent) {
    const clamped = Math.max(0, Math.min(100, percent));
    currentPercent = clamped;

    if (isRTL) {
      cleanLayer.style.clipPath = `polygon(${clamped}% 0, 100% 0, 100% 100%, ${clamped}% 100%)`;
    } else {
      cleanLayer.style.clipPath = `polygon(0 0, ${clamped}% 0, ${clamped}% 100%, 0 100%)`;
    }

    divider.style.left = `${clamped}%`;
    if (handle) {
      handle.style.left = `${clamped}%`;
      handle.setAttribute('aria-valuenow', Math.round(clamped));
    }

    if (percentBadge) {
      const rounded = Math.round(isRTL ? (100 - clamped) : clamped);
      percentBadge.textContent = isRTL ? `${rounded}% تم الإنجاز` : `${rounded}% Restored`;
    }
  }

  // 1. Initial position: 50%
  updateWipe(50);

  // 2. Interactive Manual Drag & Touch & Click-to-Move
  function getPercentFromEvent(e) {
    const rect = wipeStage.getBoundingClientRect();
    const clientX = e.clientX !== undefined ? e.clientX : (e.touches && e.touches[0] ? e.touches[0].clientX : 0);
    const x = clientX - rect.left;
    return (x / rect.width) * 100;
  }

  function onPointerDown(e) {
    if (e.button !== undefined && e.button !== 0) return;

    isDragging = true;
    userHasInteracted = true;
    wipeStage.classList.add('is-dragging');

    try {
      wipeStage.setPointerCapture(e.pointerId);
    } catch (_) {}

    const percent = getPercentFromEvent(e);
    updateWipe(percent);
    e.preventDefault();
  }

  function onPointerMove(e) {
    if (!isDragging) return;
    const percent = getPercentFromEvent(e);
    updateWipe(percent);
    e.preventDefault();
  }

  function onPointerUp(e) {
    if (!isDragging) return;
    isDragging = false;
    wipeStage.classList.remove('is-dragging');

    try {
      if (wipeStage.hasPointerCapture(e.pointerId)) {
        wipeStage.releasePointerCapture(e.pointerId);
      }
    } catch (_) {}
  }

  wipeStage.addEventListener('pointerdown', onPointerDown);
  wipeStage.addEventListener('pointermove', onPointerMove);
  wipeStage.addEventListener('pointerup', onPointerUp);
  wipeStage.addEventListener('pointercancel', onPointerUp);

  // 3. GSAP Scroll-Triggered Preview / Scrubbing
  // Only scrubs if the user has NOT manually dragged/clicked yet
  if (typeof window.gsap !== 'undefined' && typeof window.ScrollTrigger !== 'undefined' && wipeSection) {
    window.gsap.registerPlugin(window.ScrollTrigger);

    window.ScrollTrigger.create({
      trigger: wipeSection,
      start: 'top 75%',
      end: 'bottom 25%',
      scrub: 0.5,
      onUpdate: (self) => {
        if (!userHasInteracted && !isDragging) {
          const target = isRTL ? (75 - self.progress * 50) : (25 + self.progress * 50);
          updateWipe(target);
        }
      }
    });
  }

  // 4. Keyboard Accessibility
  if (handle) {
    handle.addEventListener('keydown', (e) => {
      userHasInteracted = true;
      const step = 5;
      if (e.key === 'ArrowLeft') {
        e.preventDefault();
        updateWipe(currentPercent - step);
      } else if (e.key === 'ArrowRight') {
        e.preventDefault();
        updateWipe(currentPercent + step);
      } else if (e.key === 'Home') {
        e.preventDefault();
        updateWipe(0);
      } else if (e.key === 'End') {
        e.preventDefault();
        updateWipe(100);
      }
    });
  }
}
