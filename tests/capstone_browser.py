from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content((root/'standalone.html').read_text());page.evaluate("location.hash='capstone'");page.locator('#cap-pair').click();assert '8.75' in page.locator('#cap-result').inner_text();page.locator('#cap-ai').click();assert '85.0%' in page.locator('#cap-metrics').inner_text();page.locator('[data-cap-done="0"]').check();assert '1 / 9' in page.locator('#cap-progress').inner_text();page.evaluate("location.hash='home'");page.evaluate("location.hash='capstone'");assert page.locator('[data-cap-done="0"]').is_checked();assert not errors,errors;print('PASS capstone calculations, navigation, in-session state');b.close()
