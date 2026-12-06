from selenium import webdriver
from selenium.webdriver.common.by import By

# Step 1: Open Chrome
driver = webdriver.Chrome()

try:
    # Step 2: Set implicit wait of 10 seconds
    driver.implicitly_wait(10)

    # Step 3: Open DemoQA website
    driver.get("https://demoqa.com/dynamic-properties")

    # Step 4: Locate delayed button
    btn = driver.find_element(By.ID, "enableAfter")

    # Step 5: Print button text
    print("Button Text:", btn.text)

    print("Implicit Wait Exercise Passed!")

finally:
    # Step 6: Close browser
    driver.quit()
