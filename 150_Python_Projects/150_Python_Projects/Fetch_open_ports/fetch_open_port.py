from socket import *
import time

# Record the start time of the scan
scan_start_time = time.time()


def perform_port_scan():
    # Get the target host from user input
    target_host = input('Enter the host to be scanned: ')

    # Resolve the IP address of the target host
    target_ip = gethostbyname(target_host)
    print('Starting scan on host:', target_ip)

    # Scan ports in the range 50 to 500
    for port in range(50, 500):
        # Create a new socket
        socket_obj = socket(AF_INET, SOCK_STREAM)

        # Attempt to connect to the target IP and port
        connection_status = socket_obj.connect_ex((target_ip, port))

        # Check if the port is open
        if connection_status == 0:
            print('Port %d: OPEN' % (port,))

        # Close the socket connection
        socket_obj.close()

    # Calculate and display the total time taken for the scan
    print('Time taken:', time.time() - scan_start_time)


# Execute the port scan function
perform_port_scan()
