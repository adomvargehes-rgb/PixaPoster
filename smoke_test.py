"""Run from the repository root with Playwright, Pillow and Chromium installed."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os, base64
from PIL import Image
from playwright.sync_api import sync_playwright

with sync_playwright() as pw, TemporaryDirectory() as folder:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"))
    base = Path(folder)
    photo = Image.new("RGB", (300,300), "white")
    photo.paste("red", (90,90,210,210))
    photo.save(base/"photo.png")
    for width,height in [(1440,900),(375,812)]:
        page = browser.new_page(viewport={"width":width,"height":height})
        errors=[]
        page.on("pageerror",lambda error: errors.append(str(error)))
        page.set_default_timeout(8000)
        page.goto(Path("index.html").resolve().as_uri())
        def click(name):
            page.get_by_role("button",name=name,exact=True).first.click()
        def download(name):
            with page.expect_download() as result:
                click(name)
            return result.value.path()
        assert page.locator(".grid button").count()==12
        assert page.evaluate('document.body.scrollWidth')<=width
        page.fill("#filter","orbit")
        assert page.locator(".grid button:visible").count()==1
        click("Orbit")
        with Image.open(download("Download")) as original:
            background = original.getpixel((350,410))
        click("Photos")
        page.set_input_files("#upload",base/"photo.png")
        page.locator("button",has_text="Remove background").click()
        page.wait_for_function("item().src.startsWith('data:image/webp')")
        with Image.open(download("Download")) as img:
            assert img.getpixel((540,675))[0]>200
            assert img.getpixel((350,410))==background
        click("Undo")
        click("Redo")
        click("QR")
        value="https://adomvargehes-rgb.github.io/PixaPoster/"
        page.fill("#qrValue",value)
        click("Add QR code")
        click("Projects")
        backup=download("Download backup")
        click("+ Blank design")
        click("Projects")
        page.set_input_files("#restore",backup)
        page.wait_for_function("doc.items.length===6")
        page.reload()
        assert page.evaluate("doc.items.at(-1).value")==value
        for i,dims in enumerate([(1080,1350),(1280,720),(1080,1080),(1080,1920)]):
            page.select_option("#size",index=i)
            with Image.open(download("Download")) as img:
                assert img.size==dims
                if os.getenv("QR_CHECK"):
                    img.convert("RGBA").save(base/"out.png")
                    page.add_script_tag(path=os.environ["QR_CHECK"])
                    decoded=page.evaluate("""async url=>{
                      const im=new Image();im.src=url;await im.decode()
                      const c=document.createElement('canvas');c.width=im.width;c.height=im.height
                      const ctx=c.getContext('2d');ctx.drawImage(im,0,0)
                      return jsQR(ctx.getImageData(0,0,c.width,c.height).data,c.width,c.height)?.data
                    }""","data:image/png;base64,"+base64.b64encode((base/"out.png").read_bytes()).decode())
                    assert decoded==value,(i,decoded)
        assert not errors,errors
        print("Passed",width,height)
        page.close()
    browser.close()
