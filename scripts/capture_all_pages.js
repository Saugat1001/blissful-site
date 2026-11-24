const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const outDir = path.join(__dirname, '..', 'docs', 'screenshots', 'deboxed');
if (!fs.existsSync(outDir)) {
  fs.mkdirSync(outDir, { recursive: true });
}

const pages = [
  { name: 'index-desktop-hero', url: 'http://127.0.0.1:3000/index.html', width: 1440, height: 900, scroll: 0 },
  { name: 'index-desktop-wipe-services', url: 'http://127.0.0.1:3000/index.html', width: 1440, height: 900, scroll: 1100 },
  { name: 'index-desktop-estimator', url: 'http://127.0.0.1:3000/index.html', width: 1440, height: 900, scroll: 2200 },
  { name: 'index-mobile-hero', url: 'http://127.0.0.1:3000/index.html', width: 390, height: 844, scroll: 0 },
  { name: 'services-desktop', url: 'http://127.0.0.1:3000/services.html', width: 1440, height: 900, scroll: 300 },
  { name: 'services-mobile', url: 'http://127.0.0.1:3000/services.html', width: 390, height: 844, scroll: 300 },
  { name: 'about-desktop', url: 'http://127.0.0.1:3000/about.html', width: 1440, height: 900, scroll: 200 },
  { name: 'contact-desktop', url: 'http://127.0.0.1:3000/contact.html', width: 1440, height: 900, scroll: 200 },
  { name: 'gallery-desktop', url: 'http://127.0.0.1:3000/gallery.html', width: 1440, height: 900, scroll: 150 },
  { name: 'ar-services-desktop', url: 'http://127.0.0.1:3000/ar/services.html', width: 1440, height: 900, scroll: 300 }
];

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  for (const p of pages) {
    const page = await browser.newPage();
    await page.setViewport({ width: p.width, height: p.height, deviceScaleFactor: 2 });
    await page.goto(p.url, { waitUntil: 'networkidle0' });
    if (p.scroll > 0) {
      await page.evaluate((s) => window.scrollTo(0, s), p.scroll);
    }
    await page.evaluate(() => new Promise(r => setTimeout(r, 600)));
    
    const screenshotPath = path.join(outDir, `${p.name}.png`);
    await page.screenshot({ path: screenshotPath });
    console.log(`Saved: ${p.name}.png`);
    await page.close();
  }

  await browser.close();
  console.log('All de-boxed screenshots successfully captured.');
})();
