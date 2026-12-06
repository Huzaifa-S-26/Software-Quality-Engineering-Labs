from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Step 1: Open Chrome
driver = webdriver.Chrome()

# Step 2: Open DemoQA form
driver.get("https://demoqa.com/automation-practice-form")

driver.maximize_window()

time.sleep(2)

# Step 3: Locate Male radio button
male = driver.find_element(By.ID, "gender-radio-1")

# Step 4: Locate Female radio button
female = driver.find_element(By.ID, "gender-radio-2")

# Step 5: Select Male
male_label = driver.find_element(
    By.XPATH, "//label[@for='gender-radio-1']"
)

driver.execute_script(
    "arguments[0].scrollIntoView({block:'center'});",
    male_label
)

male_label.click()

time.sleep(1)

# Step 6: Verify Male selection
print("Male Selected:", male.is_selected())

# Step 7: Select Female
female_label = driver.find_element(
    By.XPATH, "//label[@for='gender-radio-2']"
)

female_label.click()

time.sleep(1)

# Step 8: Verify both radio buttons
print("Male Selected After Female Click:", male.is_selected())
print("Female Selected:", female.is_selected())

# Step 9: Final verification
if male.is_selected() == False and female.is_selected() == True:
    print("Exercise 5 Passed Successfully!")
else:
    print("Exercise 5 Failed!")

# Step 10: Close browser
driver.quit()
