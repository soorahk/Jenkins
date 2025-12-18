import requests as rq
import os
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# Prompt for the path to the ChromeDriver and the URL to scrape
driver_path = input("Enter the path to your ChromeDriver: ")
url = input("Enter the URL of the website to scrape images from: ")

# Output directory for downloaded images
output_dir = "output_images"


def fetch_page_source(driver_path, url):
    # Set up the Chrome WebDriver
    service = Service(executable_path=driver_path)
    driver = webdriver.Chrome(service=service)
    driver.get(url)
    print("Loading webpage...")

    # Wait for the page to load completely
    time.sleep(5)

    # Get the page's HTML content
    page_source = driver.page_source
    driver.quit()

    return page_source


def extract_image_links(page_source):
    # Parse the HTML content with BeautifulSoup
    soup = BeautifulSoup(page_source, "html.parser")
    img_tags = soup.find_all("img", src=True)
    return [img['src'] for img in img_tags]


def download_image(img_url, index, output_dir):
    try:
        # Determine the file extension
        extensions = [".jpeg", ".jpg", ".png", ".gif"]
        extension = ".jpg"
        for ext in extensions:
            if img_url.lower().endswith(ext):
                extension = ext
                break

        # Download the image and save it
        img_data = rq.get(img_url).content
        img_filename = os.path.join(output_dir, f"image_{index + 1}{extension}")
        with open(img_filename, "wb") as img_file:
            img_file.write(img_data)

        print(f"Image {index + 1} downloaded: {img_filename}")
    except Exception as e:
        print(f"Failed to download image {index + 1}: {e}")


def main():
    # Fetch the page source
    page_source = fetch_page_source(driver_path, url)

    # Extract image links
    img_links = extract_image_links(page_source)

    # Create the output directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Download each image
    for index, img_link in enumerate(img_links):
        print("Downloading image...")
        download_image(img_link, index, output_dir)

    print("Download Complete!!")


if __name__ == "__main__":
    main()
