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
        raise FileNotFoundError(
            f"Model file not found at {MODEL_PATH}. "
            "Run `python train_model.py` first to train the model."
        )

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

    is_phishing = prediction == 1

    return {
        "urls": urls,
        "keywords": found_keywords,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "status": "PHISHING" if is_phishing else "SAFE",
        "recommendation": (
            "Do not click links or share credentials."
            if is_phishing
            else None
        ),
    }


def print_results(result):
    print("\n========== RESULTS ==========")
    print(f"\nURLs Found: {len(result['urls'])}")

    if result["urls"]:
        print("\nDetected URLs:")
        for url in result["urls"]:
            print(url)

    if result["keywords"]:
        print("\nSuspicious Keywords Found:")
        print(", ".join(result["keywords"]))
    else:
        print("\nSuspicious Keywords Found: None")

    print(f"\nRisk Score: {result['risk_score']}")
    print(f"Risk Level: {result['risk_level']}")

    if result["status"] == "PHISHING":
        print("\nEMAIL STATUS: PHISHING")
        print(f"Recommendation: {result['recommendation']}")
    else:
        print("\nEMAIL STATUS: SAFE")


def main():
    try:
        model = load_model()
    except FileNotFoundError as error:
        print(f"Error: {error}")
        sys.exit(1)

    print("========== EMAIL ANALYZER ==========")
    email = input("\nPaste Email Content:\n\n")
    print_results(analyze_email(email, model))


if __name__ == "__main__":
    main()
