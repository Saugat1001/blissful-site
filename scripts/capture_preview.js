const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const outDir = path.join(process.cwd(), 'docs', 'screenshots', 'live-preview');
fs.mkdirSync(outDir, { recursive: true });

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900 });

  // 1. English Homepage
  await page.goto('http://localhost:3000/index.html', { waitUntil: 'networkidle0' });
  await page.screenshot({ path: path.join(outDir, '01-en-hero.png') });
  console.log('✓ Captured EN Homepage');

  // Scroll to Scope Estimator
  const estimator = await page.$('#scope-estimator');
  if (estimator) {
    await estimator.scrollIntoView();
    await new Promise(r => setTimeout(r, 600));
    await page.screenshot({ path: path.join(outDir, '02-en-scope-estimator.png') });
    console.log('✓ Captured EN Scope Estimator');
  }

  // 2. Arabic Homepage
  await page.goto('http://localhost:3000/ar/index.html', { waitUntil: 'networkidle0' });
  await page.screenshot({ path: path.join(outDir, '03-ar-hero.png') });
  console.log('✓ Captured AR Homepage');

  // Scroll to Arabic Estimator
  const arEstimator = await page.$('#scope-estimator');
  if (arEstimator) {
    await arEstimator.scrollIntoView();
    await new Promise(r => setTimeout(r, 600));
    await page.screenshot({ path: path.join(outDir, '04-ar-scope-estimator.png') });
    console.log('✓ Captured AR Scope Estimator');
  }

  await browser.close();
  console.log('All live screenshots captured successfully.');
})();
