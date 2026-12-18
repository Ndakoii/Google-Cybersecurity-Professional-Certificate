"""Remove revoked IP addresses from a whitespace-delimited allow-list file."""

import argparse
from pathlib import Path


def update_file(import_file, remove_list):
    """Remove each IP in remove_list from import_file and rewrite the file."""
    with open(import_file, "r", encoding="utf-8") as file:
        ip_addresses = file.read()

    ip_addresses = ip_addresses.split()

    # Iterate over a copy so adjacent revoked entries are not skipped.
    for element in ip_addresses.copy():
        if element in remove_list:
            ip_addresses.remove(element)

    ip_addresses = " ".join(ip_addresses)

    with open(import_file, "w", encoding="utf-8") as file:
        file.write(ip_addresses)


def main():
    parser = argparse.ArgumentParser(
        description="Remove revoked IP addresses from an allow-list text file."
    )
    parser.add_argument("import_file", type=Path, help="path to the allow-list file")
    parser.add_argument(
        "remove_list",
        nargs="+",
        help="one or more IP addresses to remove from the allow list",
    )
    args = parser.parse_args()

    update_file(args.import_file, args.remove_list)
    with open(args.import_file, "r", encoding="utf-8") as file:
        print(file.read())


if __name__ == "__main__":
    main()
