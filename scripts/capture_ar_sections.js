const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const outDir = path.join(__dirname, '..', 'docs', 'screenshots', 'deboxed');

async function captureArSections() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto('http://127.0.0.1:3000/ar/index.html', { waitUntil: 'networkidle0' });
  await new Promise(r => setTimeout(r, 1500));

  // 1. Arabic Hero
  await page.screenshot({ path: path.join(outDir, 'ar-01-hero.png') });

  // 2. Arabic Standards
  const standards = await page.$('.benchmark-section');
  if (standards) await standards.screenshot({ path: path.join(outDir, 'ar-03-standards.png') });

  // 3. Arabic Services
  const services = await page.$('.services-section');
  if (services) await services.screenshot({ path: path.join(outDir, 'ar-04-services.png') });

  // 4. Arabic Areas
  const areas = await page.$('.areas-section');
  if (areas) await areas.screenshot({ path: path.join(outDir, 'ar-06-areas.png') });

  // 5. Arabic Dossier
  const dossier = await page.$('section[aria-labelledby="trust-heading"]');
  if (dossier) await dossier.screenshot({ path: path.join(outDir, 'ar-07-dossier.png') });

  await browser.close();
  console.log('Arabic section screenshots saved.');
}

captureArSections().catch(console.error);
