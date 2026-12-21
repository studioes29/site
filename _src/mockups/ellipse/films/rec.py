import asyncio, sys
from playwright.async_api import async_playwright
# usage : rec.py <page.html> <dossier des images> <nombre d'images>
async def m():
    page, out, n = sys.argv[1], sys.argv[2], int(sys.argv[3]); fps = 30
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1280, 'height': 800})
        await pg.goto('file://' + page); await pg.wait_for_timeout(1500)
        for i in range(n):
            await pg.evaluate(f'rendu({i / fps})')
            await pg.screenshot(path=f'{out}/{i:04d}.jpg', type='jpeg', quality=92)
        await b.close()
asyncio.run(m())
