import smtplib
import csv
from string import Template
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def load_template(file_path):
    """Load email template from a file."""
    with open(file_path, 'r', encoding='utf-8') as file:
        template_content = file.read()
    return Template(template_content)


def send_emails():
    """Send emails with grade information using the template."""
    # Load the email template
    template = load_template('template.txt')

    # Define your email address and password
    my_email = 'your_email@gmail.com'
    password = 'your_password'

    # Set up the SMTP server
    server = smtplib.SMTP(host='smtp.gmail.com', port=587)
    server.starttls()
    server.login(my_email, password)

    # Open the CSV file and read details
    with open('details.csv', 'r') as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')
        # Skip the header row
        next(csv_reader)

        for row in csv_reader:
            # Create the email message
            msg = MIMEMultipart()
            message_body = template.substitute(
                PERSON_NAME=row[0],
                MATH=row[2],
                ENG=row[3],
                SCI=row[4]
            )

            # Set up the parameters of the message
            msg['From'] = my_email
            msg['To'] = row[1]
            msg['Subject'] = 'Mid Term Grades'

            # Attach the message body to the email
            msg.attach(MIMEText(message_body, 'plain'))

            # Send the email
            server.send_message(msg)
            del msg

    # Terminate the SMTP session and close the connection
    server.quit()


if __name__ == '__main__':
    send_emails()
