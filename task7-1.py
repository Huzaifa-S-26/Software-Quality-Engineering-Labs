from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")

wait = WebDriverWait(driver, 10)

# Click submit without filling any fields
submit_btn = wait.until(
    EC.element_to_be_clickable((By.ID, "submit"))
)

driver.execute_script(
    "arguments[0].scrollIntoView(true);",
    submit_btn
)

driver.execute_script("arguments[0].click();", submit_btn)

time.sleep(2)

# Check required fields
required_fields = [
    "firstName",
    "lastName",
    "userNumber"
]

for field_id in required_fields:

    field = driver.find_element(By.ID, field_id)

    border = field.value_of_css_property("border-color")

    print(field_id, "Border Color:", border)

    print(
        field_id,
        "Value:",
        field.get_attribute("value")
    )

print("Required field validation test completed.")

driver.save_screenshot("task19_validation.png")

driver.quit()
