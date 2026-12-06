"""Lab 06 - Task 3: unittest that automatically saves a TIMESTAMPED screenshot
whenever a test fails. test_wrong_title fails on purpose to demonstrate it."""
import functools
import unittest
from datetime import datetime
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



def screenshot_on_failure(test_method):
    @functools.wraps(test_method)
    def wrapper(self, *args, **kwargs):
        try:
            return test_method(self, *args, **kwargs)
        except Exception:
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = SHOTS / f"task-03-failure_{test_method.__name__}_{stamp}.png"
            self.driver.save_screenshot(str(path))
            print(f"\n[FAILED] screenshot saved: {path.name}")
            raise
    return wrapper


class ScreenshotOnFailureTest(unittest.TestCase):

    def setUp(self):
        self.driver = make_driver()

    @screenshot_on_failure
    def test_google_title(self):            # expected to PASS
        self.driver.get("https://www.google.com")
        self.assertIn("Google", self.driver.title)

    @screenshot_on_failure
    def test_wrong_title(self):             # fails on purpose -> screenshot
        self.driver.get("https://www.wikipedia.org")
        self.assertIn("Yahoo", self.driver.title)

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
