import smtplib
import socket
import re
import requests


# Step 1: Validate Email Format
def validate_email_format(user_email):
    pattern = r'^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$'
    if re.search(pattern, user_email):
        print("Validation 1: Syntax is Correct")
    else:
        print("Validation 1 FAILED: Incorrect Syntax, Email is Invalid!")
        exit()


# Step 2: Check DNS Records
def resolve_domain_dns(user_email, user_domain):
    try:
        dns_response = requests.get(f'https://dns.google/resolve?name={user_domain}&type=MX')
        dns_data = dns_response.json()

        if 'Answer' in dns_data:
            mx_server = dns_data['Answer'][0]['data'].split()[-1]
            print("Validation 2: DNS Resolution Successful - MX Server:", mx_server)
            return mx_server
        else:
            print(f"Validation 2 FAILED: Domain {user_domain} does not exist, Email is Invalid!")
            exit()
    except Exception as error:
        print("Validation 2 FAILED: Error during DNS resolution:", error)
        exit()


# Step 3: Verify Email with SMTP
def verify_email_via_smtp(user_email, user_domain, mx_server):
    try:
        # Fetch local machine's hostname
        local_hostname = socket.gethostname()

        # Set up the SMTP server connection (debug level 0 for minimal output)
        smtp_server = smtplib.SMTP()
        smtp_server.set_debuglevel(0)

        # Initiate SMTP conversation
        smtp_server.connect(mx_server)
        smtp_server.helo(local_hostname)
        smtp_server.mail(user_email)
        response_code, response_message = smtp_server.rcpt(str(user_email))
        smtp_server.quit()

        # Check if the response code is 250 (success)
        if response_code == 250:
            print("Validation 3: SMTP Response Positive")
            print(user_email, "is a VALID email address!")
        else:
            print("Validation 3 FAILED: The user", user_email.split(
                "@")[0], "does not exist, Email is Invalid!")
    except socket.error as smtp_error:
        print(f"Validation 3 HALTED: The domain {user_domain} might not have an SMTP server or restricts external scripts.")


# Main Execution
email_input = input("Please enter the Email address: ")
email_domain = email_input.split("@")[-1]
validate_email_format(email_input)  # Step 1: Format Validation
mx_server = resolve_domain_dns(email_input, email_domain)  # Step 2: DNS Resolution
verify_email_via_smtp(email_input, email_domain, mx_server)  # Step 3: SMTP Verification
