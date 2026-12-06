from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

# Open a login page
driver.get("https://the-internet.herokuapp.com/login")
time.sleep(5)

# 1. Locate by ID
driver.find_element(By.ID, "username")
print("Username found using ID")
time.sleep(5)

# 2. Locate by NAME
driver.find_element(By.NAME, "username")
print("Username found using NAME")
time.sleep(5)

# 3. Locate by CSS Selector
driver.find_element(By.CSS_SELECTOR, "#username")
print("Username found using CSS Selector")
time.sleep(5)

# Close browser
driver.quit()
