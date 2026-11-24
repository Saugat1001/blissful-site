const http = require('http');
const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const PORT = 3456;

// Simple static file server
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
      console.log(`Static server running on http://127.0.0.1:${PORT}`);
      resolve(server);
    });
  });
}

async function captureIteration(iterationNum = 1) {
  const server = await createServer();
  const screenshotDir = path.join(process.cwd(), 'docs', 'screenshots', `iter-${iterationNum}`);
  fs.mkdirSync(screenshotDir, { recursive: true });

  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const viewports = [
    { name: 'mobile', width: 390, height: 844, isMobile: true, hasTouch: true },
    { name: 'tablet', width: 768, height: 1024, isMobile: true, hasTouch: true },
    { name: 'desktop', width: 1440, height: 900, isMobile: false, hasTouch: false }
  ];

  const pages = ['index.html', 'services.html', 'about.html', 'gallery.html', 'contact.html', '404.html'];
  const results = {
    iteration: iterationNum,
    consoleErrors: [],
    screenshots: []
  };

  for (const pageName of pages) {
    for (const vp of viewports) {
      const page = await browser.newPage();
      await page.setViewport(vp);

      page.on('console', msg => {
        if (msg.type() === 'error') {
          results.consoleErrors.push({ page: pageName, text: msg.text() });
        }
      });
      page.on('pageerror', err => {
        results.consoleErrors.push({ page: pageName, text: err.message });
      });

      const url = `http://127.0.0.1:${PORT}/${pageName}`;
      await page.goto(url, { waitUntil: 'networkidle0' });

      // If mobile, test menu toggle
      if (vp.name === 'mobile' && pageName === 'index.html') {
        const toggle = await page.$('.nav-toggle');
        if (toggle) {
          await toggle.click();
          await new Promise(r => setTimeout(r, 400));
          const menuShot = path.join(screenshotDir, `index-mobile-menu.png`);
          await page.screenshot({ path: menuShot });
          results.screenshots.push(menuShot);
          // Close it again
          await toggle.click();
          await new Promise(r => setTimeout(r, 400));
        }
      }

      const shotPath = path.join(screenshotDir, `${pageName.replace('.html', '')}-${vp.name}.png`);
      await page.screenshot({ path: shotPath, fullPage: false });
      results.screenshots.push(shotPath);
      await page.close();
    }
  }

  await browser.close();
  server.close();

  console.log(`Captured ${results.screenshots.length} screenshots for iteration ${iterationNum}.`);
  console.log(`Console errors: ${results.consoleErrors.length}`);
  fs.writeFileSync(path.join(screenshotDir, 'results.json'), JSON.stringify(results, null, 2));
  return results;
}

if (require.main === module) {
  const iter = parseInt(process.argv[2] || '1', 10);
  captureIteration(iter).catch(console.error);
}

module.exports = { captureIteration };
