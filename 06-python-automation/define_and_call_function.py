"""Demonstrate reusable security alerts and allow-list formatting."""


def alert():
    """Print a security investigation notice three times."""
    for _ in range(3):
        print("Potential security issue. Investigate further.")


def list_to_string():
    """Print the approved usernames as a comma-separated string."""
    username_list = ["elarson", "bmoreno", "tshah", "sgilmore", "eraab", "gesparza", "alevitsk", "wjaffrey"]
    sum_variable = ""

    for username in username_list:
        sum_variable = sum_variable + username + ", "

    print(sum_variable)


if __name__ == "__main__":
    # Run both functions when this script is executed directly.
    alert()
    list_to_string()
