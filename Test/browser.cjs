// Optional UI regression test. The report itself requires no packages or server.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('playwright');

const root = path.join(__dirname, '..');
const source = fs.readFileSync(path.join(root,'data/source/campus_store_raw.csv'),'utf8').trim().split(/\r?\n/);
const num = (n,d=0) => n.toLocaleString('en-IN',{minimumFractionDigits:d,maximumFractionDigits:d});
const lines = ['category,week,rows,visits,orders,gross_inr,returns,conversion,aov_inr,return_rate,result'];

async function run(){
  const browser = await chromium.launch({channel:process.env.BROWSER_CHANNEL || 'chrome',headless:true});
  try {
    const page = await browser.newPage({viewport:{width:1440,height:960},acceptDownloads:true});
    const errors=[];
    page.on('pageerror',e=>errors.push(e.message));
    await page.goto(pathToFileURL(path.join(root,'Build/dashboard.html')).href);
    const read = selector=>page.locator(selector).innerText();
    const checkBounds = async()=>{
      const faults=await page.evaluate(()=>{
        const list=[];
        if(document.documentElement.scrollWidth>window.innerWidth) list.push('horizontal page scroll');
        for(const item of document.querySelectorAll('.plot text')){
          const r=item.getBoundingClientRect(),svg=item.ownerSVGElement.getBoundingClientRect();
          if(r.left<svg.left-1||r.right>svg.right+1||r.top<svg.top-1||r.bottom>svg.bottom+1)
            list.push('clipped chart label '+item.textContent);
        }
        return list;
      });
      assert.deepEqual(faults,[]);
    };
    for(const category of ['All','Books','Stationery','Accessories']){
      await page.selectOption('#category',category);
      for(let week=0;week<=4;week++){
        await page.click('[data-week="'+week+'"]');
        const records=source.slice(1).filter(line=>{
          const [w,c]=line.split(',');
          return (!week||+w===week)&&(category==='All'||c===category);
        });
        const [v,o,g,r]=[2,3,4,5].map(i=>records.reduce((s,line)=>s+Number(line.split(',')[i]),0));
        const conv=num(o/v*100,2)+'%',aov=num(g/o,2),rate=num(r/o*100,2)+'%';
        assert.equal(await read('#gross'),'₹'+num(g));
        assert.equal(await read('#conv'),conv);
        assert.equal(await read('#rate'),rate);
        assert.equal(await read('#aov'),'₹'+aov+' average order value');
        assert.equal(await read('#orders'),num(o)+' orders from '+num(v)+' visits');
        assert.equal(await read('#returns'),num(r)+' returns across '+num(o)+' orders');
        assert.equal(await page.locator('#records tr').count(),records.length);
        assert.equal(await page.locator('.plot svg').count(),3);
        assert.equal(await page.locator('[aria-pressed=true]').getAttribute('data-week'),String(week));
        await checkBounds();
        lines.push([category,week||'All',records.length,v,o,g,r,conv,aov,rate,'Pass'].join(','));
      }
    }
    const [download]=await Promise.all([page.waitForEvent('download'),page.click('#download')]);
    assert.deepEqual(fs.readFileSync(await download.path(),'utf8').trim().split(/\r?\n/),
                     [source[0],'4,Accessories,240,24,9600,6']);
    await page.click('#reset');
    assert.equal(await read('#gross'),'₹80,550');
    assert.equal(await page.locator('#records tr').count(),12);
    await checkBounds();
    if(process.argv.includes('--record')){
      await page.screenshot({path:path.join(root,'Final/dashboard-preview.png'),fullPage:true});
    }
    await page.setViewportSize({width:390,height:844});
    await checkBounds();
    await page.selectOption('#category','Books');
    await page.click('[data-week="4"]');
    assert.equal(await read('#conv'),'10.00%');
    await checkBounds();
    assert.deepEqual(errors,[]);
    if(process.argv.includes('--record')){
      fs.writeFileSync(path.join(__dirname,'browser-results.csv'),lines.join('\n')+'\n');
    }
    console.log('Browser '+browser.version()+'. Passed all 20 filter combinations, download, reset, chart bounds and mobile layout.');
  } finally {
    await browser.close();
  }
}
run().catch(e=>{console.error(e);process.exitCode=1;});
