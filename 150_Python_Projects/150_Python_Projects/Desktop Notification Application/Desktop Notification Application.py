import time
from plyer import notification

if __name__ == "__main__":
    while True:
        notification.notify(
            title = "Welcome Note!!!",

            message = "Hey! Hello, Welcome to Jacks Technologies!",
            timeout = 10
        )
        time.sleep(10)