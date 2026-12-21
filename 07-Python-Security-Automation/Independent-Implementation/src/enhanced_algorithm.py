
"""
Enhanced IP Allow List Management Algorithm

Project 07 - Python Security Automation

This module extends the original file update algorithm developed
during the Google Cybersecurity Professional Certificate
coursework completed in 2025.

The enhanced implementation is designed to address the duplicate
IP address removal defect identified during baseline testing
conducted in December 2026.

Planned functionality includes:
- Complete removal of designated IP addresses.
- Preservation of remaining IP address order.
- IPv4 and IPv6 address validation.
- File and input error handling.
- Execution summary generation.
- Preservation of original input files.
- Support for automated unit testing.

Development and testing use synthetic IP address data only.
This module does not directly enforce network access controls.
"""

from pathlib import Path
from ipaddress import ip_address



def is_valid_ip(address: str) -> bool:
    """
    Determine whether a string contains a valid IPv4 or IPv6 address.

    Args:
        address: IP address string to validate.

    Returns:
        True if the IP address is valid, otherwise False.
    """
    try:
        ip_address(address)
        return True

    except ValueError:
        return False


def read_ip_file(file_path: str | Path) -> list[str]:
    """
    Read IP address entries from a text file.

    Args:
        file_path: Path to the input text file.

    Returns:
        A list of IP address strings in their original order.

    Raises:
        FileNotFoundError: If the specified file does not exist.
        OSError: If the file cannot be read.
        UnicodeDecodeError: If the file cannot be decoded.
    """
    # Convert the supplied file path into a Path object.
    path = Path(file_path)

    # Read the contents of the input file.
    contents = path.read_text(encoding="utf-8-sig")

    # Split the contents into individual entries.
    ip_addresses = contents.split()

    # Return the list of IP address entries.
    return ip_addresses


def filter_ip_addresses(
    allow_list: list[str],
    remove_list: list[str]
) -> list[str]:
    """
    Remove all occurrences of designated IP addresses
    while preserving the order of remaining entries.

    Args:
        allow_list: List of original IP address strings.
        remove_list: List of IP addresses to remove.

    Returns:
        A new list containing the retained IP addresses.
    """
    # Convert the removal list into a set of IP address objects.
    removal_set = {
        ip_address(address) for address in remove_list
    }

    # Retain addresses that are not in the removal set.
    filtered_addresses = [
        address
        for address in allow_list
        if ip_address(address) not in removal_set
    ]

    # Return the filtered list.
    return filtered_addresses


def write_ip_file(
    file_path: str | Path,
    ip_addresses: list[str]
) -> None:
    """
    Write IP address entries to an output text file.

    Args:
        file_path: Path to the output text file.
        ip_addresses: List of IP address strings to write.

    Returns:
        None.

    Raises:
        OSError: If the output file cannot be written.
    """
    # Convert the supplied file path into a Path object.
    path = Path(file_path)

    # Convert the IP address list into newline-separated text.
    contents = "\n".join(ip_addresses)

    # Write the contents to the output file.
    path.write_text(contents, encoding="utf-8")


def generate_execution_summary(
    allow_list: list[str],
    remove_list: list[str],
    filtered_list: list[str]
) -> dict[str, int]:
    """
    Generate a summary of IP allow list processing results.

    Args:
        allow_list: Original IP address entries.
        remove_list: IP addresses designated for removal.
        filtered_list: IP address entries retained after filtering.

    Returns:
        A dictionary containing execution statistics.

    Raises:
        ValueError: If an original or removal IP address is invalid.
    """
    # Convert original and removal addresses into sets.
    original_set = {
        ip_address(address) for address in allow_list
    }

    removal_set = {
        ip_address(address) for address in remove_list
    }

    # Identify removal addresses found in the original allow list.
    matched_addresses = original_set & removal_set

    # Identify removal addresses not found in the original allow list.
    unmatched_addresses = removal_set - original_set

    # Calculate and organize execution statistics.
    summary = {
        "original_entries": len(allow_list),
        "removal_list_entries": len(remove_list),
        "unique_removal_addresses": len(removal_set),
        "removed_entries": len(allow_list) - len(filtered_list),
        "retained_entries": len(filtered_list),
        "matched_removal_addresses": len(matched_addresses),
        "unmatched_removal_addresses": len(unmatched_addresses)
    }

    # Return the execution summary.
    return summary



def process_allow_list(
    allow_file: str | Path,
    remove_file: str | Path,
    output_file: str | Path
) -> dict[str, int]:
    """
    Process an IP allow list using a designated removal list
    and write the filtered results to a separate output file.

    Args:
        allow_file: Path to the original allow list.
        remove_file: Path to the IP address removal list.
        output_file: Path to the updated allow list.

    Returns:
        A dictionary containing execution statistics.

    Raises:
        ValueError: If an IP address is invalid or the output
            file references either input file.
        FileNotFoundError: If a required file does not exist.
        OSError: If a file cannot be read or written.
        UnicodeDecodeError: If an input file cannot be decoded.
    """
    # Resolve the supplied file paths.
    allow_path = Path(allow_file).resolve()
    remove_path = Path(remove_file).resolve()
    output_path = Path(output_file).resolve()

    # Prevent the output file from overwriting either input file.
    for input_path in (allow_path, remove_path):
        if output_path == input_path:
            raise ValueError(
                "The output file must be separate from both input files."
            )

        # Detect existing files that reference the same underlying file.
        if output_path.exists() and input_path.exists():
            if output_path.samefile(input_path):
                raise ValueError(
                    "The output file references an original input file."
                )

    # Read the original allow list and removal list.
    allow_entries = read_ip_file(allow_path)
    remove_entries = read_ip_file(remove_path)

    # Validate every address in the original allow list.
    for address in allow_entries:
        if not is_valid_ip(address):
            raise ValueError(
                f"Invalid IP address in allow list: {address}"
            )

    # Validate every address in the removal list.
    for address in remove_entries:
        if not is_valid_ip(address):
            raise ValueError(
                f"Invalid IP address in removal list: {address}"
            )

    # Remove all occurrences of designated IP addresses.
    filtered_entries = filter_ip_addresses(
        allow_entries,
        remove_entries
    )

    # Generate execution statistics.
    summary = generate_execution_summary(
        allow_entries,
        remove_entries,
        filtered_entries
    )

    # Write the filtered entries to the separate output file.
    write_ip_file(output_path, filtered_entries)

    # Return the execution summary.
    return summary
