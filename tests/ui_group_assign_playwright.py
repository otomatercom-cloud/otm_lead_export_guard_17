import sys
from playwright.sync_api import sync_playwright
login,gid,target=sys.argv[1],sys.argv[2],sys.argv[3]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':800})
    pg.goto('http://localhost:8070/web/login?db=t1')
    pg.fill('input[name=login]',login); pg.fill('input[name=password]','Passw0rd!x'); pg.click('button[type=submit]')
    pg.wait_for_selector('.o_navbar', timeout=30000); pg.wait_for_timeout(2000)
    pg.goto(f'http://localhost:8070/web#model=res.groups&id={gid}&view_type=form'); pg.wait_for_selector('.o_form_view', timeout=20000); pg.wait_for_timeout(1500)
    pg.click('text=Add a line'); pg.wait_for_timeout(800)
    pg.wait_for_selector('.modal', timeout=8000); pg.wait_for_timeout(800); pg.screenshot(path='/tmp/rig/ui4a.png')
    pg.locator(f'.modal .o_data_row:has-text("{target}") .o-checkbox input').first.check(); pg.wait_for_timeout(500)
    pg.locator('.modal footer button.btn-primary').first.click(); pg.wait_for_timeout(1000)
    pg.click('.o_form_button_save'); pg.wait_for_timeout(2500)
    print(login,'-> dialog:', [t.strip()[:120] for t in pg.locator('.modal').all_inner_texts()], '| rows:', [t.strip() for t in pg.locator('.o_data_row').all_inner_texts()])
    b.close()
