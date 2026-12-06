from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()

time.sleep(2)

# First Name
driver.find_element(By.ID, "firstName").send_keys("Ali")
# Last Name
driver.find_element(By.ID, "lastName").send_keys("Ahmed")
# Email
driver.find_element(By.ID, "userEmail").send_keys("ali@gmail.com")
# Gender
driver.find_element(By.XPATH, "//label[@for='gender-radio-1']").click()
# Mobile Number
driver.find_element(By.ID, "userNumber").send_keys("3001234567")

# Verify entered values
print("First Name:", driver.find_element(By.ID, "firstName").get_attribute("value"))
print("Last Name:", driver.find_element(By.ID, "lastName").get_attribute("value"))
print("Email:", driver.find_element(By.ID, "userEmail").get_attribute("value"))
print("Mobile:", driver.find_element(By.ID, "userNumber").get_attribute("value"))

time.sleep(8)
driver.quit()
