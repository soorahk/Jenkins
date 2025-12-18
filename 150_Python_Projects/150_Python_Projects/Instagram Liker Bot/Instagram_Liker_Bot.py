from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from getpass import getpass
import time
from webdriver_manager.chrome import ChromeDriverManager

class InstaLikerBot:
    def __init__(self):
        # Use WebDriverManager to handle ChromeDriver installation
        self.driver = webdriver.Chrome(ChromeDriverManager().install())
        self.driver.get("https://www.instagram.com")
        time.sleep(10)

    def login(self):
        username_input = self.driver.find_element(By.XPATH, '//*[@id="loginForm"]/div/div[1]/div/label/input')
        username_input.send_keys(input("Enter your Instagram username: "))  # Enter username
        print("Enter your Password: ")
        password_input = self.driver.find_element(By.XPATH, '//*[@id="loginForm"]/div/div[2]/div/label/input')
        pswd = getpass()  # Get password without echo
        password_input.send_keys(pswd)
        login_button = self.driver.find_element(By.XPATH, '//*[@id="loginForm"]/div/div[3]/button')
        login_button.click()
        time.sleep(10)

    def like_posts(self, target_username):
        search_bar = self.driver.find_element(By.XPATH, '//*[@id="react-root"]/section/nav/div[2]/div/div/div[2]/input')
        search_bar.send_keys(target_username)  # Enter the username to be searched
        time.sleep(7)
        search_bar.send_keys(Keys.ENTER)
        search_bar.send_keys(Keys.ENTER)

        time.sleep(2)
        post = self.driver.find_element(By.XPATH, '//*[@id="react-root"]/section/main/div/div[3]/article/div[1]/div/div[1]/div[1]/a/div[1]/div[2]')
        post.click()
        time.sleep(2)
        self._like_current_post()
        self._like_next_posts()

    def _like_current_post(self):
        try:
            like_button = self.driver.find_element(By.XPATH, '/html/body/div[5]/div[2]/div/article/div[3]/section[1]/span[1]/button')
            like_button.click()
        except Exception as e:
            print(f"Error liking the post: {e}")

    def _like_next_posts(self):
        while True:
            try:
                next_button = self.driver.find_element(By.XPATH, '/html/body/div[5]/div[1]/div/div/a[2]')
                self._like_current_post()
                next_button.click()
                time.sleep(5)
            except Exception as e:
                print(f"Error interacting with the next post: {e}")
                try:
                    close_button = self.driver.find_element(By.XPATH, '/html/body/div[5]/div[3]/button')
                    close_button.click()
                except Exception as close_error:
                    print(f"Error closing the post: {close_error}")
                break

if __name__ == "__main__":
    bot = InstaLikerBot()
    bot.login()
    target_user = input("Enter the username of the person whose posts you want to like: ")
    bot.like_posts(target_user)
