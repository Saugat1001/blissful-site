/**
 * Blissful Cleaning Services L.L.C — Architectural Horizon Wipe Reveal
 * Crafted with GSAP ScrollTrigger + Dual Interactive Drag & Touch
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

  function updateWipe(percent) {
    const clamped = Math.max(0, Math.min(100, percent));
    currentPercent = clamped;

    if (isRTL) {
      cleanLayer.style.clipPath = `polygon(${clamped}% 0, 100% 0, 100% 100%, ${clamped}% 100%)`;
      divider.style.left = `${clamped}%`;
    } else {
      cleanLayer.style.clipPath = `polygon(0 0, ${clamped}% 0, ${clamped}% 100%, 0 100%)`;
      divider.style.left = `${clamped}%`;
    }

    if (handle) {
      handle.setAttribute('aria-valuenow', Math.round(clamped));
    }

    if (percentBadge) {
      const rounded = Math.round(isRTL ? (100 - clamped) : clamped);
      percentBadge.textContent = isRTL ? `${rounded}% تم الإنجاز` : `${rounded}% Restored`;
    }
  }

  // 1. Initial position: 50%
  updateWipe(50);

  // 2. GSAP ScrollTrigger Scrubbing
  if (typeof window.gsap !== 'undefined' && typeof window.ScrollTrigger !== 'undefined' && wipeSection) {
    window.gsap.registerPlugin(window.ScrollTrigger);

    window.ScrollTrigger.create({
      trigger: wipeSection,
      start: 'top top',
      end: '+=130%',
      pin: true,
      pinSpacing: true,
      scrub: 0.6,
      onUpdate: (self) => {
        if (!isDragging) {
          // Map scroll progress 0 -> 1 to percentage 10% -> 90%
          const target = isRTL ? (90 - self.progress * 80) : (10 + self.progress * 80);
          updateWipe(target);
        }
      }
    });
  }

  // 3. Interactive Manual Drag & Touch
  let isDragging = false;

  function onPointerDown(e) {
    isDragging = true;
    wipeStage.classList.add('is-dragging');
    window.addEventListener('pointermove', onPointerMove, { passive: false });
    window.addEventListener('pointerup', onPointerUp);
    window.addEventListener('pointercancel', onPointerUp);
  }

  function onPointerMove(e) {
    if (!isDragging) return;
    if (e.cancelable) e.preventDefault();
    const rect = wipeStage.getBoundingClientRect();
    const clientX = e.clientX || (e.touches && e.touches[0].clientX);
    const x = clientX - rect.left;
    const percent = (x / rect.width) * 100;
    updateWipe(percent);
  }

  function onPointerUp() {
    isDragging = false;
    wipeStage.classList.remove('is-dragging');
    window.removeEventListener('pointermove', onPointerMove);
    window.removeEventListener('pointerup', onPointerUp);
    window.removeEventListener('pointercancel', onPointerUp);
  }

  wipeStage.addEventListener('pointerdown', onPointerDown);

  // 4. Keyboard Accessibility
  if (handle) {
    handle.addEventListener('keydown', (e) => {
      let step = 5;
      if (e.key === 'ArrowLeft') {
        e.preventDefault();
        updateWipe(currentPercent - step);
      } else if (e.key === 'ArrowRight') {
        e.preventDefault();
        updateWipe(currentPercent + step);
      }
    });
  }
}
