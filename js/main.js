/**
 * Blissful Cleaning Services L.L.C — Core Application Logic
 * Orchestrates navigation, forms, lightbox, interactive estimator & creative animations
 */

import { initAnimations } from './animations.js';
import { initWipe } from './wipe.js';
import { initEstimator } from './estimator.js';
import { initTheme } from './theme.js';

export async function initApp() {
  initTheme();
  const lang = document.documentElement.getAttribute('lang') || 'en';
  const isRTL = document.documentElement.getAttribute('dir') === 'rtl';

  // 1. Header scroll effect
  const header = document.querySelector('.site-header');
  if (header) {
    let ticking = false;
    const handleScroll = () => {
      if (!ticking) {
        window.requestAnimationFrame(() => {
          if (window.scrollY > 30) {
            header.classList.add('is-condensed');
          } else {
            header.classList.remove('is-condensed');
          }
          ticking = false;
        });
        ticking = true;
      }
    };
    window.addEventListener('scroll', handleScroll, { passive: true });
    handleScroll();
  }

  // 2. Mobile navigation toggle
  const navToggle = document.querySelector('.nav-toggle');
  const mobileMenu = document.querySelector('.mobile-menu');
  if (navToggle && mobileMenu) {
    navToggle.addEventListener('click', () => {
      const isOpen = navToggle.classList.toggle('is-active');
      mobileMenu.classList.toggle('is-open', isOpen);
      navToggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
      document.body.style.overflow = isOpen ? 'hidden' : '';
    });

    // Close when clicking any nav link
    mobileMenu.querySelectorAll('.mobile-nav-link').forEach(link => {
      link.addEventListener('click', () => {
        navToggle.classList.remove('is-active');
        mobileMenu.classList.remove('is-open');
        navToggle.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      });
    });
  }

  // 3. Language switcher logic
  const langBtns = document.querySelectorAll('[data-action="toggle-lang"]');
  langBtns.forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      const currentUrl = new URL(window.location.href);
      const targetLang = lang === 'en' ? 'ar' : 'en';
      currentUrl.searchParams.set('lang', targetLang);
      window.location.href = currentUrl.toString();
    });
  });

  // 4. Quote form dispatch to WhatsApp / Email & URL hash pre-selection
  const quoteForm = document.getElementById('quote-form');
  if (quoteForm) {
    const serviceSelect = quoteForm.querySelector('[name="service"]');
    if (serviceSelect && window.location.hash) {
      const hash = window.location.hash.replace('#', '').toLowerCase();
      const serviceOptions = Array.from(serviceSelect.options);
      const match = serviceOptions.find(opt => opt.value.toLowerCase().includes(hash.replace(/-/g, ' ')));
      if (match) {
        serviceSelect.value = match.value;
      }
    }

    quoteForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const service = quoteForm.querySelector('[name="service"]')?.value || 'Cleaning Service';
      const name = quoteForm.querySelector('[name="name"]')?.value || 'Client';
      const phone = quoteForm.querySelector('[name="phone"]')?.value || '';
      const area = quoteForm.querySelector('[name="area"]')?.value || 'Dubai';
      const date = quoteForm.querySelector('[name="date"]')?.value || 'Earliest available';
      const notes = quoteForm.querySelector('[name="notes"]')?.value || 'None';

      const message = `Hello Blissful Cleaning Services,\n\nI would like to request a quote:\n- Service: ${service}\n- Name: ${name}\n- Contact Phone: ${phone}\n- Area/Location: ${area}\n- Preferred Date: ${date}\n- Details: ${notes}\n\nThank you!`;
      
      const whatsappUrl = `https://wa.me/971547369321?text=${encodeURIComponent(message)}`;
      window.open(whatsappUrl, '_blank', 'noopener,noreferrer');
    });
  }

  // 5. Gallery Modal Lightbox Viewer
  const galleryItems = document.querySelectorAll('.gallery-item');
  if (galleryItems.length > 0) {
    const modal = document.createElement('div');
    modal.className = 'gallery-modal';
    modal.setAttribute('role', 'dialog');
    modal.setAttribute('aria-modal', 'true');
    modal.setAttribute('aria-label', 'Full-size image view');
    modal.style.cssText = `
      position: fixed; inset: 0; z-index: 2000;
      background: rgba(10, 14, 19, 0.95);
      backdrop-filter: blur(12px);
      display: none; align-items: center; justify-content: center;
      padding: var(--space-xl);
    `;

    const img = document.createElement('img');
    img.style.cssText = 'max-width: 90vw; max-height: 85vh; object-fit: contain; border-radius: var(--radius-md); box-shadow: 0 25px 60px rgba(0,0,0,0.5);';

    const closeBtn = document.createElement('button');
    closeBtn.innerHTML = '&times;';
    closeBtn.setAttribute('aria-label', 'Close image viewer');
    closeBtn.style.cssText = `
      position: absolute; top: var(--space-xl); right: var(--space-xl);
      color: #FFFFFF; font-size: 2.5rem; line-height: 1;
      cursor: pointer; padding: 0.5rem; background: none; border: none;
    `;

    modal.appendChild(img);
    modal.appendChild(closeBtn);
    document.body.appendChild(modal);

    const closeModal = () => {
      modal.style.display = 'none';
      document.body.style.overflow = '';
    };

    galleryItems.forEach(item => {
      item.addEventListener('click', () => {
        const thumb = item.querySelector('img');
        if (thumb) {
          img.src = thumb.src.replace('-800.webp', '-1200.webp').replace('-400.webp', '.webp');
          img.alt = thumb.alt;
          modal.style.display = 'flex';
          document.body.style.overflow = 'hidden';
          closeBtn.focus();
        }
      });
    });

    closeBtn.addEventListener('click', closeModal);
    modal.addEventListener('click', (e) => {
      if (e.target === modal) closeModal();
    });
    window.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && modal.style.display === 'flex') closeModal();
    });
  }

  // 6. Hide unconfirmed data placeholders per strict business guidelines
  document.querySelectorAll('[data-placeholder]').forEach(el => {
    const val = el.getAttribute('data-placeholder');
    if (val && val.startsWith('TODO_')) {
      const container = el.closest('.placeholder-container') || el;
      container.style.display = 'none';
    }
  });

  // 7. Initialize Creative Motion & Interactive Systems
  try {
    initAnimations();
    initWipe();
    initEstimator();
  } catch (err) {
    console.warn('[Blissful Cleaning] Motion init notice:', err);
  }

  console.log(`[Blissful Cleaning] Application initialized (Lang: ${lang}, RTL: ${isRTL})`);
}

document.addEventListener('DOMContentLoaded', initApp);
