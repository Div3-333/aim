"""Optional smoke test after building the atlas."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as w:
    browser = w.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'))
    page = browser.new_page(viewport={'width': 380, 'height': 790})
    errors = []
    page.on('pageerror', lambda err: errors.append(str(err)))
    page.goto((Path(__file__).resolve().parents[1]/'dist/Grammar-Atlas.html').as_uri())
    page.get_by_text('Aleut · visibility',exact=True).click(timeout=5000)
    assert 'present' in page.locator('article aside').inner_text()
    for tab in range(5):
        page.evaluate(f'page({tab})')
        assert page.evaluate('document.body.scrollWidth') <= 380
    page.evaluate("page(2,'GB058')")
    assert 'Telugu · Unknown' in page.locator('article').inner_text()
    assert 'Zulu · No row' in page.locator('article').inner_text()
    page.evaluate("page(3,'+nasal')")
    assert page.locator('article').count()
    page.evaluate("page(2,'139A')")
    assert page.evaluate("Object.keys(F).every(k => feature(k).length > 0)")
    assert not errors, errors
    browser.close()
    print('Browser smoke test passed')
