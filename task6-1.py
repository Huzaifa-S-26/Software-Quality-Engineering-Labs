from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

websites = {
    "wikipedia": "https://www.wikipedia.org",
    "python": "https://www.python.org",
    "selenium": "https://www.selenium.dev"
}

for name, url in websites.items():
    driver.get(url)
    time.sleep(3)

    filename = name + "_screenshot.png"
    driver.save_screenshot(filename)

    print(filename, "saved successfully!")

driver.quit()
