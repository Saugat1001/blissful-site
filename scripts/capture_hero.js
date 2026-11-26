const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const outDir = path.join(process.cwd(), 'docs', 'screenshots', 'coolfix-review');
fs.mkdirSync(outDir, { recursive: true });

async function capture() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  // 1. Desktop English Light
  await page.setViewport({ width: 1440, height: 950, deviceScaleFactor: 1 });
  await page.goto('http://127.0.0.1:3000/index.html', { waitUntil: 'networkidle0' });
  await page.screenshot({ path: path.join(outDir, 'hero-desktop-light.png') });

  // 2. Desktop English Dark
  await page.click('.theme-toggle-btn');
  await new Promise(r => setTimeout(r, 400));
  await page.screenshot({ path: path.join(outDir, 'hero-desktop-dark.png') });

  // 3. Mobile English Light
  await page.click('.theme-toggle-btn'); // back to light
  await page.setViewport({ width: 390, height: 844, isMobile: true, hasTouch: true });
  await page.reload({ waitUntil: 'networkidle0' });
  await page.screenshot({ path: path.join(outDir, 'hero-mobile-light.png') });

  // 4. Desktop Arabic Light
  await page.setViewport({ width: 1440, height: 950, deviceScaleFactor: 1 });
  await page.goto('http://127.0.0.1:3000/ar/index.html', { waitUntil: 'networkidle0' });
  await page.screenshot({ path: path.join(outDir, 'hero-desktop-ar.png') });

  await browser.close();
  console.log('Hero screenshots captured in docs/screenshots/coolfix-review/');
}

capture().catch(err => {
  console.error(err);
  process.exit(1);
});
