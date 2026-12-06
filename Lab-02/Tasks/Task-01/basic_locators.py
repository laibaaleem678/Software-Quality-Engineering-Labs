"""Lab 02 - Task 01: Locate elements using ID, NAME, CLASS_NAME and TAG_NAME."""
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

    by_id = driver.find_element(By.ID, "userName")
    print("By.ID         -> placeholder:", by_id.get_attribute("placeholder"))

    by_class = driver.find_element(By.CLASS_NAME, "main-header")
    print("By.CLASS_NAME -> text:", by_class.text)

    by_tag = driver.find_elements(By.TAG_NAME, "input")
    print("By.TAG_NAME   -> number of <input> elements:", len(by_tag))

    driver.get("https://www.google.com")
    by_name = driver.find_element(By.NAME, "q")
    print("By.NAME       -> Google search box found, tag:", by_name.tag_name)
    driver.save_screenshot(str(SHOTS / "task-01-basic-locators.png"))
    print("Screenshot saved: task-01-basic-locators.png")
finally:
    driver.quit()
