from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")

time.sleep(2)

# Locate mobile number field
phone = driver.find_element(By.ID, "userNumber")

# Enter alphabetical characters
phone.send_keys("ABCDEF")
entered_value = phone.get_attribute("value")

print("Entered Value:", entered_value)

# Verify result
if any(char.isalpha() for char in entered_value):
    print("TEST FAILED: Alphabetical characters were accepted.")
else:
    print("TEST PASSED: Alphabetical characters were rejected.")

driver.save_screenshot("task20_phone_validation.png")

driver.quit()
