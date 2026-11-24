/**
 * Blissful Cleaning Services L.L.C — Signature Scroll-Driven Wipe Reveal
 * Reveals pristine clean room over dusty/sand version via GSAP ScrollTrigger + Sparkles
 */

export function initWipe() {
  const wipeSection = document.querySelector('.wipe-section');
  const wipeStage = document.querySelector('.wipe-stage-wrapper');
  const cleanLayer = document.querySelector('.wipe-layer-clean');
  const divider = document.querySelector('.wipe-divider');
  const handle = document.querySelector('.wipe-handle');
  const sparklesCanvas = document.querySelector('.wipe-sparkles');

  if (!wipeStage || !cleanLayer || !divider) return;

  const isReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isRTL = document.documentElement.getAttribute('dir') === 'rtl';

  if (isReducedMotion) {
    // Show pristine room directly without motion
    cleanLayer.style.clipPath = 'polygon(0 0, 100% 0, 100% 100%, 0 100%)';
    divider.style.display = 'none';
    if (handle) handle.style.display = 'none';
    return;
  }

  // Sparkles Particle System
  let sparkles = [];
  let ctx = null;
  if (sparklesCanvas) {
    ctx = sparklesCanvas.getContext('2d');
    const resizeCanvas = () => {
      sparklesCanvas.width = wipeStage.clientWidth;
      sparklesCanvas.height = wipeStage.clientHeight;
    };
    resizeCanvas();
    window.addEventListener('resize', resizeCanvas);
  }

  function addSparkles(x, y) {
    if (!ctx) return;
    for (let i = 0; i < 5; i++) {
      sparkles.push({
        x: x + (Math.random() - 0.5) * 16,
        y: y + (Math.random() - 0.5) * 40,
        size: Math.random() * 3.5 + 1.2,
        alpha: 1,
        speedX: (Math.random() - 0.5) * 2.5,
        speedY: (Math.random() - 0.5) * 2.5 - 0.8,
        life: 1,
        isStar: Math.random() > 0.5
      });
    }
  }

  function renderSparkles() {
    if (!ctx) return;
    ctx.clearRect(0, 0, sparklesCanvas.width, sparklesCanvas.height);
    for (let i = sparkles.length - 1; i >= 0; i--) {
      const p = sparkles[i];
      p.x += p.speedX;
      p.y += p.speedY;
      p.life -= 0.025;
      p.alpha = Math.max(0, p.life);

      ctx.fillStyle = `rgba(255, 255, 255, ${p.alpha})`;
      ctx.shadowColor = '#0066DB';
      ctx.shadowBlur = 10;
      ctx.beginPath();
      if (p.isStar) {
        // Draw 4-point sparkle star
        const r = p.size;
        ctx.moveTo(p.x, p.y - r);
        ctx.lineTo(p.x + r * 0.3, p.y - r * 0.3);
        ctx.lineTo(p.x + r, p.y);
        ctx.lineTo(p.x + r * 0.3, p.y + r * 0.3);
        ctx.lineTo(p.x, p.y + r);
        ctx.lineTo(p.x - r * 0.3, p.y + r * 0.3);
        ctx.lineTo(p.x - r, p.y);
        ctx.lineTo(p.x - r * 0.3, p.y - r * 0.3);
        ctx.closePath();
      } else {
        ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
      }
      ctx.fill();

      if (p.life <= 0) {
        sparkles.splice(i, 1);
      }
    }
    requestAnimationFrame(renderSparkles);
  }
  renderSparkles();

  // Function to update wipe position (0 to 100)
  function setWipePosition(percent) {
    const clamped = Math.max(0, Math.min(100, percent));
    if (isRTL) {
      cleanLayer.style.clipPath = `polygon(${clamped}% 0, 100% 0, 100% 100%, ${clamped}% 100%)`;
      divider.style.left = `${clamped}%`;
    } else {
      cleanLayer.style.clipPath = `polygon(0 0, ${clamped}% 0, ${clamped}% 100%, 0 100%)`;
      divider.style.left = `${clamped}%`;
    }

    if (sparklesCanvas) {
      const px = (clamped / 100) * wipeStage.clientWidth;
      const py = wipeStage.clientHeight * Math.random();
      addSparkles(px, py);
    }
  }

  // Check if GSAP and ScrollTrigger are available
  if (typeof window.gsap !== 'undefined' && typeof window.ScrollTrigger !== 'undefined') {
    window.gsap.registerPlugin(window.ScrollTrigger);

    window.ScrollTrigger.create({
      trigger: wipeSection,
      start: 'top top',
      end: '+=150%',
      pin: true,
      scrub: 0.5,
      onUpdate: (self) => {
        const progress = self.progress; // 0.0 to 1.0
        setWipePosition(progress * 100);
      }
    });
  } else {
    // Fallback: Default to 50% split with interactive drag handle
    setWipePosition(50);
  }

  // Interactive Drag & Touch Support
  let isDragging = false;
  function handlePointerMove(e) {
    if (!isDragging) return;
    const rect = wipeStage.getBoundingClientRect();
    const clientX = e.clientX || (e.touches && e.touches[0].clientX);
    if (!clientX) return;
    const x = clientX - rect.left;
    const percent = (x / rect.width) * 100;
    setWipePosition(percent);
  }

  wipeStage.addEventListener('mousedown', () => isDragging = true);
  window.addEventListener('mouseup', () => isDragging = false);
  window.addEventListener('mousemove', handlePointerMove);

  wipeStage.addEventListener('touchstart', () => isDragging = true, { passive: true });
  window.addEventListener('touchend', () => isDragging = false);
  window.addEventListener('touchmove', handlePointerMove, { passive: true });

  console.log('[Blissful Cleaning] Signature scroll wipe initialized');
}

document.addEventListener('DOMContentLoaded', initWipe);
