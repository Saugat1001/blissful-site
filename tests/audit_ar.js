const http = require('http');
const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');
const lighthouse = require('lighthouse').default || require('lighthouse');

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
      console.log(`Arabic audit server running on http://127.0.0.1:${PORT}`);
      resolve(server);
    });
  });
}

async function runArabicAudit() {
  const server = await createServer();
  const screenshotDir = path.join(process.cwd(), 'docs', 'screenshots', 'iter-ar');
  fs.mkdirSync(screenshotDir, { recursive: true });

  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--remote-debugging-port=9223', '--no-sandbox', '--disable-setuid-sandbox']
  });

  const viewports = [
    { name: 'mobile', width: 390, height: 844, isMobile: true, hasTouch: true },
    { name: 'tablet', width: 768, height: 1024, isMobile: true, hasTouch: true },
    { name: 'desktop', width: 1440, height: 900, isMobile: false, hasTouch: false }
  ];

  const arPages = ['ar/index.html', 'ar/services.html', 'ar/about.html', 'ar/gallery.html', 'ar/contact.html', 'ar/404.html'];
  const results = {
    consoleErrors: [],
    screenshots: []
  };

  for (const pageName of arPages) {
    for (const vp of viewports) {
      const page = await browser.newPage();
      await page.setViewport(vp);

      page.on('console', msg => {
        if (msg.type() === 'error') {
          results.consoleErrors.push({ page: pageName, text: msg.text() });
        }
      });
      page.on('response', res => {
        if (res.status() >= 400) {
          results.consoleErrors.push({ page: pageName, text: `HTTP ${res.status()}: ${res.url()}` });
        }
      });
      page.on('pageerror', err => {
        results.consoleErrors.push({ page: pageName, text: err.message });
      });

      const url = `http://127.0.0.1:${PORT}/${pageName}`;
      await page.goto(url, { waitUntil: 'networkidle0' });

      const baseName = pageName.replace('/', '-').replace('.html', '');
      const shotPath = path.join(screenshotDir, `${baseName}-${vp.name}.png`);
      await page.screenshot({ path: shotPath, fullPage: vp.name === 'desktop' });
      results.screenshots.push(shotPath);

      // Mobile menu test on ar/index.html
      if (vp.name === 'mobile' && pageName === 'ar/index.html') {
        const toggle = await page.$('.nav-toggle');
        if (toggle) {
          await toggle.click();
          await new Promise(r => setTimeout(r, 400));
          const menuShot = path.join(screenshotDir, `ar-index-mobile-menu.png`);
          await page.screenshot({ path: menuShot });
          results.screenshots.push(menuShot);
          await toggle.click();
        }
      }

      await page.close();
    }
  }

  console.log(`Captured ${results.screenshots.length} screenshots. Console errors:`, results.consoleErrors);

  // Run Lighthouse on ar/index.html
  console.log('Running Lighthouse on ar/index.html...');
  const lhResult = await lighthouse(`http://127.0.0.1:${PORT}/ar/index.html`, {
    port: 9223,
    output: 'json',
    logLevel: 'error',
    onlyCategories: ['performance', 'accessibility', 'best-practices', 'seo'],
    formFactor: 'mobile',
    screenEmulation: {
      mobile: true,
      width: 390,
      height: 844,
      deviceScaleFactor: 2.75,
      disabled: false
    },
    throttlingMethod: 'simulate',
    throttling: {
      rttMs: 150,
      throughputKbps: 1638.4,
      cpuSlowdownMultiplier: 4
    }
  });

  const scores = {
    performance: Math.round(lhResult.lhr.categories.performance.score * 100),
    accessibility: Math.round(lhResult.lhr.categories.accessibility.score * 100),
    bestPractices: Math.round(lhResult.lhr.categories['best-practices'].score * 100),
    seo: Math.round(lhResult.lhr.categories.seo.score * 100)
  };

  console.log('Arabic Lighthouse Scores:', JSON.stringify(scores, null, 2));

  // Collect failing audit titles if any
  const failedAudits = [];
  for (const [key, audit] of Object.entries(lhResult.lhr.audits)) {
    if (audit.score !== null && audit.score < 1 && audit.scoreDisplayMode !== 'informative' && audit.scoreDisplayMode !== 'manual') {
      failedAudits.push({ id: key, title: audit.title, score: audit.score, details: audit.displayValue || '' });
    }
  }
  console.log('Failed Audits count:', failedAudits.length);
  if (failedAudits.length > 0) {
    console.log('Top issues:', failedAudits.slice(0, 8));
  }

  await browser.close();
  server.close();
}

runArabicAudit().catch(console.error);
