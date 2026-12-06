from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

# Open a page containing an HTML table
driver.get("https://www.w3schools.com/html/html_tables.asp")
time.sleep(5)

# Locate the 2nd td inside the 3rd tr
cell = driver.find_element(
    By.XPATH, "(//table//tr)[3]/td[2]"
)
time.sleep(5)

# Print cell text
print("Cell text:", cell.text)
time.sleep(5)

# Close browser
driver.quit()
