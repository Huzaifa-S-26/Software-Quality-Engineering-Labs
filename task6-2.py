from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.python.org")

wait = WebDriverWait(driver, 10)

# Locate the header section
header = wait.until(
    lambda d: d.find_element(By.CSS_SELECTOR, "header")
)

# Capture only the header
header.screenshot("header_screenshot.png")

print("Header screenshot saved successfully!")

driver.quit()
