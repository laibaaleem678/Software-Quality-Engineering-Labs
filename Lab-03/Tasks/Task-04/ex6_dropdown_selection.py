"""Lab 03 - Exercise 6: Dropdown selection by visible text, index and value."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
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
    driver.get("https://demoqa.com/select-menu")
    remove_ads(driver)

    dropdown = Select(driver.find_element(By.ID, "oldSelectMenu"))   # standard <select>
    print("Available options:", [o.text for o in dropdown.options])

    dropdown.select_by_visible_text("Blue")
    print("select_by_visible_text('Blue') ->", dropdown.first_selected_option.text)

    dropdown.select_by_index(3)
    print("select_by_index(3)             ->", dropdown.first_selected_option.text)

    dropdown.select_by_value("5")
    print("select_by_value('5')           ->", dropdown.first_selected_option.text)

    driver.save_screenshot(str(SHOTS / "task-04-dropdown.png"))
    print("Screenshot saved: task-04-dropdown.png")
finally:
    driver.quit()
