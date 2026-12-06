"""Lab 03 - Exercise 3: Registration form basics.
Fill first name, last name, email, select gender, enter mobile number and verify values."""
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

    data = {
        "firstName": "Ali",
        "lastName": "Khan",
        "userEmail": "ali.khan@example.com",
        "userNumber": "3001234567",
    }
    for field_id, value in data.items():
        field = driver.find_element(By.ID, field_id)
        field.clear()
        field.send_keys(value)

    # Gender radio input is visually hidden, so click its label
    scroll_click(driver, driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']"))

    print("Verification:")
    for field_id, expected in data.items():
        actual = driver.find_element(By.ID, field_id).get_attribute("value")
        status = "PASS" if actual == expected else "FAIL"
        print(f"  {field_id:<10} expected={expected!r:<24} actual={actual!r:<24} {status}")

    male = driver.find_element(By.ID, "gender-radio-1")
    print("  Gender 'Male' selected:", male.is_selected(), "PASS" if male.is_selected() else "FAIL")

    driver.save_screenshot(str(SHOTS / "task-01-registration-form.png"))
    print("Screenshot saved: task-01-registration-form.png")
finally:
    driver.quit()
