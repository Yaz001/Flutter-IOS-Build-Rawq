import os
from playwright.sync_api import sync_playwright,expect
BASE=os.environ.get('BASE_URL','http://127.0.0.1:8810/showcase/')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1440,'height':1050});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(BASE,wait_until='networkidle');expect(page.locator('#page-title')).to_have_text('صباح الراحة.')
 expect(page.locator('#home-metrics')).to_contain_text('195');expect(page.locator('#home-metrics')).to_contain_text('174.5')
 assert page.locator('#home-properties img').evaluate_all('(list)=>list.every(i=>i.complete&&i.naturalWidth>0)')
 page.get_by_role('button',name='شاهد جدول الحجوزات').click();expect(page.locator('#calendar button')).to_have_count(30)
 page.locator('[data-day="2026-11-10"]').click();expect(page.locator('#booking-list [data-booking]')).to_have_count(1)
 page.locator('#booking-list [data-booking]').click();expect(page.locator('#details-dialog')).to_be_visible();page.keyboard.press('Escape')
 page.locator('#property-filter').select_option('p2');page.locator('[data-day="2026-11-10"]').click();expect(page.locator('#no-bookings')).to_be_visible()
 page.locator('#property-filter').select_option('all');page.locator('#primary-action').click()
 page.locator('#entry-start').fill('2026-11-11');page.locator('#entry-end').fill('2026-11-13');page.locator('#entry-amount').fill('150');page.get_by_role('button',name='حفظ في العرض').click();expect(page.locator('#form-error')).to_contain_text('متداخل')
 page.locator('#entry-start').fill('2026-11-15');page.locator('#entry-end').fill('2026-11-17');page.get_by_role('button',name='حفظ في العرض').click();expect(page.locator('#entry-dialog')).not_to_be_visible();expect(page.locator('#booking-list [data-booking]')).to_have_count(4)
 page.reload(wait_until='networkidle');expect(page.locator('#booking-list [data-booking]')).to_have_count(4)
 page.get_by_role('button',name='المصاريف',exact=True).click();page.locator('#primary-action').click();page.locator('#entry-description').fill('تجهيز تجريبي');page.locator('#entry-amount').fill('10');page.get_by_role('button',name='حفظ في العرض').click();expect(page.locator('#expense-total')).to_contain_text('30.5')
 page.get_by_role('button',name='التقارير',exact=True).click();expect(page.locator('#report-metrics')).to_contain_text('164.5')
 with page.expect_download() as info:page.locator('#export-csv').click()
 download=info.value;assert download.suggested_filename=='rawq-demo-2026-11.csv'
 page.locator('#notifications-button').click();expect(page.locator('#notifications-dialog')).to_be_visible();page.keyboard.press('Escape')
 page.locator('.reset-demo').last.click();expect(page.locator('#report-metrics')).to_contain_text('174.5')
 page.get_by_role('button',name='الرئيسية',exact=True).click()
 for width in [360,390,768,1440]:
  page.set_viewport_size({'width':width,'height':900})
  for view in ['home','bookings','properties','expenses','reports']:
   page.goto(BASE+'#'+view,wait_until='networkidle');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(width,view)
 assert not errors,errors;b.close()
print('Rawq navigation, calendar filters, overlap prevention, booking/expense persistence, financial summaries, CSV export, reset, dialogs and 20 layout checks passed.')
