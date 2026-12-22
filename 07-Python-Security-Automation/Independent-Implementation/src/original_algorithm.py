"""
Original Algorithm Reproduction

Project 07 - Python Security Automation

This module reproduces the file update algorithm developed
during the Google Cybersecurity Professional Certificate
coursework completed in 2025.

The original algorithm logic is adapted for independent
testing using synthetic IP address data.
"""


def update_allow_list(import_file, remove_list):
    """
    Update an IP address allow list by removing matching
    IP addresses contained in a removal list.
    """
    # Open and read the allow list file.
    with open(import_file, "r", encoding="utf-8") as file:
        ip_addresses = file.read()

    # Convert the file contents into a list of IP addresses.
    ip_addresses = ip_addresses.split()

    # Iterate through the removal list.
    for element in remove_list:

        # Check whether the IP address exists in the allow list.
        if element in ip_addresses:

            # Remove the matching IP address.
            ip_addresses.remove(element)

    # Convert the updated list into a newline-separated string.
    ip_addresses = "\n".join(ip_addresses)

    # Write the updated contents back to the allow list file.
    with open(import_file, "w", encoding="utf-8") as file:
        file.write(ip_addresses)