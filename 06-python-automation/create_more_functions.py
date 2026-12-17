"""Analyze monthly failed logins and flag unusual daily login activity."""

failed_login_list = [119, 101, 99, 91, 92, 105, 108, 85, 88, 90, 264, 223]


def analyze_logins(username, current_day_logins, average_day_logins):
    """Print account login counts and return the current-to-average ratio."""
    print("Current day login total for", username, "is", current_day_logins)
    print("Average logins per day for", username, "is", average_day_logins)
    login_ratio = current_day_logins / average_day_logins
    return login_ratio


if __name__ == "__main__":
    print(sorted(failed_login_list))
    print(max(failed_login_list))

    login_analysis = analyze_logins("ejones", 9, 3)

    if login_analysis >= 3:
        print("Alert! This account has more login activity than normal.")
