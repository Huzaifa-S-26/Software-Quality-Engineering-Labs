from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

# Open a page that contains a form
driver.get("https://www.w3schools.com/html/html_forms.asp")
time.sleep(5)

# Find text input elements
inputs = driver.find_elements(
    By.CSS_SELECTOR, 'input[type="text"]'
)
time.sleep(5)

# Print total matching elements
print("Total text inputs:", len(inputs))
time.sleep(5)

# Print identifying attributes
for item in inputs:
    print("Name:", item.get_attribute("name"))
    print("ID:", item.get_attribute("id"))
    time.sleep(5)

# Close browser
driver.quit()
