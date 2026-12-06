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

    # Step 3: Click Prompt button
    driver.find_element(By.ID, "promtButton").click()

    # Step 4: Wait until prompt appears
    WebDriverWait(driver, 10).until(
        EC.alert_is_present()
    )

    # Step 5: Switch to prompt dialog
    prompt = driver.switch_to.alert

    # Step 6: Read prompt message
    print("Prompt Message:", prompt.text)

    # Step 7: Enter your name
    prompt.send_keys("Huzaifa")

    # Step 8: Accept prompt
    prompt.accept()

    print("Prompt Accepted Successfully!")

    # Step 9: Verify webpage response
    result = driver.find_element(By.ID, "promptResult")

    print("Prompt Response:", result.text)

finally:
    # Step 10: Close browser
    driver.quit()
