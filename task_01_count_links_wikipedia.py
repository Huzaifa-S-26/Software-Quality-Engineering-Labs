from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

# Open Wikipedia
driver.get("https://www.wikipedia.org")
time.sleep(5)

# Find all links
links = driver.find_elements(By.TAG_NAME, "a")
time.sleep(5)

# Print total links
print("Total links:", len(links))
time.sleep(5)

# Close browser
driver.quit()
