"""Lab 04 - Task 2: Dismiss a confirm dialog and print the result text on the page."""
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
wait = WebDriverWait(driver, 10)
try:
    driver.get("https://demoqa.com/alerts")
    remove_ads(driver)

    scroll_click(driver, driver.find_element(By.ID, "confirmButton"))
    confirm = wait.until(EC.alert_is_present())
    print("Confirm text:", confirm.text)
    confirm.dismiss()                       # press Cancel

    result = driver.find_element(By.ID, "confirmResult").text
    print("Page result :", result)
    print("Verification:", "PASS" if "Cancel" in result else "FAIL")

    driver.save_screenshot(str(SHOTS / "task-02-confirm-dismissed.png"))
    print("Screenshot saved: task-02-confirm-dismissed.png")
finally:
    driver.quit()
