from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# Step 1: Open Chrome
driver = webdriver.Chrome()

# Step 2: Open dropdown website
driver.get("https://the-internet.herokuapp.com/dropdown")

driver.maximize_window()

time.sleep(2)

# Step 3: Locate dropdown
dropdown = driver.find_element(By.ID, "dropdown")

# Step 4: Create Select object
select = Select(dropdown)

# Step 5: Select by visible text
select.select_by_visible_text("Option 1")

print("Selected by Visible Text:", select.first_selected_option.text)

time.sleep(1)

# Step 6: Select by index
select.select_by_index(2)

print("Selected by Index:", select.first_selected_option.text)

time.sleep(1)

# Step 7: Select by value
select.select_by_value("1")

print("Selected by Value:", select.first_selected_option.text)

time.sleep(2)

# Step 8: Close browser
driver.quit()

print("Exercise 6 Passed Successfully!")
