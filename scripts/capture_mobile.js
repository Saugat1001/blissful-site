const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const outDir = path.join(__dirname, '..', 'docs', 'screenshots', 'deboxed');

async function captureMobile() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 390, height: 844, isMobile: true, hasTouch: true });
  await page.goto('http://127.0.0.1:3000/index.html', { waitUntil: 'networkidle0' });
  await new Promise(r => setTimeout(r, 1500));

  // 1. Mobile Hero
  await page.screenshot({ path: path.join(outDir, 'mob-01-hero.png') });

  // 2. Mobile Standards
  const standards = await page.$('.benchmark-section');
  if (standards) await standards.screenshot({ path: path.join(outDir, 'mob-03-standards.png') });

  // 3. Mobile Flagship Services
  const services = await page.$('.services-section');
  if (services) await services.screenshot({ path: path.join(outDir, 'mob-04-services.png') });

  await browser.close();
  console.log('Mobile section screenshots saved.');
}

captureMobile().catch(console.error);
