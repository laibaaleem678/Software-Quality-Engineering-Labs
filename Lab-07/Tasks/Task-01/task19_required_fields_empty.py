"""Lab 07 - Task 19: Submit the registration form with all required fields empty
and verify the validation feedback."""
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
    driver.get("https://demoqa.com/automation-practice-form")
    remove_ads(driver)

    scroll_click(driver, driver.find_element(By.ID, "submit"))
    time.sleep(1)

    required = ["firstName", "lastName", "userNumber"]
    for field_id in required:
        field = driver.find_element(By.ID, field_id)
        valid = driver.execute_script("return arguments[0].checkValidity();", field)
        msg = field.get_attribute("validationMessage")
        border = field.value_of_css_property("border-color")
        print(f"{field_id:<11} valid={valid!s:<5} border={border:<22} message={msg!r}")
        print("            ->", "PASS (rejected)" if not valid else "FAIL")

    gender_valid = driver.execute_script(
        "return document.getElementById('gender-radio-1').checkValidity();")
    print("gender      valid=", gender_valid, "->", "PASS (rejected)" if not gender_valid else "FAIL")

    modal = driver.find_elements(By.ID, "example-modal-sizes-title-lg")
    print("Form submitted?", "YES (FAIL)" if modal else "NO (PASS - form blocked)")

    driver.save_screenshot(str(SHOTS / "task-01-required-fields-empty.png"))
    print("Screenshot saved: task-01-required-fields-empty.png")
finally:
    driver.quit()
