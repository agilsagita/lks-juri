from playwright.sync_api import sync_playwright
import json, pathlib

URL = "https://agilsagita.github.io/lks-juri/"
OUT = pathlib.Path("/home/ubuntu/.hermes/cache/scratch/lks-juri/shots")
OUT.mkdir(exist_ok=True)

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width":390,"height":844}, device_scale_factor=2,
                        is_mobile=True, has_touch=True,
                        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
    pg = ctx.new_page()
    errs=[]
    pg.on("console", lambda m: errs.append(f"{m.type}: {m.text}") if m.type in ("error","warning") else None)
    pg.on("pageerror", lambda e: errs.append("pageerror: "+str(e)))
    pg.goto(URL, wait_until="load")
    pg.wait_for_timeout(600)

    # ukur layout
    m = pg.evaluate("""() => {
      const d=document.documentElement;
      return {vw: innerWidth, sw: d.scrollWidth, sh: d.scrollHeight,
              items: document.querySelectorAll('.item').length,
              chips: document.querySelectorAll('.pchip').length,
              overflowX: d.scrollWidth > innerWidth};
    }""")
    print("LAYOUT", json.dumps(m))

    # 1. HP kosong
    pg.screenshot(path=str(OUT/"01-hp-awal.png"))

    # 2. isi juri lewat tab Atur
    pg.click(".top .tab[data-tab='atur']")
    pg.fill("#juriName", "Juri 2 — Agil")
    pg.wait_for_timeout(200)
    pg.screenshot(path=str(OUT/"02-atur.png"))
    pg.click(".top .tab[data-tab='nilai']")

    # 3. isi beberapa skor di P-01 via chip
    pg.fill(".phead input.nama", "Rizky Pratama")
    chips = pg.query_selector_all(".item")
    for i, card in enumerate(chips):
        card.query_selector('.chip[data-v="85"]').click()
        if i == 8: break
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(OUT/"03-hp-terisi.png"))
    print("TOTAL", pg.inner_text("#totalV"), "|", pg.inner_text("#progTxt"))

    # buka kriteria satu indikator
    pg.locator(".item").first.locator("summary").click()
    pg.wait_for_timeout(150)

    # 4. scroll tengah
    pg.evaluate("window.scrollTo(0, 900)")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(OUT/"04-scroll.png"))

    # 5. rekap
    pg.click(".top .tab[data-tab='rekap']")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT/"05-rekap.png"), full_page=True)
    print("REKAP", pg.inner_text("#rekap")[:200].replace("\n"," | "))

    # 6. desktop lebar
    pg2 = ctx.new_page()
    pg2.set_viewport_size({"width":1280,"height":900})
    pg2.goto(URL, wait_until="load")
    pg2.wait_for_timeout(400)
    m2 = pg2.evaluate("() => ({sw: document.documentElement.scrollWidth, vw: innerWidth, formW: document.querySelector('#form').getBoundingClientRect().width})")
    print("DESKTOP", json.dumps(m2))
    pg2.screenshot(path=str(OUT/"06-desktop.png"))

    print("ERRORS", errs[:8])
    b.close()
