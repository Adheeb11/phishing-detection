import re
import sys
from pathlib import Path

import joblib

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "phishing_model.pkl"

KEYWORDS = [
    "urgent",
    "verify",
    "click here",
    "bank",
    "password",
    "login",
    "account suspended",
    "winner",
    "prize",
    "free",
    "security alert",
    "confirm",
    "claim",
    "payment",
    "otp",
]


def load_model():
    if not MODEL_PATH.exists():
        print(
            "Error: Model file not found.\n"
            f"Expected: {MODEL_PATH}\n"
            "Run `python train_model.py` first to train the model."
        )
        sys.exit(1)

    return joblib.load(MODEL_PATH)


def analyze_email(email, model):
    urls = re.findall(r"https?://\S+", email)

    found_keywords = [
        keyword
        for keyword in KEYWORDS
        if keyword.lower() in email.lower()
    ]

    risk_score = len(found_keywords) * 2 + len(urls) * 3
    prediction = model.predict([email])[0]

    if risk_score >= 10:
        risk_level = "HIGH"
    elif risk_score >= 5:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    print("\n========== RESULTS ==========")

    print(f"\nURLs Found: {len(urls)}")

    if urls:
        print("\nDetected URLs:")
        for url in urls:
            print(url)

    if found_keywords:
        print("\nSuspicious Keywords Found:")
        print(", ".join(found_keywords))
    else:
        print("\nSuspicious Keywords Found: None")

    print(f"\nRisk Score: {risk_score}")
    print(f"Risk Level: {risk_level}")

    if prediction == 1:
        print("\nEMAIL STATUS: PHISHING")
        print("Recommendation: Do not click links or share credentials.")
    else:
        print("\nEMAIL STATUS: SAFE")


def main():
    model = load_model()

    print("========== EMAIL ANALYZER ==========")
    email = input("\nPaste Email Content:\n\n")

    analyze_email(email, model)


if __name__ == "__main__":
    main()
