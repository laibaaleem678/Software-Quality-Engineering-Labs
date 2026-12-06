"""Lab 05 - Task 2: Compare implicit wait vs explicit wait by timing how long
each takes to locate the 'Visible After 5 Seconds' button.
(Implicit and explicit waits are used in SEPARATE browser sessions, as the lab advises.)"""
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


URL = "https://demoqa.com/dynamic-properties"

# ---- Implicit wait ----
driver = make_driver()
try:
    driver.implicitly_wait(10)
    driver.get(URL)
    t0 = time.time()
    el = driver.find_element(By.ID, "visibleAfter")
    implicit_time = time.time() - t0
    print(f"Implicit wait : element found in {implicit_time:.2f}s  (displayed={el.is_displayed()})")
finally:
    driver.quit()

# ---- Explicit wait ----
driver = make_driver()
try:
    driver.get(URL)
    t0 = time.time()
    el = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
    explicit_time = time.time() - t0
    print(f"Explicit wait : element visible in {explicit_time:.2f}s (displayed={el.is_displayed()})")
    driver.save_screenshot(str(SHOTS / "task-02-wait-comparison.png"))
finally:
    driver.quit()

print("\nComparison:")
print(" - Implicit wait is global: it only polls until the element EXISTS in the DOM.")
print(" - Explicit wait targets one condition (here: visibility) and is more precise.")
print(f" - Difference observed: {abs(implicit_time - explicit_time):.2f}s")
print("Screenshot saved: task-02-wait-comparison.png")
