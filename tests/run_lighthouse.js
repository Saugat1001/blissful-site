const puppeteer = require('puppeteer-core');
const lighthouse = require('lighthouse').default || require('lighthouse');
const http = require('http');
const fs = require('fs');
const path = require('path');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const PORT = 3457;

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
      resolve(server);
    });
  });
}

async function runAudit(targetUrl = `http://127.0.0.1:${PORT}/index.html`) {
  const server = await createServer();
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--remote-debugging-port=9222', '--no-sandbox', '--disable-setuid-sandbox']
  });

  try {
    const runnerResult = await lighthouse(targetUrl, {
      port: 9222,
      output: 'json',
      logLevel: 'error',
      onlyCategories: ['performance', 'accessibility', 'best-practices', 'seo'],
    });

    const report = runnerResult.lhr;
    const scores = {
      performance: Math.round((report.categories.performance?.score || 0) * 100),
      accessibility: Math.round((report.categories.accessibility?.score || 0) * 100),
      bestPractices: Math.round((report.categories['best-practices']?.score || 0) * 100),
      seo: Math.round((report.categories.seo?.score || 0) * 100),
    };

    console.log('Lighthouse Scores:', JSON.stringify(scores));

    // Log failing audits
    for (const [id, cat] of Object.entries(report.categories)) {
      const failing = cat.auditRefs
        .filter(ref => report.audits[ref.id] && report.audits[ref.id].score !== null && report.audits[ref.id].score < 0.9)
        .map(ref => ({
          id: ref.id,
          title: report.audits[ref.id].title,
          score: report.audits[ref.id].score,
          items: report.audits[ref.id].details?.items || []
        }));
      if (failing.length > 0) {
        console.log(`Failing in ${cat.title}:`, JSON.stringify(failing, null, 2));
      }
    }
    await browser.close();
    server.close();
    return scores;
  } catch (err) {
    console.error('Lighthouse audit error:', err);
    await browser.close();
    server.close();
    throw err;
  }
}

if (require.main === module) {
  runAudit().catch(console.error);
}

module.exports = { runAudit };
