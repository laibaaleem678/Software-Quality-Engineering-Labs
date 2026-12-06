"""Lab 02 - Task 02: Locate elements using XPath and CSS selectors."""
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
    driver.get("https://demoqa.com/text-box")
    remove_ads(driver)

    email_xpath = driver.find_element(By.XPATH, "//input[@id='userEmail']")
    print("XPath -> email placeholder:", email_xpath.get_attribute("placeholder"))

    address_css = driver.find_element(By.CSS_SELECTOR, "textarea#currentAddress")
    print("CSS   -> address placeholder:", address_css.get_attribute("placeholder"))

    submit = driver.find_element(By.XPATH, "//button[text()='Submit']")
    print("XPath (text) -> button text:", submit.text)

    labels = driver.find_elements(By.CSS_SELECTOR, "label.form-label")
    print("CSS   -> labels found:", [l.text for l in labels])
    driver.save_screenshot(str(SHOTS / "task-02-xpath-css.png"))
    print("Screenshot saved: task-02-xpath-css.png")
finally:
    driver.quit()
