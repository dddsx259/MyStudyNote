const { app, BrowserWindow } = require('electron');
const fs = require('fs');
const path = require('path');
app.disableHardwareAcceleration();
app.whenReady().then(async () => {
  const job = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  for (const j of job) {
    const win = new BrowserWindow({ show: false, width: 900, height: 1200, webPreferences: { offscreen: false } });
    await win.loadFile(j.html);
    await win.webContents.executeJavaScript(`new Promise(r => { const t = setInterval(() => { if (window.__MATH_READY__) { clearInterval(t); r(true); } }, 100); setTimeout(() => { clearInterval(t); r(false); }, 30000); })`);
    const pdf = await win.webContents.printToPDF({
      pageSize: 'A4', printBackground: true, displayHeaderFooter: true,
      headerTemplate: `<div style="font-size:7px;width:100%;text-align:center;color:#666;font-family:-apple-system;">${j.title}</div>`,
      footerTemplate: `<div style="font-size:8px;width:100%;text-align:center;color:#555;font-family:-apple-system;">第 <span class="pageNumber"></span> / <span class="totalPages"></span> 页</div>`,
      margins: { top: 0.55, bottom: 0.6, left: 0.5, right: 0.5 }
    });
    fs.writeFileSync(j.pdf, pdf);
    console.log('OK', path.basename(j.pdf), pdf.length);
    win.destroy();
  }
  app.quit();
}).catch(e => { console.error('ERR', e); app.exit(1); });
