from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Step 1: Open Chrome
driver = webdriver.Chrome()

try:
    # Step 2: Open DemoQA Alerts page
    driver.get("https://demoqa.com/alerts")

    driver.maximize_window()

    # Step 3: Click Confirm button
    driver.find_element(By.ID, "confirmButton").click()

    # Step 4: Wait for confirmation dialog
    WebDriverWait(driver, 10).until(
        EC.alert_is_present()
    )

    # Step 5: Switch to confirmation dialog
    confirm = driver.switch_to.alert

    # Step 6: Read confirmation message
    print("Confirm Text:", confirm.text)

    # Step 7: Click Cancel (Dismiss)
    confirm.dismiss()
    print("Confirmation Dismissed Successfully!")

    # Step 8: Get result from webpage
    result = driver.find_element(By.ID, "confirmResult")
    print("Page Result:", result.text)

finally:
    # Step 9: Close browser
    driver.quit()
