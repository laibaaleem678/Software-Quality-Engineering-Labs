"""Lab 06 - Task 2: Capture a screenshot of ONLY the header section of a website."""
import time
from selenium.webdriver.common.by import By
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
    driver.get("https://www.python.org")
    time.sleep(2)
    header = driver.find_element(By.TAG_NAME, "header")
    path = SHOTS / "task-02-python-header.png"
    header.screenshot(str(path))
    print("Header size:", header.size)
    print("Element screenshot saved:", path.name)
finally:
    driver.quit()
