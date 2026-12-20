from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

# Replace with your registration form URL
driver.get("YOUR_REGISTRATION_FORM_URL")

time.sleep(2)

# Locate password fields
password = driver.find_element(By.ID, "password")
confirm_password = driver.find_element(
    By.ID, "confirmPassword"
)

# Enter different passwords
password.send_keys("Password123")
confirm_password.send_keys("Password456")

# Submit form
submit = driver.find_element(By.ID, "submit")
submit.click()

time.sleep(2)

# Check password mismatch
if password.get_attribute("value") != confirm_password.get_attribute("value"):

    print("Mismatched passwords detected.")

    # Check visible error message
    errors = driver.find_elements(
        By.CSS_SELECTOR,
        ".error, .invalid-feedback"
    )

    visible_errors = [
        error.text for error in errors if error.is_displayed()
    ]

    if visible_errors:
        print("Validation Error:", visible_errors)
    else:
        print("Check form validation manually.")

else:
    print("Passwords match.")

driver.save_screenshot("task21_password_validation.png")

driver.quit()
