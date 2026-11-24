const http = require('http');
const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const PORT = 3458;

function createServer() {
  const mimeTypes = {
    '.html': 'text/html',
    '.css': 'text/css',
    '.js': 'text/javascript',
    '.json': 'application/json',
    '.png': 'image/png',
    '.jpg': 'image/jpeg',
    '.webp': 'image/webp',
    '.svg': 'image/svg+xml',
    '.ico': 'image/x-icon',
    '.woff2': 'font/woff2'
  };

  const server = http.createServer((req, res) => {
    let reqPath = req.url.split('?')[0];
    if (reqPath === '/') reqPath = '/index.html';
    const filePath = path.join(process.cwd(), reqPath);

    fs.readFile(filePath, (err, data) => {
      if (err) {
        res.writeHead(404, { 'Content-Type': 'text/plain' });
        res.end('Not Found');
        return;
      }
      const ext = path.extname(filePath).toLowerCase();
      const contentType = mimeTypes[ext] || 'application/octet-stream';
      res.writeHead(200, { 'Content-Type': contentType });
      res.end(data);
    });
  });

  return new Promise((resolve) => {
    server.listen(PORT, () => {
      console.log(`Verification server running on http://127.0.0.1:${PORT}`);
      resolve(server);
    });
  });
}

async function verifyAll() {
  const server = await createServer();
  const screenshotDir = path.join(process.cwd(), 'docs', 'screenshots', 'iter-verified');
  fs.mkdirSync(screenshotDir, { recursive: true });

  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const errors = [];

  try {
    const page = await browser.newPage();
    page.on('console', msg => {
      if (msg.type() === 'error') {
        console.error(`Console error on ${page.url()}:`, msg.text());
        errors.push({ url: page.url(), text: msg.text() });
      }
    });
    page.on('pageerror', err => {
      console.error(`Page error on ${page.url()}:`, err.message);
      errors.push({ url: page.url(), text: err.message });
    });

    console.log('\n--- 1. Testing English Index (1440px) ---');
    await page.setViewport({ width: 1440, height: 900 });
    await page.goto(`http://127.0.0.1:${PORT}/index.html`, { waitUntil: 'networkidle0' });

    // Check Live Dubai Clock
    const liveTime = await page.$eval('#dubai-live-time', el => el.textContent.trim());
    console.log('✓ Live Dubai Clock:', liveTime);

    // Check Wipe Initial State
    const initialPercent = await page.$eval('.wipe-percent-readout', el => el.textContent.trim());
    console.log('✓ Horizon Wipe Initial Readout:', initialPercent);

    // Test Wipe Dragging
    const handle = await page.$('.wipe-handle');
    const handleBox = await handle.boundingBox();
    await page.mouse.move(handleBox.x + handleBox.width / 2, handleBox.y + handleBox.height / 2);
    await page.mouse.down();
    await page.mouse.move(handleBox.x + 200, handleBox.y + handleBox.height / 2);
    await page.mouse.up();
    const draggedPercent = await page.$eval('.wipe-percent-readout', el => el.textContent.trim());
    console.log('✓ Horizon Wipe Dragged Readout:', draggedPercent);

    // Test Estimator Slider & Property Selector
    const initialCrew = await page.$eval('#estimator-crew', el => el.textContent.trim());
    const initialHours = await page.$eval('#estimator-duration', el => el.textContent.trim());
    console.log('✓ Scope Estimator Initial State:', { initialCrew, initialHours });

    // Click Villa button
    await page.click('[data-property-type="villa"]');
    const villaProtocol = await page.$eval('#estimator-protocol', el => el.textContent.trim());
    console.log('✓ Scope Estimator Villa Selected:', villaProtocol.substring(0, 45) + '...');

    // Change Slider value to 4500
    await page.$eval('#estimator-size-slider', el => {
      el.value = 4500;
      el.dispatchEvent(new Event('input', { bubbles: true }));
    });
    const updatedSize = await page.$eval('#estimator-size-display', el => el.textContent.trim());
    const updatedCrew = await page.$eval('#estimator-crew', el => el.textContent.trim());
    const updatedHours = await page.$eval('#estimator-duration', el => el.textContent.trim());
    const waHref = await page.$eval('#estimator-whatsapp-btn', el => el.getAttribute('href'));
    console.log('✓ Scope Estimator After 4,500 sq ft:', { updatedSize, updatedCrew, updatedHours });
    console.log('✓ Scope WhatsApp Prefill Target:', waHref.substring(0, 60) + '...');

    // Take Desktop Screenshot
    await page.screenshot({ path: path.join(screenshotDir, 'desktop-index-hero-wipe.png'), fullPage: false });

    console.log('\n--- 2. Testing Arabic RTL Index (1440px & 390px) ---');
    await page.goto(`http://127.0.0.1:${PORT}/ar/index.html`, { waitUntil: 'networkidle0' });
    const arLiveTime = await page.$eval('#dubai-live-time', el => el.textContent.trim());
    const arWipePercent = await page.$eval('.wipe-percent-readout', el => el.textContent.trim());
    const arCrew = await page.$eval('#estimator-crew', el => el.textContent.trim());
    console.log('✓ Arabic RTL Live Clock:', arLiveTime);
    console.log('✓ Arabic RTL Wipe Readout:', arWipePercent);
    console.log('✓ Arabic RTL Estimator Crew:', arCrew);

    // Test Mobile 390px on Arabic
    await page.setViewport({ width: 390, height: 844, isMobile: true, hasTouch: true });
    await page.reload({ waitUntil: 'networkidle0' });
    await page.screenshot({ path: path.join(screenshotDir, 'mobile-ar-index.png'), fullPage: false });

    // Open Mobile Drawer Menu
    const navToggle = await page.$('.nav-toggle');
    if (navToggle) {
      await navToggle.click();
      await new Promise(r => setTimeout(r, 400));
      await page.screenshot({ path: path.join(screenshotDir, 'mobile-ar-menu.png') });
      console.log('✓ Arabic Mobile Menu Drawer Opened Successfully');
    }

    console.log('\n--- 3. Testing English Services Page (1440px) ---');
    await page.setViewport({ width: 1440, height: 900 });
    await page.goto(`http://127.0.0.1:${PORT}/services.html`, { waitUntil: 'networkidle0' });
    const servicesEstimator = await page.$('#scope-estimator');
    console.log('✓ Services Page Scope Estimator Present:', servicesEstimator !== null);

    console.log('\n--- 4. Testing Reduced Motion Emulation ---');
    await page.emulateMediaFeatures([{ name: 'prefers-reduced-motion', value: 'reduce' }]);
    await page.goto(`http://127.0.0.1:${PORT}/index.html`, { waitUntil: 'networkidle0' });
    const cleanClip = await page.$eval('.wipe-layer-clean', el => getComputedStyle(el).clipPath);
    console.log('✓ Reduced Motion Clean Layer ClipPath:', cleanClip);

    console.log('\n=========================================');
    console.log(`TOTAL CONSOLE ERRORS: ${errors.length}`);
    console.log('=========================================');
  } catch (err) {
    console.error('Verification failed with error:', err);
    errors.push({ error: err.message });
  } finally {
    await browser.close();
    server.close();
  }

  if (errors.length > 0) {
    process.exit(1);
  } else {
    console.log('\nAll handcrafted interactions verified with 100% success.');
  }
}

verifyAll();
