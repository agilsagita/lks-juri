from playwright.sync_api import sync_playwright
import json, pathlib

URL = "https://agilsagita.github.io/lks-juri/"
OUT = pathlib.Path("/home/ubuntu/.hermes/cache/scratch/lks-juri/shots")

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width":390,"height":844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    errs=[]
    pg.on("pageerror", lambda e: errs.append("pageerror: "+str(e)))
    pg.on("console", lambda m: errs.append(f"{m.type}: {m.text}") if m.type=="error" else None)
    pg.goto(URL, wait_until="load")
    pg.wait_for_timeout(500)

    # Atur: nama juri + jumlah peserta
    pg.click(".top .tab[data-tab='atur']")
    pg.fill("#juriName", "Juri 2 — Agil")
    pg.click("#nmPlus"); pg.wait_for_timeout(150)
    n13 = pg.inner_text("#atur .card2:nth-of-type(2) div[style*='font-size:26px']")
    print("count after +1:", n13)
    pg.click("#nmMin"); pg.wait_for_timeout(150)
    print("count back:", pg.inner_text("#atur .card2:nth-of-type(2) div[style*='font-size:26px']"))
    pg.screenshot(path=str(OUT/"02-atur.png"))

    # Nilai: isi P-01 lengkap 88, P-02 sebagian
    pg.click(".top .tab[data-tab='nilai']")
    pg.fill(".phead input.nama", "Rizky Pratama")
    pg.fill(".phead .meta input", "SMKN 2 Banyuwangi")
    cards = pg.locator(".item")
    for i in range(20):
        cards.nth(i).locator('.chip[data-v="90"]').click()
    pg.wait_for_timeout(300)
    print("P01 total:", pg.inner_text("#totalV"), "prog:", pg.inner_text("#progTxt"))
    pg.screenshot(path=str(OUT/"03-hp-terisi.png"))

    pg.click("#next"); pg.fill(".phead input.nama","Dewi Lestari")
    for i in range(4):
        cards.nth(i).locator('.chip[data-v="60"]').click()
    print("P02 total:", pg.inner_text("#totalV"), "prog:", pg.inner_text("#progTxt"))

    # reload -> data harus kembali
    pg.wait_for_timeout(400)
    pg.reload(wait_until="load"); pg.wait_for_timeout(600)
    print("after reload -> juri:", pg.inner_text("#juriLabel"), "| cur peserta:", pg.locator(".pchip.on b").inner_text(),
          "| total:", pg.inner_text("#totalV"), "| nama:", pg.input_value(".phead input.nama"))
    pg.click(".pchip:nth-child(1)"); pg.wait_for_timeout(200)
    print("P01 after reload -> total:", pg.inner_text("#totalV"), "nama:", pg.input_value(".phead input.nama"),
          "sekolah:", pg.input_value(".phead .meta input"))

    # rekap & merge simulasi (prompt)
    pg.click(".top .tab[data-tab='rekap']"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(OUT/"05-rekap.png"), full_page=True)
    other = {"juri":"Juri 1 — Budi","skala":"raw","peserta":[{"kode":f"P-{i+1:02d}","nama":f"Peserta {i+1:02d}","skor":{k:75 for k in ["F-01","F-02","F-03","F-04","F-05","F-06","F-07","F-08","F-09","U-01","U-02","U-03","U-04","U-05","K-01","K-02","K-03","D-01","D-02","D-03"]}} for i in range(11)]}
    pg.once("dialog", lambda d: d.accept(json.dumps(other)))
    pg.click("#pasteBtn"); pg.wait_for_timeout(400)
    print("merge:", pg.inner_text("#otherBox")[:180].replace("\n"," | "))
    pg.screenshot(path=str(OUT/"07-merge.png"), full_page=True)

    # cek scroll bawah tidak tertutup bottom bar
    pg.click(".top .tab[data-tab='nilai']")
    pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    pg.wait_for_timeout(300)
    covered = pg.evaluate("""() => {
      const b=document.querySelector('.bottom').getBoundingClientRect();
      const last=document.querySelectorAll('.card2');
      const el=last[last.length-1].getBoundingClientRect();
      return {bottomTop:b.top, lastBottom:el.bottom, hidden: el.bottom > b.top};
    }""")
    print("bottom-bar overlap:", json.dumps(covered))
    pg.screenshot(path=str(OUT/"08-bawah.png"))

    # desktop
    d = ctx.new_page(); d.set_viewport_size({"width":1280,"height":900})
    d.goto(URL, wait_until="load"); d.wait_for_timeout(400)
    d.screenshot(path=str(OUT/"06-desktop.png"))

    print("ERRORS:", errs[:6])
    b.close()
