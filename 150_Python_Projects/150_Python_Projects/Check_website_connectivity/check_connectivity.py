import csv
import requests

# Dictionary to store website status
website_status = {"Website": "Status"}


def check_website_status(file_path):
    """
    Checks the status of websites listed in the provided file and updates the website_status dictionary.

    Args:
        file_path (str): Path to the file containing the list of websites.
    """
    with open(file_path, "r") as file:
        for line in file:
            website = line.strip()
            try:
                response = requests.get(website)
                status = "working" if response.status_code == 200 else "not working"
            except requests.RequestException:
                status = "not working"  # Handle any request exceptions (e.g., network issues)

            website_status[website] = status


def save_status_to_csv(output_file):
    """
    Saves the website status dictionary to a CSV file.

    Args:
        output_file (str): Path to the output CSV file.
    """
    with open(output_file, "w", newline="") as file:
        csv_writer = csv.writer(file)
        for website, status in website_status.items():
            csv_writer.writerow([website, status])


def main():
    # File paths
    input_file_path = r"D:\200_Projects\Python 200+ Projects Source Codes\Check_website_connectivity\websites.txt"
    output_file_path = "website_status.csv"

    # Check website statuses and save them to a CSV file
    check_website_status(input_file_path)
    save_status_to_csv(output_file_path)


if __name__ == "__main__":
    main()
