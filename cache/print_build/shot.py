import os
from playwright.sync_api import sync_playwright
BUILD="/Users/dddsx259/work/My Study Notes/cache/print_build"
CHROME=os.path.join(BUILD,"chrome","chrome-mac-arm64","Google Chrome for Testing.app","Contents","MacOS","Google Chrome for Testing")
html=os.path.join(BUILD,"html","01 卷1 进程、系统调用与调度.html")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME, headless=True, args=["--no-sandbox","--disable-gpu"])
    pg=b.new_page(viewport={"width":1240,"height":1754}, device_scale_factor=1.5)
    pg.goto("file://"+html, wait_until="load")
    pg.wait_for_function("window.__MATH_READY__===true", timeout=120000)
    el=pg.locator("h3", has_text="§15 抢占与多层")
    el.scroll_into_view_if_needed()
    pg.wait_for_timeout(300)
    pg.screenshot(path=os.path.join(BUILD,"preview15.png"))
    # also a table/math page from 卷3
    html3=os.path.join(BUILD,"html","03 卷3 地址空间、分页与虚拟内存.html")
    pg.goto("file://"+html3, wait_until="load")
    pg.wait_for_function("window.__MATH_READY__===true", timeout=120000)
    pg.locator("h3", has_text="§40").first.scroll_into_view_if_needed()
    pg.wait_for_timeout(300)
    pg.screenshot(path=os.path.join(BUILD,"preview40.png"))
    b.close()
print("shots done")
