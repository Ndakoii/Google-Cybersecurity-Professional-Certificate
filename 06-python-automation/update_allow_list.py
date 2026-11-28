"""Automated IP Allow List Updater.

Course 7 — Automate Cybersecurity Tasks with Python
Maintains an IP allow list file (`allow_list.txt`) by parsing existing entries
and removing revoked or unauthorized IP addresses.
"""

from pathlib import Path


def update_file(import_file: str, remove_list: list[str]) -> list[str]:
    """Remove revoked IP addresses from an allow list file.

    Args:
        import_file: Path to the whitespace-delimited IP allow list file.
        remove_list: List of IP addresses that should be revoked from access.

    Returns:
        The updated list of permitted IP addresses written back to the file.
    """
    file_path = Path(import_file)

    # Read the current allow list contents safely using a context manager.
    with file_path.open("r", encoding="utf-8") as file:
        ip_addresses = file.read().split()

    # Filter out any IP addresses present in the removal set while preserving order.
    revoked_ips = set(remove_list)
    updated_ips = [ip for ip in ip_addresses if ip not in revoked_ips]

    # Write the sanitized allow list back to the source file.
    with file_path.open("w", encoding="utf-8") as file:
        file.write("\n".join(updated_ips) + ("\n" if updated_ips else ""))

    return updated_ips


if __name__ == "__main__":
    # Placeholder lab inputs — update with actual Coursera lab values when testing.
    ALLOW_LIST_FILE = "allow_list.txt"
    IPS_TO_REMOVE = [
        "192.168.97.225",
        "192.168.158.170",
        "192.168.201.40",
        "192.168.58.57",
    ]

    # Example invocation (uncomment after creating a sample allow_list.txt):
    # remaining = update_file(ALLOW_LIST_FILE, IPS_TO_REMOVE)
    # print(f"Updated allow list ({len(remaining)} entries remaining).")
    print("update_allow_list.py scaffold ready. Provide allow_list.txt to execute.")
