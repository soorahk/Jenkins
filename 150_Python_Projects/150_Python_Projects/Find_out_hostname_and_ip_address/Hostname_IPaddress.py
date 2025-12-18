import socket

def resolve_hostname_to_ip():
    """
    Resolves a given hostname to its IP address.
    """
    hostname_input = input("Enter the website address (e.g., example.com): ")
    try:
        ip_address = socket.gethostbyname(hostname_input)
        print(f'Hostname: {hostname_input}')
        print(f'IP Address: {ip_address}')
    except socket.gaierror as error:
        print(f'Error: Invalid hostname. Details: {error}')

if __name__ == '__main__':
    resolve_hostname_to_ip()
