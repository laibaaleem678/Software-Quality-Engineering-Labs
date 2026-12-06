"""Lab 07 - Task 20: Validate that the phone (Mobile) field does not accept alphabetic characters."""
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


TEST_DATA = [
    ("abcdefghij", False),     # only letters
    ("300abc4567", False),     # mixed letters and digits
    ("3001234567", True),      # valid 10 digits
]

driver = make_driver()
try:
    driver.get("https://demoqa.com/automation-practice-form")
    remove_ads(driver)
    phone = driver.find_element(By.ID, "userNumber")

    for value, should_be_valid in TEST_DATA:
        phone.clear()
        phone.send_keys(value)
        valid = driver.execute_script("return arguments[0].checkValidity();", phone)
        msg = phone.get_attribute("validationMessage")
        result = "PASS" if valid == should_be_valid else "FAIL"
        print(f"input={value!r:<14} accepted={valid!s:<5} expected={should_be_valid!s:<5} {result}  msg={msg!r}")

    phone.clear()
    phone.send_keys("abcdefghij")
    scroll_click(driver, driver.find_element(By.ID, "submit"))
    driver.save_screenshot(str(SHOTS / "task-02-phone-letters.png"))
    print("Screenshot saved: task-02-phone-letters.png")
finally:
    driver.quit()
