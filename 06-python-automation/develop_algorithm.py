"""Verify approved users against their assigned devices."""

approved_users = ["elarson", "bmoreno", "sgilmore", "eraab", "gesparza"]
approved_devices = ["8rp2k75", "hl0s5o1", "4n482ts", "a307vir", "3rcv4w6"]

# Add and then revoke a temporary user, updating both parallel lists together.
approved_users.append("jhill")
approved_devices.append("5a6b7c8")
ind = approved_users.index("jhill")
device_to_remove = approved_devices[ind]
approved_users.remove("jhill")
approved_devices.remove(device_to_remove)


def login(username, device_id):
    """Check user approval and verify the corresponding assigned device."""
    if username in approved_users:
        print("The user", username, "is approved to access the system.")
        ind = approved_users.index(username)

        if device_id == approved_devices[ind]:
            print(device_id, "is the assigned device for", username)
        else:
            print(device_id, "is not their assigned device.")
    else:
        print("The username", username, "is not approved to access the system.")


if __name__ == "__main__":
    login("sgilmore", "4n482ts")
    login("sgilmore", "9999999")
    login("unknown", "4n482ts")
