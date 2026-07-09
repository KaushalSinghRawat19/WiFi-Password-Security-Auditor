import string


COMMON_WIFI_PASSWORDS = {
    "password",
    "password123",
    "12345678",
    "123456789",
    "admin123",
    "qwerty123",
    "wifi12345",
    "internet",
    "welcome123",
}


def analyze_wifi_password(password):
    """Analyze the security strength of a Wi-Fi password."""

    score = 0
    recommendations = []

    if len(password) >= 12:
        score += 1
    else:
        recommendations.append(
            "Use at least 12 characters."
        )

    if len(password) >= 16:
        score += 1

    if any(character.isupper() for character in password):
        score += 1
    else:
        recommendations.append(
            "Add at least one uppercase letter."
        )

    if any(character.islower() for character in password):
        score += 1
    else:
        recommendations.append(
            "Add at least one lowercase letter."
        )

    if any(character.isdigit() for character in password):
        score += 1
    else:
        recommendations.append(
            "Add at least one number."
        )

    if any(
        character in string.punctuation
        for character in password
    ):
        score += 1
    else:
        recommendations.append(
            "Add at least one special character."
        )

    if password.lower() in COMMON_WIFI_PASSWORDS:
        return 0, "Very Weak", [
            "Avoid common or default-style Wi-Fi passwords."
        ]

    if score <= 2:
        strength = "Very Weak"
    elif score == 3:
        strength = "Weak"
    elif score == 4:
        strength = "Moderate"
    elif score == 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return score, strength, recommendations


def display_result(score, strength, recommendations):
    """Display the Wi-Fi password security audit result."""

    print("\n" + "=" * 55)
    print("          WI-FI PASSWORD SECURITY AUDITOR")
    print("=" * 55)

    print(f"Security Score : {score}/6")
    print(f"Strength Level : {strength}")

    if recommendations:
        print("\nSecurity Recommendations:")

        for index, recommendation in enumerate(
            recommendations,
            start=1
        ):
            print(f"{index}. {recommendation}")

    else:
        print(
            "\nNo major Wi-Fi password security issues detected."
        )


def main():
    print("Wi-Fi Password Security Audit")

    while True:
        password = input(
            "\nEnter a Wi-Fi password to audit "
            "(or type 'exit'): "
        )

        if password.lower() == "exit":
            print("Wi-Fi Password Security Auditor closed.")
            break

        score, strength, recommendations = (
            analyze_wifi_password(password)
        )

        display_result(
            score,
            strength,
            recommendations
        )


if __name__ == "__main__":
    main()