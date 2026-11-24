const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const outDir = path.join(process.cwd(), 'docs', 'screenshots', 'cursor-test');
fs.mkdirSync(outDir, { recursive: true });

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900 });

  await page.goto('http://localhost:3000/index.html', { waitUntil: 'networkidle0' });

  // Move mouse to center
  await page.mouse.move(720, 450);
  await new Promise(r => setTimeout(r, 200));

  // Verify elements exist
  const gleam = await page.$('.custom-cursor-gleam');
  const droplet = await page.$('.custom-cursor-droplet');
  console.log('✓ Gleam element created:', gleam !== null);
  console.log('✓ Droplet element created:', droplet !== null);

  // Hover over primary CTA button
  const ctaBtn = await page.$('.btn-primary');
  const btnBox = await ctaBtn.boundingBox();
  await page.mouse.move(btnBox.x + btnBox.width / 2, btnBox.y + btnBox.height / 2);
  await new Promise(r => setTimeout(r, 300));

  const isGleamHovering = await page.$eval('.custom-cursor-gleam', el => el.classList.contains('is-hovering'));
  const isDropletHovering = await page.$eval('.custom-cursor-droplet', el => el.classList.contains('is-hovering'));
  console.log('✓ Gleam is-hovering active:', isGleamHovering);
  console.log('✓ Droplet is-hovering active:', isDropletHovering);

  // Move to open area and click to trigger water ripple
  await page.mouse.move(720, 200);
  await page.mouse.down();
  await page.mouse.up();
  const ripple = await page.$('.cursor-water-ripple');
  console.log('✓ Water ripple created on click:', ripple !== null);

  await page.screenshot({ path: path.join(outDir, 'cursor-hover-ripple.png') });
  console.log('✓ Captured cursor hover & ripple screenshot.');

  await browser.close();
  console.log('Cursor test completed successfully.');
})();
