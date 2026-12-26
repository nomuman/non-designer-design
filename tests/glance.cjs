const { test } = require('node:test');
const assert = require('node:assert/strict');
const { chromium } = require('playwright');
const { pathToFileURL } = require('node:url');
const { resolve } = require('node:path');
test('a reader can commit a recollection before seeing the original again', async () => {
  const browser = await chromium.launch();
  try {
    for (const locale of ['ja', 'en']) {
      const page = await browser.newPage({locale, offline:true, viewport:{width:320,height:620}});
      const errors = [];
      page.on('pageerror',e=>errors.push(e.message));
      await page.goto(pathToFileURL(resolve(__dirname,'../skills/non-designer-design/tools/glance.html')).href);
      await page.selectOption('#pace','0');
      await page.click('#start');
      assert.ok(await page.isVisible('#slide'));
      const original=await page.innerText('#sample');
      await page.click('#hide');
      await page.click('#lang');
      assert.ok(!await page.isVisible('#slide'));
      assert.ok(await page.isDisabled('#reveal'));
      await page.fill('#memory','<b>20</b> / ¥200,000');
      await page.click('#reveal');
      assert.equal(await page.innerText('#sample'),original);
      assert.equal(await page.textContent('#answer'),'<b>20</b> / ¥200,000');
      assert.equal(await page.locator('#answer b').count(),0);
      assert.ok(await page.isVisible('#slide'));
      assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
      await page.click('#clear');
      assert.equal(await page.inputValue('#memory'),'');
      assert.equal(await page.textContent('#answer'),'');
      await page.setInputFiles('#file',{name:'a.png',mimeType:'image/png',buffer:await page.screenshot()});
      await page.waitForSelector('#start:enabled');
      await page.selectOption('#pace','3');
      await page.click('#start');
      assert.ok(await page.isVisible('#image'));
      await page.waitForSelector('#memory:visible',{timeout:5000});
      assert.ok(!await page.isVisible('#image'));
      assert.deepEqual(errors,[]);
      await page.close();
    }
  } finally {await browser.close()}
});
