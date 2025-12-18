from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

user_id = input('Enter User Id of your Fb Account: ')  # Take user id and password as input from the user
password = input('Enter the password: ')

print(user_id)
print(password)

# Path to your ChromeDriver
chrome_driver_path = r"C:\Users\hp\Downloads\chromedriver_win32\chromedriver.exe"

# Set up Chrome options
chrome_options = Options()

# Set up the ChromeDriver service
service = Service(executable_path=chrome_driver_path)

# Initialize the WebDriver with the service and options
browser = webdriver.Chrome(service=service, options=chrome_options)
browser.get('https://www.facebook.com/')

# Allow the page to load completely
time.sleep(3)

try:
    user_box = browser.find_element(By.ID, "email")  # For detecting the user id box
    user_box.send_keys(user_id)  # Enter the user id in the box

    password_box = browser.find_element(By.ID, "pass")  # For detecting the password box
    password_box.send_keys(password)  # Enter the password in the box

    login_box = browser.find_element(By.NAME, "login")  # For detecting the Login button
    login_box.click()
except Exception as e:
    print(f"An error occurred: {e}")

# Allow time to see the result before closing
time.sleep(50)
browser.quit()
