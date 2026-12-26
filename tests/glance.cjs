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

test('the reader starts the clock and sees the author’s request only after recall', async t => {
  const browser = await chromium.launch();
  t.after(() => browser.close());
  for (const locale of ['ja','en']) {
    const page=await browser.newPage({locale,offline:true,viewport:{width:320,height:640}});
    page.setDefaultTimeout(3500);
    await page.goto(pathToFileURL(resolve(__dirname,'../skills/non-designer-design/tools/glance.html')).href);
    await page.click('summary');
    for (const [pace, description] of [['0', locale==='ja' ? /いま隠す/ : /Hide now/], ['8', /8/]]) {
      await page.selectOption('#pace',pace);
      await page.fill('#intent','Author');
      await page.click('#start');
      assert.match(await page.innerText('#timing'),description);
      assert.equal(await page.getAttribute('#ready','aria-describedby'),'timing');
      assert.ok(!(await page.innerText('body')).includes('Author'));
      await page.click('#clear');
      await page.click('summary');
    }
    await page.selectOption('#pace','3');
    const goal='<b>Approve ¥200,000</b>';
    await page.fill('#intent',goal);
    await page.locator('#start').press('Enter');
    assert.ok(await page.isVisible('#handoff'));
    assert.ok(!await page.isVisible('#slide'));
    await page.click('#lang');
    assert.match(await page.innerText('#timing'),locale==='ja' ? /3 seconds/ : /3秒/);
    await page.locator('#ready').press('Enter');
    assert.ok(await page.isVisible('#slide'));
    await page.click('#hide');
    assert.ok(!await page.isVisible('#intention'));
    assert.ok(!(await page.innerText('body')).includes(goal));
    await page.fill('#memory','Review November');
    await page.click('#reveal');
    assert.equal(await page.innerText('#intention'),goal);
    assert.equal(await page.innerText('#answer'),'Review November');
    await page.click('#clear');
    assert.equal(await page.inputValue('#intent'),'');
    assert.equal(await page.textContent('#intention'),'');
    await page.click('#start');
    assert.ok(await page.isVisible('#slide'));
    await page.close();
  }
});
