import { chromium } from '@playwright/test';
import lighthouse from 'lighthouse';
import { spawn } from 'node:child_process';
import { mkdir, writeFile } from 'node:fs/promises';
import { setTimeout as sleep } from 'node:timers/promises';
const url = 'http://127.0.0.1:8766/demo/';
const server = spawn(process.env.STUDIO_PYTHON || (process.platform==='win32'?'py':'python3'),['-m','http.server','8766','--bind','127.0.0.1'],{stdio:'ignore'});
let browser;
let serverError;
server.on('error', e=>{serverError=e;});
try {
  let ready=false;
  for(let i=0;i<60;i++) {
    if(serverError) throw serverError;
    if(server.exitCode!==null) throw new Error('Audit server exited');
    try {const response=await fetch(url); if(response.ok){ready=true;break;}} catch {}
    await sleep(250);
  }
  if(!ready) throw new Error('Audit server unavailable');
  browser=await chromium.launch({channel:'chromium',headless:true,args:['--remote-debugging-port=9223']});
  await mkdir('audit-reports',{recursive:true});
  for(const mode of ['mobile','desktop']) {
    const config=mode==='desktop'?{extends:'lighthouse:default',settings:{formFactor:'desktop',screenEmulation:{mobile:false,width:1350,height:940,deviceScaleFactor:1,disabled:false},throttlingMethod:'simulate',throttling:{rttMs:40,throughputKbps:10240,cpuSlowdownMultiplier:1}}}:undefined;
    const result=await lighthouse(url,{port:9223,output:['html','json'],logLevel:'error',onlyCategories:['performance','accessibility','best-practices','seo']},config);
    if(!result || result.lhr.runtimeError) throw new Error(JSON.stringify(result?.lhr.runtimeError||'No Lighthouse result'));
    await writeFile(`audit-reports/lighthouse-${mode}.html`,result.report[0]);
    await writeFile(`audit-reports/lighthouse-${mode}.json`,result.report[1]);
    console.log(mode,JSON.stringify(Object.fromEntries(Object.entries(result.lhr.categories).map(([id,c])=>[id,c.score===null?null:Math.round(c.score*100)]))));
    console.log('Metrics:',JSON.stringify(Object.fromEntries(['first-contentful-paint','largest-contentful-paint','total-blocking-time','cumulative-layout-shift','speed-index'].map(id=>[id,result.lhr.audits[id]?.displayValue]))));
  }
} finally {try {if(browser) await browser.close();} finally {server.kill();}}
