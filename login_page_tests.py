import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPageTests(unittest.TestCase):
    BASE_URL = "https://the-internet.herokuapp.com/login"

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get(self.BASE_URL)
        self.wait = WebDriverWait(self.driver, 10)

    def test_valid_login(self):
        self.driver.find_element(By.ID, "username").send_keys("tomsmith")
        self.driver.find_element(By.ID, "password").send_keys(
            "SuperSecretPassword!"
        )
        self.driver.find_element(
            By.CSS_SELECTOR, "button[type=submit]"
        ).click()
        success = self.wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "flash"), "You logged into"
            )
        )
        self.assertTrue(success)

    def test_invalid_password(self):
        self.driver.find_element(By.ID, "username").send_keys("tomsmith")
        self.driver.find_element(By.ID, "password").send_keys("wrongpassword")
        self.driver.find_element(
            By.CSS_SELECTOR, "button[type=submit]"
        ).click()
        error = self.wait.until(
            EC.visibility_of_element_located((By.ID, "flash"))
        )
        self.assertIn("invalid", error.text.lower())

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
