import { chromium, webkit } from 'playwright-core';
const CH = process.env.CHROME;
const b = await chromium.launch({ executablePath: CH });
console.log('chromium', b.version()); await b.close();
try { const w = await webkit.launch(); console.log('webkit', w.version()); await w.close(); } catch (e) { console.log('webkit no:', e.message.split('\n')[0]); }
