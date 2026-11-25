const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const outDir = path.join(__dirname, '..', 'docs', 'screenshots', 'deboxed');
fs.mkdirSync(outDir, { recursive: true });

async function capture() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  // Desktop 1440px
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto('http://127.0.0.1:3000/index.html', { waitUntil: 'networkidle0' });
  await page.screenshot({ path: path.join(outDir, 'en-index-full.png'), fullPage: true });

  // Arabic Desktop 1440px
  await page.goto('http://127.0.0.1:3000/ar/index.html', { waitUntil: 'networkidle0' });
  await page.screenshot({ path: path.join(outDir, 'ar-index-full.png'), fullPage: true });

  // Mobile 390px
  await page.setViewport({ width: 390, height: 844, isMobile: true, hasTouch: true });
  await page.goto('http://127.0.0.1:3000/index.html', { waitUntil: 'networkidle0' });
  await page.screenshot({ path: path.join(outDir, 'en-mobile-full.png'), fullPage: true });

  await browser.close();
  console.log('Screenshots saved to docs/screenshots/deboxed/');
}

capture().catch(err => {
  console.error(err);
  process.exit(1);
});
