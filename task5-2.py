from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Step 1: Open Chrome
driver = webdriver.Chrome()

try:
    # Step 2: Open DemoQA website
    driver.get("https://demoqa.com/dynamic-properties")
    driver.maximize_window()

    # Step 3: Create explicit wait
    wait = WebDriverWait(driver, 10)

    # Step 4: Wait until button becomes clickable
    button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    # Step 5: Click the button
    button.click()
    print("Button clicked successfully!")

    # Step 6: Verify button text
    print("Button Text:", button.text)
    print("Explicit Wait Exercise Passed!")

finally:
    # Step 7: Close browser
    driver.quit()
