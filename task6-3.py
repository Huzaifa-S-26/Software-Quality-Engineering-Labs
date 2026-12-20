import unittest
from selenium import webdriver
from datetime import datetime
import os


class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        # Check website title
        self.assertIn("Google", self.driver.title)

    def test_invalid_title(self):
        self.driver.get("https://www.python.org")

        # This test intentionally fails
        self.assertIn("Facebook", self.driver.title)

    def tearDown(self):

        result = self._outcome.result

        failed = any(
            test is self
            for test, error in result.failures + result.errors
        )

        if failed:
            os.makedirs("failure_screenshots", exist_ok=True)

            timestamp = datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

            filename = (
                f"failure_screenshots/failure_{timestamp}.png"
            )

            self.driver.save_screenshot(filename)

            print("Failure screenshot saved:", filename)

        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
