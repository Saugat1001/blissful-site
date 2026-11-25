/**
 * Blissful Cleaning Services L.L.C — Theme Engine
 * Seamless dark/light theme switching with zero flash and persistence.
 */

const SUN_ICON = `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>`;
const MOON_ICON = `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>`;

export function initTheme() {
  const toggleBtns = document.querySelectorAll('.theme-toggle-btn');
  const isArabic = document.documentElement.lang === 'ar';

  function applyIcons(theme) {
    toggleBtns.forEach(btn => {
      const isDark = theme === 'dark';
      const label = isDark
        ? (isArabic ? 'التحويل إلى الوضع النهاري' : 'Switch to Light Mode')
        : (isArabic ? 'التحويل إلى الوضع الليلي' : 'Switch to Dark Mode');

      btn.setAttribute('aria-label', label);
      btn.setAttribute('title', label);

      // Preserve inner label text if present in mobile menu
      const textSpan = btn.querySelector('.theme-toggle-text');
      if (textSpan) {
        btn.innerHTML = `${isDark ? SUN_ICON : MOON_ICON} <span class="theme-toggle-text">${isDark ? (isArabic ? 'الوضع النهاري' : 'Light Mode') : (isArabic ? 'الوضع الليلي' : 'Dark Mode')}</span>`;
      } else {
        btn.innerHTML = isDark ? SUN_ICON : MOON_ICON;
      }
    });
  }

  // Current applied theme
  const currentTheme = document.documentElement.getAttribute('data-theme') || 'light';
  applyIcons(currentTheme);

  // Attach click listeners to all theme toggle buttons
  toggleBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const active = document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
      const target = active === 'dark' ? 'light' : 'dark';

      document.documentElement.setAttribute('data-theme', target);
      try {
        localStorage.setItem('blissful-theme', target);
      } catch (e) {}

      applyIcons(target);
    });
  });

  // System OS theme listener (only if user hasn't explicitly set a preference)
  try {
    const media = window.matchMedia('(prefers-color-scheme: dark)');
    media.addEventListener('change', e => {
      if (!localStorage.getItem('blissful-theme')) {
        const sysTheme = e.matches ? 'dark' : 'light';
        document.documentElement.setAttribute('data-theme', sysTheme);
        applyIcons(sysTheme);
      }
    });
  } catch (e) {}
}
