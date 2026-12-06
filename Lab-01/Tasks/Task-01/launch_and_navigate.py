"""Lab 01 - Task 01: Launch the browser, open a website, print title and URL."""
from selenium.webdriver.common.by import By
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


driver = make_driver()
try:
    driver.get("https://www.google.com")
    time.sleep(2)
    print("Page title :", driver.title)
    print("Current URL:", driver.current_url)
    driver.save_screenshot(str(SHOTS / "task-01-google-home.png"))
    print("Screenshot saved: task-01-google-home.png")
finally:
    driver.quit()
    print("Browser closed.")
