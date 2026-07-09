# Wi-Fi Password Security Auditor

A Python-based command-line security tool that evaluates the strength of Wi-Fi passwords using password length, character diversity, and common password detection.

## Features

- Evaluates Wi-Fi password security
- Checks password length
- Detects uppercase and lowercase characters
- Checks for numeric characters
- Detects special characters
- Identifies common or default-style Wi-Fi passwords
- Generates a security score
- Provides security recommendations
- Classifies passwords from Very Weak to Very Strong

## Technologies Used

- Python
- String Module

## How It Works

The application analyzes a user-provided Wi-Fi password using multiple security criteria.

Each satisfied security criterion contributes to the final security score. The password is then classified into one of the following levels:

- Very Weak
- Weak
- Moderate
- Strong
- Very Strong

The application also provides recommendations for improving weak Wi-Fi passwords.

## Run the Project

Clone the repository and navigate to the project directory.

```bash
git clone YOUR_REPOSITORY_URL
cd WiFi-Password-Security-Auditor
```

Run the application.

```bash
python3 main.py
```

## Project Structure

```text
WiFi-Password-Security-Auditor/
├── main.py
├── README.md
└── .gitignore
```

## Disclaimer

This project is intended strictly for educational and security-awareness purposes.

The application only analyzes passwords manually entered by the user. It does not access Wi-Fi networks, retrieve stored passwords, capture network traffic, or perform password cracking.

## Author

Kaushal Singh Rawat
InternID - CITS4263
