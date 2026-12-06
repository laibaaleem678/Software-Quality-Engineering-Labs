"""Lab 03 - Exercise 4: Checkbox state verification.
Record initial state, click, verify, click again, verify it returns to original state."""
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
    driver.get("https://demoqa.com/automation-practice-form")
    remove_ads(driver)

    checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")          # "Sports"
    label = driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")

    initial = checkbox.is_selected()
    print("Initial state           :", initial)

    scroll_click(driver, label)
    after_first = checkbox.is_selected()
    print("After first click       :", after_first,
          "PASS" if after_first != initial else "FAIL")
    driver.save_screenshot(str(SHOTS / "task-02-checkbox-checked.png"))

    scroll_click(driver, label)
    after_second = checkbox.is_selected()
    print("After second click      :", after_second,
          "PASS (back to original)" if after_second == initial else "FAIL")
    print("Screenshot saved: task-02-checkbox-checked.png")
finally:
    driver.quit()
