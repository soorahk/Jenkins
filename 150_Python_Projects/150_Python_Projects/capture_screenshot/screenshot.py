import os
import argparse
import time

try:
    import pyautogui
except ImportError:
    raise ImportError("pyautogui is not installed. Please install it using 'pip install pyautogui'.")

try:
    from PIL import ImageGrab
except ImportError:
    raise ImportError("Pillow is not installed. Please install it using 'pip install pillow'.")

def parse_arguments():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Automate screenshot capture at specified intervals.")
    parser.add_argument("-p", "--path", help="Directory to save screenshots.", default="./images")
    parser.add_argument("-t", "--type", help="Interval type: 'h' for hours, 'm' for minutes, 's' for seconds", default='h')
    parser.add_argument("-f", "--frequency", help="Frequency of screenshots per interval type.", default=1, type=int)
    return parser.parse_args()

def calculate_interval_seconds(interval_type, frequency):
    """Calculate the time interval in seconds based on the type and frequency."""
    if interval_type == 'h':
        return 3600 / frequency  # 60 seconds * 60 minutes
    elif interval_type == 'm':
        return 60 / frequency
    elif interval_type == 's':
        return 1 / frequency
    else:
        raise ValueError("Invalid interval type. Use 'h', 'm', or 's'.")

def create_directory_if_not_exists(path):
    """Create a directory if it does not already exist."""
    if not os.path.isdir(path):
        os.makedirs(path)

def capture_screenshots(path, interval_seconds):
    """Capture screenshots at regular intervals and save them to the specified path."""
    try:
        while True:
            current_time = time.strftime("%H_%M_%S", time.localtime())
            filename = f"{current_time}.jpg"
            screenshot_path = os.path.join(path, filename)
            pyautogui.screenshot(screenshot_path)
            print(f"{filename} saved successfully.")
            time.sleep(interval_seconds)
    except KeyboardInterrupt:
        print("Screenshot capture interrupted by the user.")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    args = parse_arguments()
    interval_seconds = calculate_interval_seconds(args.type, args.frequency)
    interval_seconds = max(interval_seconds, 1)  # Ensure interval is at least 1 second
    create_directory_if_not_exists(args.path)
    capture_screenshots(args.path, interval_seconds)

if __name__ == "__main__":
    main()
    time.sleep(3)