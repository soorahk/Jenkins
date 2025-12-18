from selenium.webdriver.common.action_chains import ActionChains
from optparse import OptionParser
from selenium import webdriver
import pandas as pd
import time
import sys
import re

# Regex patterns for extracting names and headlines
name_pattern = r"\n(.+?)\n"
headline_pattern = r'occupation\n(.+?)\n'

# Help menu
usage = """
<Script> [Options]

[Options]
    -h, --help        Show this help message and exit.
    -e, --email       Enter login email
    -p, --password    Enter login password
    -s, --skills      Flag to scrape each profile and extract skills

Operation Modes:
> Basic Mode
    Scrapes LinkedIn connections with their Name, Headline, and Profile link.
> Skills Scraper Mode (-s/--skills)
    Scrapes connections and visits each profile to extract their skills.
"""

# Load args
parser = OptionParser(usage=usage)
parser.add_option("-e", "--email", dest="email", help="Enter login email")
parser.add_option("-p", "--password", dest="password", help="Enter login password")
parser.add_option("-s", "--skills", action="store_true", dest="skills",
                  help="Flag to scrape each profile and extract skills")


def login_to_linkedin(email, password):
    """Automated LinkedIn login function"""
    driver = webdriver.Chrome("chromedriver.exe")
    driver.get("https://www.linkedin.com")

    # Fill login credentials
    driver.find_element_by_name("session_key").send_keys(email)
    driver.find_element_by_name("session_password").send_keys(password)
    driver.find_element_by_class_name("sign-in-form__submit-button").click()

    # Verify successful login
    if driver.title == "LinkedIn":
        return driver
    else:
        print("Invalid email or password.")
        driver.quit()
        sys.exit()


def scrape_basic_info(driver):
    """Scrape basic connection details: names, headlines, and profile links"""
    driver.get("https://www.linkedin.com/mynetwork/invite-connect/connections/")

    # Scroll to load all connections
    last_height = driver.execute_script("return document.body.scrollHeight")
    while True:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(3)  # Wait for new data to load
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(3)
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height

    # Extract names and headlines
    details_elements = driver.find_elements_by_class_name("mn-connection-card__details")
    details_text = [element.text for element in details_elements]
    names, headlines = [], []
    for detail in details_text:
        try:
            names.append(re.search(name_pattern, detail).group(1))
        except:
            names.append(" ")
        try:
            headlines.append(re.search(headline_pattern, detail).group(1))
        except:
            headlines.append(" ")

    # Extract profile links
    links_elements = driver.find_elements_by_tag_name('a')
    links = []
    for element in links_elements:
        link = element.get_attribute("href")
        if "https://www.linkedin.com/in" in link and link not in links:
            links.append(link)

    return driver, names, headlines, links


def scrape_skills(driver, profile_links):
    """Scrape skills from each profile"""
    skills_list = []
    for profile_link in profile_links:
        driver.get(profile_link)

        # Scroll to load all skills
        last_height = driver.execute_script("return document.body.scrollHeight")
        while True:
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(3)
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2);")
            time.sleep(3)
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            new_height = driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height

        # Find and click the "See more" button for skills
        buttons = driver.find_elements_by_tag_name('button')
        for button in buttons:
            if button.get_attribute("data-control-name") == "skill_details":
                actions = ActionChains(driver)
                actions.move_to_element(button).click().perform()
                break

        # Extract skills
        skills_elements = driver.find_elements_by_xpath(
            "//*[starts-with(@class,'pv-skill-category-entity__name-text')]")
        profile_skills = [skill.text for skill in skills_elements]
        skills_list.append(" -- ".join(profile_skills))

    return driver, skills_list


def save_to_csv(names, headlines, links, skills):
    """Save the scraped data to a CSV file"""
    if skills is None:
        skills = [None] * len(names)
    data = {"Name": names, "Headline": headlines, "Link": links, "Skills": skills}
    df = pd.DataFrame(data)
    df.to_csv("linkedin_connections.csv", index=False)


if __name__ == "__main__":
    (options, args) = parser.parse_args()

    email = options.email
    password = options.password
    scrape_skills_flag = options.skills

    driver = login_to_linkedin(email, password)  # Log in
    print("Login successful!")
    print("Starting to scrape connections...")
    driver, names, headlines, links = scrape_basic_info(driver)  # Basic scrape
    print(f"Basic scrape completed. {len(names)} connections found.")

    if scrape_skills_flag:
        print("Starting to scrape skills...")
        driver, skills_list = scrape_skills(driver, links)  # Skills scrape
        print("Skills scrape completed.")
        save_to_csv(names, headlines, links, skills_list)  # Save data
    else:
        save_to_csv(names, headlines, links, None)  # Save data

    print("Scraping completed.")
    driver.quit()
