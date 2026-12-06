"""Lab 03 - Exercise 5: Radio button selection.
Select one option, verify, then select another and confirm only one stays selected."""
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

    radios = driver.find_elements(By.CSS_SELECTOR, "input[name='gender']")
    print("Radio options found:", [r.get_attribute("value") for r in radios])

    def show_states(step):
        states = {r.get_attribute("value"): r.is_selected() for r in radios}
        print(f"{step:<22}", states, "| selected count =", sum(states.values()))
        return states

    scroll_click(driver, driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']"))
    show_states("After selecting Male:")

    scroll_click(driver, driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']"))
    states = show_states("After selecting Female:")

    ok = states.get("Female") and sum(states.values()) == 1
    print("Only one option selected in the group:", "PASS" if ok else "FAIL")
    driver.save_screenshot(str(SHOTS / "task-03-radio-buttons.png"))
    print("Screenshot saved: task-03-radio-buttons.png")
finally:
    driver.quit()
