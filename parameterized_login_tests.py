import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ParameterizedLoginTests(unittest.TestCase):
    cases = [
        ("tomsmith", "SuperSecretPassword!", True),
        ("tomsmith", "wrongpassword", False),
        ("wronguser", "SuperSecretPassword!", False),
        ("", "SuperSecretPassword!", False),
        ("tomsmith", "", False),
    ]

    def test_login_combinations(self):
        for username, password, should_login in self.cases:
            with self.subTest(username=username, password=password):
                driver = webdriver.Chrome()
                try:
                    driver.get("https://the-internet.herokuapp.com/login")
                    driver.find_element(By.ID, "username").send_keys(username)
                    driver.find_element(By.ID, "password").send_keys(password)
                    driver.find_element(
                        By.CSS_SELECTOR, "button[type=submit]"
                    ).click()
                    message = WebDriverWait(driver, 10).until(
                        EC.visibility_of_element_located((By.ID, "flash"))
                    ).text.lower()

                    if should_login:
                        self.assertIn("you logged into", message)
                    else:
                        self.assertIn("invalid", message)
                finally:
                    driver.quit()

if __name__ == "__main__":
    unittest.main()
