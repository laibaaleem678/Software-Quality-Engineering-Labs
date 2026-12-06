"""Lab 04 - Task 1: Handle all alert types on demoqa.com/alerts:
simple alert, timer alert, confirm and prompt."""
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

    # 1. Simple alert
    scroll_click(driver, driver.find_element(By.ID, "alertButton"))
    alert = wait.until(EC.alert_is_present())
    print("[Simple alert]  text:", alert.text)
    alert.accept()
    print("[Simple alert]  accepted (OK)")

    # 2. Alert that appears after 5 seconds
    scroll_click(driver, driver.find_element(By.ID, "timerAlertButton"))
    alert = wait.until(EC.alert_is_present())
    print("[Timer alert]   text:", alert.text)
    alert.accept()
    print("[Timer alert]   accepted (OK)")

    # 3. Confirm box -> accept
    scroll_click(driver, driver.find_element(By.ID, "confirmButton"))
    confirm = wait.until(EC.alert_is_present())
    print("[Confirm]       text:", confirm.text)
    confirm.accept()
    print("[Confirm]       page result:", driver.find_element(By.ID, "confirmResult").text)

    # 4. Prompt box
    scroll_click(driver, driver.find_element(By.ID, "promtButton"))
    prompt = wait.until(EC.alert_is_present())
    print("[Prompt]        text:", prompt.text)
    prompt.send_keys("Selenium Tester")
    prompt.accept()
    print("[Prompt]        page result:", driver.find_element(By.ID, "promptResult").text)

    driver.save_screenshot(str(SHOTS / "task-01-all-alerts.png"))
    print("Screenshot saved: task-01-all-alerts.png")
finally:
    driver.quit()
