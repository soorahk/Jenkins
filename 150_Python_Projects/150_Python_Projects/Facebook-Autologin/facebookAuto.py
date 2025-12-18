from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
import time

# Specify the path to the chromedriver executable
chrome_driver_path = r"C:\Users\hp\Downloads\chromedriver_win32\chromedriver.exe"

# Setup Chrome options
chrome_options = Options()
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_argument("--start-maximized")

# Create a service object
service = Service(chrome_driver_path)

# Create a WebDriver instance
driver = webdriver.Chrome(service=service, options=chrome_options)

# Open Facebook login page
driver.get("https://www.facebook.com")

# Allow the page to load
time.sleep(2)

# Locate the email/phone input field and enter the username/email
driver.find_element(By.ID, "email").send_keys(input("Enter the login id of facebook:"))

# Locate the password input field and enter the password
driver.find_element(By.ID, "pass").send_keys(input("Enter password:"))

# Simulate pressing the Enter key to log in
driver.find_element(By.ID, "pass").send_keys(Keys.RETURN)

# Alternatively, you can click the login button:
# driver.find_element(By.NAME, "login").click()

# Wait for a few seconds to allow the login process to complete
time.sleep(30)

# Close the browser
driver.quit()
