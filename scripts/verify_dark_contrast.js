const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 });

  const outDir = path.join(__dirname, '..', 'tests', 'screenshots');
  if (!fs.existsSync(outDir)) {
    fs.mkdirSync(outDir, { recursive: true });
  }

  // 1. services.html in dark mode
  await page.goto('http://localhost:3000/services.html', { waitUntil: 'networkidle0' });
  await page.evaluate(() => {
    document.documentElement.setAttribute('data-theme', 'dark');
    localStorage.setItem('blissful-theme', 'dark');
  });
  await new Promise(r => setTimeout(r, 400));

  const faqSection = await page.evaluateHandle(() => {
    const headings = Array.from(document.querySelectorAll('h2'));
    const faqH2 = headings.find(h => h.textContent.includes('Practical Service Information'));
    return faqH2 ? faqH2.closest('section') : null;
  });

  if (faqSection && faqSection.asElement()) {
    await faqSection.asElement().screenshot({ path: path.join(outDir, 'dark_services_faq.png') });
    console.log('Saved dark_services_faq.png');
  }

  // 2. contact.html in dark mode
  await page.goto('http://localhost:3000/contact.html', { waitUntil: 'networkidle0' });
  await page.evaluate(() => {
    document.documentElement.setAttribute('data-theme', 'dark');
    localStorage.setItem('blissful-theme', 'dark');
  });
  await new Promise(r => setTimeout(r, 400));

  const contactGrid = await page.$('.contact-grid');
  if (contactGrid) {
    await contactGrid.screenshot({ path: path.join(outDir, 'dark_contact_grid.png') });
    console.log('Saved dark_contact_grid.png');
  }

  const quoteCard = await page.$('.quote-card');
  if (quoteCard) {
    await quoteCard.screenshot({ path: path.join(outDir, 'dark_contact_quote_card.png') });
    console.log('Saved dark_contact_quote_card.png');
  }

  // 3. Arabic services.html in dark mode
  await page.goto('http://localhost:3000/ar/services.html', { waitUntil: 'networkidle0' });
  await page.evaluate(() => {
    document.documentElement.setAttribute('data-theme', 'dark');
    localStorage.setItem('blissful-theme', 'dark');
  });
  await new Promise(r => setTimeout(r, 400));
  const arFaqSection = await page.evaluateHandle(() => {
    const headings = Array.from(document.querySelectorAll('h2'));
    const faqH2 = headings.find(h => h.textContent.includes('إجابات على استفساراتكم المتكررة'));
    return faqH2 ? faqH2.closest('section') : null;
  });
  if (arFaqSection && arFaqSection.asElement()) {
    await arFaqSection.asElement().screenshot({ path: path.join(outDir, 'dark_ar_services_faq.png') });
    console.log('Saved dark_ar_services_faq.png');
  }

  // 4. Arabic contact.html in dark mode
  await page.goto('http://localhost:3000/ar/contact.html', { waitUntil: 'networkidle0' });
  await page.evaluate(() => {
    document.documentElement.setAttribute('data-theme', 'dark');
    localStorage.setItem('blissful-theme', 'dark');
  });
  await new Promise(r => setTimeout(r, 400));
  const arQuoteCard = await page.$('.quote-card');
  if (arQuoteCard) {
    await arQuoteCard.screenshot({ path: path.join(outDir, 'dark_ar_contact_quote_card.png') });
    console.log('Saved dark_ar_contact_quote_card.png');
  }

  await browser.close();
  console.log('All dark mode screenshots captured successfully.');
})();
