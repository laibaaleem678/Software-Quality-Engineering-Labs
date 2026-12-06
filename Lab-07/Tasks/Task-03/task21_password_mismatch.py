"""Lab 07 - Task 21: Enter mismatched passwords in the confirmation field and verify the error.
(DemoQA's practice form has no confirm-password field, so a small local
registration page, register.html, is used and opened from this folder.)"""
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


PAGE = (Path(__file__).resolve().parent / "register.html").as_uri()


def fill_and_submit(driver, password, confirm):
    driver.get(PAGE)
    driver.find_element(By.ID, "username").send_keys("student01")
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "confirmPassword").send_keys(confirm)
    driver.find_element(By.ID, "submit").click()
    time.sleep(0.5)
    return (driver.find_element(By.ID, "error").text,
            driver.find_element(By.ID, "success").text)


driver = make_driver()
try:
    # Case 1: mismatched passwords -> error expected
    error, success = fill_and_submit(driver, "Secret123", "Secret321")
    border = driver.find_element(By.ID, "confirmPassword").value_of_css_property("border-color")
    print("Mismatch case -> error:", repr(error), "| border:", border)
    print("  ", "PASS" if error == "Passwords do not match" and not success else "FAIL")
    driver.save_screenshot(str(SHOTS / "task-03-password-mismatch.png"))

    # Case 2: matching passwords -> success expected
    error, success = fill_and_submit(driver, "Secret123", "Secret123")
    print("Match case    -> success:", repr(success), "| error:", repr(error))
    print("  ", "PASS" if success and not error else "FAIL")
    driver.save_screenshot(str(SHOTS / "task-03-password-match.png"))
    print("Screenshots saved: task-03-password-mismatch.png, task-03-password-match.png")
finally:
    driver.quit()
