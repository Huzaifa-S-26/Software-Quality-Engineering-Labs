from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Step 1: Open Chrome
driver = webdriver.Chrome()

# Step 2: Open DemoQA form
driver.get("https://demoqa.com/automation-practice-form")

driver.maximize_window()

time.sleep(2)

# Step 3: Locate checkbox
checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")

# Step 4: Check initial state
initial_state = checkbox.is_selected()

print("Initial Checkbox State:", initial_state)

# Step 5: Locate checkbox label
label = driver.find_element(
    By.XPATH, "//label[@for='hobbies-checkbox-1']"
)

# Step 6: Click checkbox
driver.execute_script("arguments[0].scrollIntoView({block:'center'});", label)
label.click()

time.sleep(1)

# Step 7: Verify new state
new_state = checkbox.is_selected()

print("After First Click:", new_state)

# Step 8: Click checkbox again
label.click()

time.sleep(1)

# Step 9: Verify original state
final_state = checkbox.is_selected()

print("After Second Click:", final_state)

# Step 10: Verify results
if new_state != initial_state and final_state == initial_state:
    print("Exercise 4 Passed Successfully!")
else:
    print("Exercise 4 Failed!")

# Step 11: Close browser
driver.quit()
