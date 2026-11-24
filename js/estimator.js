/**
 * Blissful Cleaning Services L.L.C — Interactive Scope & Duration Estimator
 * Bespoke client-side configuration tool for instant property calculations
 */

export function initEstimator() {
  const container = document.getElementById('scope-estimator');
  if (!container) return;

  const isRTL = document.documentElement.getAttribute('dir') === 'rtl';

  // Config data based on strict business scope
  const propertyTypes = {
    apartment: {
      nameEn: 'Apartment / Residence',
      nameAr: 'شقة سكنية',
      ratePerHourSqFt: 550,
      baseHours: 2.5,
      crewBase: 2
    },
    villa: {
      nameEn: 'Private Villa / Penthouse',
      nameAr: 'فيلا خاصة / بنتهاوس',
      ratePerHourSqFt: 450,
      baseHours: 3.5,
      crewBase: 3
    },
    office: {
      nameEn: 'Corporate Office / Suite',
      nameAr: 'مكتب تجاري / شركة',
      ratePerHourSqFt: 600,
      baseHours: 2.0,
      crewBase: 2
    },
    handover: {
      nameEn: 'Move-In / Handover Turnover',
      nameAr: 'تسليم واستلام / انتقال',
      ratePerHourSqFt: 350,
      baseHours: 4.0,
      crewBase: 3
    }
  };

  const typeButtons = container.querySelectorAll('[data-property-type]');
  const sizeSlider = container.querySelector('#estimator-size-slider');
  const sizeDisplay = container.querySelector('#estimator-size-display');
  const durationDisplay = container.querySelector('#estimator-duration');
  const crewDisplay = container.querySelector('#estimator-crew');
  const protocolDisplay = container.querySelector('#estimator-protocol');
  const whatsappBtn = container.querySelector('#estimator-whatsapp-btn');

  let currentType = 'apartment';
  let currentSize = sizeSlider ? parseInt(sizeSlider.value, 10) : 1200;

  function updateEstimates() {
    const config = propertyTypes[currentType] || propertyTypes.apartment;
    
    // Calculate crew & estimated hours
    let crew = config.crewBase;
    if (currentSize > 2500) crew += 1;
    if (currentSize > 4000) crew += 1;

    const totalHoursNeeded = (currentSize / config.ratePerHourSqFt) + config.baseHours;
    const sessionHours = Math.max(2, Math.round((totalHoursNeeded / (crew * 0.75)) * 10) / 10);

    // Protocols checklist based on type
    let protocolEn = '';
    let protocolAr = '';

    if (currentType === 'apartment' || currentType === 'villa') {
      protocolEn = 'Marble floor pH-neutral polish, kitchen degreasing, bathroom grout sanitization, glazing wipe';
      protocolAr = 'تلميع رخام بمحاليل محايدة، إزالة دهون المطبخ، تعقيم ترويبة الحمام، تنظيف زجاج كامل';
    } else if (currentType === 'office') {
      protocolEn = 'Workstation electronics-safe dusting, conference suite detailing, pantry sterilization, waste segregation';
      protocolAr = 'تعقيم محطات العمل والالكترونيات، تجهيز قاعات الاجتماعات، تعقيم البوفيه، إدارة النفايات';
    } else {
      protocolEn = 'Deep interior closet scrubbing, appliance inside-out degreasing, silicone & paint splatter clearance, AC vent detailing';
      protocolAr = 'تنظيف الخزائن داخلياً، إزالة دهون الأجهزة بالكامل، إزالة السيليكون والدهان، تنظيف فتحات التكييف';
    }

    if (sizeDisplay) {
      sizeDisplay.textContent = currentSize.toLocaleString() + (isRTL ? ' قدم²' : ' sq ft');
    }
    if (durationDisplay) {
      durationDisplay.textContent = sessionHours + (isRTL ? ' ساعات تقريباً' : ' hours approx.');
    }
    if (crewDisplay) {
      crewDisplay.textContent = crew + (isRTL ? ' فنيين متخصصين' : ' vetted specialists');
    }
    if (protocolDisplay) {
      protocolDisplay.textContent = isRTL ? protocolAr : protocolEn;
    }

    // Update WhatsApp CTA prefill link
    if (whatsappBtn) {
      const typeName = isRTL ? config.nameAr : config.nameEn;
      const msg = isRTL
        ? `مرحباً بليسفول لخدمات التنظيف، قمت بحساب تقدير عبر الموقع:\n- نوع العقار: ${typeName}\n- المساحة: ${currentSize} قدم مربع\n- الفريق المقترح: ${crew} فنيين\n- المدة المتوقعة: ${sessionHours} ساعات\nأود تأكيد الحجز والأسعار الرسمية لموقعي.`
        : `Hello Blissful Cleaning Services,\n\nI configured an estimate on your website:\n- Property: ${typeName}\n- Size: ${currentSize} sq ft\n- Suggested Crew: ${crew} technicians\n- Estimated Time: ${sessionHours} hrs\n\nI would like to verify availability and confirm my booking.`;

      whatsappBtn.href = `https://wa.me/971547369321?text=${encodeURIComponent(msg)}`;
    }
  }

  typeButtons.forEach(btn => {
    btn.addEventListener('click', () => {
      typeButtons.forEach(b => b.classList.remove('is-active'));
      btn.classList.add('is-active');
      currentType = btn.getAttribute('data-property-type');
      updateEstimates();
    });
  });

  if (sizeSlider) {
    sizeSlider.addEventListener('input', (e) => {
      currentSize = parseInt(e.target.value, 10);
      updateEstimates();
    });
  }

  updateEstimates();
}
