import random
import string
import progressbar

def get_email_count():
    """Prompt user for the number of email addresses and validate input."""
    count_input = input("How many email addresses do you need?: ")
    try:
        count = int(count_input)
        return count
    except ValueError:
        print("Invalid input. Please enter an integer value.")
        return get_email_count()

def generate_random_email():
    """Generate a random email address with a length between 1-20 characters."""
    extensions = ['com', 'net', 'org', 'gov']
    domains = [
        'gmail', 'yahoo', 'comcast', 'verizon', 'charter', 'hotmail',
        'outlook', 'frontier'
    ]

    domain = random.choice(domains)
    extension = random.choice(extensions)
    account_length = random.randint(1, 20)

    account_name = ''.join(
        random.choices(string.ascii_lowercase + string.digits, k=account_length)
    )

    email = f"{account_name}@{domain}.{extension}"
    return email

def main():
    # Get the number of email addresses to generate
    num_emails = get_email_count()

    print("Creating email addresses...")
    print("Progress: ")

    # Setup progress bar
    progress = progressbar.ProgressBar(maxval=num_emails)
    progress.start()

    # List to hold generated email addresses
    email_list = []

    # Generate emails
    for i in range(num_emails):
        email_list.append(generate_random_email())
        progress.update(i + 1)

    progress.finish()
    print("Creation completed.")

    # Print the generated email addresses
    for email in email_list:
        print(email)

if __name__ == "__main__":
    main()
