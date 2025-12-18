from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

class InstaBot:
    def __init__(self, username, password):
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.wait = WebDriverWait(self.driver, 120)
        self.username = username
        self.password = password
        self.login()

    def login(self):
        self.driver.get('https://www.instagram.com/')
        time.sleep(2)

        # Login
        username_field = self.wait.until(EC.presence_of_element_located((By.NAME, 'username')))
        username_field.send_keys(self.username)

        password_field = self.driver.find_element(By.NAME, 'password')
        password_field.send_keys(self.password)

        login_btn = self.driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
        login_btn.click()
        print("Logged in successfully")
        time.sleep(5)

    def follow_user(self, user):
        self.driver.get(f"https://www.instagram.com/{user}/")
        time.sleep(3)

        try:
            follow_button = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, '//button[contains(text(), "Follow")]')))
            follow_button.click()
            print(f"Followed {user}")
            time.sleep(3)
        except Exception as follow_error:
            print(f"Follow button not found for {user}: {follow_error}")

    def send_message(self, user, message):
        try:
            # Click the direct message icon
            message_button = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, '//a[@href="/direct/inbox/"]')))
            message_button.click()
            time.sleep(4)

            # Click the new message button
            new_message_button = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, '//div[@role="dialog"]//button[contains(text(), "New Message")]')))
            new_message_button.click()
            time.sleep(4)

            # Enter recipient username
            recipient_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//input[@placeholder="Search..."]')))
            recipient_input.send_keys(user)
            time.sleep(2)
            recipient_input.send_keys(Keys.RETURN)
            time.sleep(2)
            recipient_input.send_keys(Keys.RETURN)

            # Enter message text
            message_box = self.wait.until(EC.presence_of_element_located((By.XPATH, '//textarea[@placeholder="Message..."]')))
            message_box.send_keys(message)
            message_box.send_keys(Keys.RETURN)
            print(f"Message sent to {user}")
            time.sleep(5)
        except Exception as message_error:
            print(f"Message sending failed for {user}: {message_error}")

# Usage
username = input("Enter your Instagram username: ")
password = input("Enter your Instagram password: ")
my_bot = InstaBot(username, password)

users = list(map(str, input("Enter users' usernames (comma-separated) to follow and send messages: ").split(",")))
for user in users:
    my_bot.follow_user(user)
    message = input(f"Write message to {user}: ")
    my_bot.send_message(user, message)

# Close the browser
my_bot.driver.quit()
