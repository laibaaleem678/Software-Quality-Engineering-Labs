"""Lab 06 - Task 1: Visit 3 websites and save a screenshot of each."""
import time
from pathlib import Path
import os
from selenium import webdriver

# Output folders of this lab (Lab-XX/Output/...)
LAB_DIR = Path(__file__).resolve().parents[2]
SHOTS = LAB_DIR / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)


def make_driver():
    options = webdriver.ChromeOptions()
    if os.environ.get("HEADLESS"):
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1366,900")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver


def remove_ads(driver):
    """DemoQA shows ads/footer that can cover buttons; remove them."""
    driver.execute_script(
        "document.querySelectorAll('#fixedban, footer, iframe, #adplus-anchor')"
        ".forEach(e => e.remove());"
    )


def scroll_click(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    element.click()


SITES = {
    "wikipedia": "https://www.wikipedia.org",
    "python": "https://www.python.org",
    "github": "https://github.com",
}

driver = make_driver()
try:
    for name, url in SITES.items():
        driver.get(url)
        time.sleep(2)
        path = SHOTS / f"task-01-{name}.png"
        driver.save_screenshot(str(path))
        print(f"{driver.title[:40]:<40} -> saved {path.name}")
finally:
    driver.quit()
