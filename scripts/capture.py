"""Capture section screenshots for README."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs"
OUT.mkdir(exist_ok=True)

SECTIONS = [
    ("01-hero", "body > main > section:first-of-type", "Hero"),
    ("02-trust", "section.trust-bar", "Trust bar"),
    ("03-how", "#how-it-works", "How it works"),
    ("04-specialists", "#specialists", "Specialists"),
    ("05-pricing", "#pricing", "Pricing"),
    ("06-testimonials", "#pricing + section", "Testimonials"),
    ("07-faq", "#faq", "FAQ"),
]

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        page.goto("http://127.0.0.1:8765/", wait_until="networkidle", timeout=60000)
        # Force reveals visible so screenshots aren't empty
        page.evaluate("""() => {
          document.querySelectorAll('.reveal').forEach(el => el.classList.add('visible'));
          document.querySelectorAll('.grain, .vignette').forEach(el => el.style.display = 'none');
        }""")
        page.wait_for_timeout(800)

        # Full page
        page.screenshot(path=str(OUT / "full.png"), full_page=True)
        print("saved full.png")

        # Hero viewport
        page.screenshot(path=str(OUT / "01-hero.png"))
        print("saved 01-hero.png")

        for name, selector, label in SECTIONS[1:]:
            loc = page.locator(selector).first
            if loc.count() == 0:
                print(f"skip {name}: not found")
                continue
            loc.scroll_into_view_if_needed()
            page.wait_for_timeout(400)
            loc.screenshot(path=str(OUT / f"{name}.png"))
            print(f"saved {name}.png ({label})")

        browser.close()

if __name__ == "__main__":
    main()
