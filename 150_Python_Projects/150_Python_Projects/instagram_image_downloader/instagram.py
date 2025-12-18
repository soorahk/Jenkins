from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep
import requests
from bs4 import BeautifulSoup
import os

# Initialize the WebDriver
driver = webdriver.Chrome()
sleep(2)

# Open Instagram login page
driver.get('https://www.instagram.com/accounts/login/')
sleep(5)

# Perform login
username_input = driver.find_element(By.NAME, 'username')
username_input.send_keys(input('your_username'))  # Replace with your Instagram username
password_input = driver.find_element(By.NAME, 'password')
password_input.send_keys(input('your_password'))  # Replace with your Instagram password

login_button = driver.find_element(By.XPATH, '//button[@type="submit"]')
login_button.click()
sleep(5)

# Handle notification popup
try:
    notification_popup = driver.find_element(By.XPATH, '//button[text()="Not Now"]')
    notification_popup.click()
except:
    print("No notification popup found")

sleep(2)

# Navigate to the target Instagram profile
driver.get('https://www.instagram.com/virat.kohli/')
sleep(5)

# Parse page source with BeautifulSoup
soup = BeautifulSoup(driver.page_source, 'html.parser')

# Select all image elements
image_elements = soup.find_all('img')
image_links = []

# Extract image URLs
for img in image_elements:
    src = img.get('src')
    if src:
        image_links.append(src)

# Print all image links
print(image_links)

# Create directory for saving images
os.makedirs("insta", exist_ok=True)

# Download and save images
for idx, img_url in enumerate(image_links):
    if img_url:
        print(img_url)
        response = requests.get(img_url)
        if response.status_code == 200:
            img_data = response.content
            with open(f"insta/{idx + 1}.jpg", 'wb') as file:
                file.write(img_data)
        else:
            print(f"Failed to retrieve image: {img_url}")

print("Images Downloaded")

# Close the WebDriver
driver.quit()
