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

    # Step 3: Click Simple Alert button
    driver.find_element(By.ID, "alertButton").click()

    # Step 4: Wait until alert appears
    WebDriverWait(driver, 10).until(
        EC.alert_is_present()
    )

    # Step 5: Switch to alert
    alert = driver.switch_to.alert

    # Step 6: Read alert message
    print("Alert Text:", alert.text)

    # Step 7: Accept alert (OK)
    alert.accept()
    print("Alert Accepted Successfully!")

finally:
    # Step 8: Close browser
    driver.quit()
