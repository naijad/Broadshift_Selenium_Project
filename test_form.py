from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# 1. Start the browser
driver = webdriver.Chrome()

# 2. Open demo site
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

# 3. Fill the form fields
input_box = driver.find_element(By.NAME, "my-text")
input_box.send_keys("Hello Selenium")

password_box = driver.find_element(By.NAME, "my-password")
password_box.send_keys("12345")

textarea = driver.find_element(By.NAME, "my-textarea")
textarea.send_keys("This is an automated test")

# 4. Click submit button
submit_button = driver.find_element(By.CSS_SELECTOR, "button")
submit_button.click()

#from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 6. ASSERT success (check page contains "Form submitted")
success_text = driver.find_element(By.TAG_NAME, "h1").text

assert "Form submitted" in success_text

print("✅ Test Passed: Form submitted successfully!")

# 7. Close browser
driver.quit()