"""Lab 01 - Task 02: Browser navigation - back, forward, refresh."""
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
    driver.get("https://www.wikipedia.org")
    print("1. Opened :", driver.title)
    driver.get("https://www.python.org")
    print("2. Opened :", driver.title)
    time.sleep(1)

    driver.back()
    time.sleep(1)
    print("3. Back   :", driver.title)

    driver.forward()
    time.sleep(1)
    print("4. Forward:", driver.title)

    driver.refresh()
    time.sleep(1)
    print("5. Refresh:", driver.title)
    driver.save_screenshot(str(SHOTS / "task-02-navigation.png"))
    print("Screenshot saved: task-02-navigation.png")
finally:
    driver.quit()
