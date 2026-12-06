"""Lab 05 - Task 1: Use explicit waits to interact with each dynamic button
on demoqa.com/dynamic-properties."""
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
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
wait = WebDriverWait(driver, 15)
try:
    start = time.time()
    driver.get("https://demoqa.com/dynamic-properties")
    remove_ads(driver)

    # 1. Button that becomes ENABLED after 5 seconds
    btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    btn.click()
    print(f"[enableAfter]  clickable after {time.time() - start:.1f}s -> clicked")

    # 2. Button whose COLOUR changes after 5 seconds (class 'text-danger' is added)
    color_btn = driver.find_element(By.ID, "colorChange")
    print("[colorChange]  class before:", color_btn.get_attribute("class"))
    wait.until(lambda d: "text-danger" in d.find_element(By.ID, "colorChange").get_attribute("class"))
    color_btn.click()
    print("[colorChange]  class after :", color_btn.get_attribute("class"), "-> clicked")

    # 3. Button that becomes VISIBLE after 5 seconds
    visible_btn = wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
    visible_btn.click()
    print(f"[visibleAfter] visible after {time.time() - start:.1f}s -> clicked")

    driver.save_screenshot(str(SHOTS / "task-01-dynamic-buttons.png"))
    print("Screenshot saved: task-01-dynamic-buttons.png")
finally:
    driver.quit()
