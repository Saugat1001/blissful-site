const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const outDir = path.join(__dirname, '..', 'docs', 'screenshots', 'deboxed');

async function captureSections() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto('http://127.0.0.1:3000/index.html', { waitUntil: 'networkidle0' });
  await new Promise(r => setTimeout(r, 1500));

  // 1. Hero
  await page.screenshot({ path: path.join(outDir, '01-hero.png') });

  // 2. Estimator
  const estimator = await page.$('.estimator-section');
  if (estimator) await estimator.screenshot({ path: path.join(outDir, '02-estimator.png') });

  // 3. Standards
  const standards = await page.$('.benchmark-section');
  if (standards) await standards.screenshot({ path: path.join(outDir, '03-standards.png') });

  // 4. Flagship Services
  const services = await page.$('.services-section');
  if (services) await services.screenshot({ path: path.join(outDir, '04-services.png') });

  // 5. Workflow Timeline
  const workflow = await page.$('.workflow-section');
  if (workflow) await workflow.screenshot({ path: path.join(outDir, '05-workflow.png') });

  // 6. Areas Hub
  const areas = await page.$('.areas-section');
  if (areas) await areas.screenshot({ path: path.join(outDir, '06-areas.png') });

  // 7. Dossier
  const dossier = await page.$('section[aria-labelledby="trust-heading"]');
  if (dossier) await dossier.screenshot({ path: path.join(outDir, '07-dossier.png') });

  await browser.close();
  console.log('Section screenshots saved.');
}

captureSections().catch(console.error);
