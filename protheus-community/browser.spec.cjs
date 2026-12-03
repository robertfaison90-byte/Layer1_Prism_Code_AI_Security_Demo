const { test, expect } = require('@playwright/test');
const labels = ['Artifact integrity','Data distribution','Execution budget','Human authorization'];
for (const width of [360, 1280]) {
  test('all scenarios and reset at width '+width, async ({page}) => {
    await page.setViewportSize({width,height:800});
    const errors=[];
    page.on('pageerror', e=>errors.push(e.message));
    page.on('console', m=>{if(m.type()==='error') errors.push(m.text());});
    await page.goto('http://127.0.0.1:8765/index.html');
    for(const s of [0,1,2,3,4,0,4,0]){
      await page.locator('#scenario').selectOption({index:s});
      await page.getByRole('button',{name:'Run assessment'}).click();
      await expect(page.locator('#decision')).toHaveText(s===0?'ALLOW':'HOLD');
      await expect(page.locator('#checks li')).toHaveText(labels.map((l,i)=>l+': '+(s===i+1?'FLAG':'PASS')));
      expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
    }
    expect(errors).toEqual([]);
  });
}
