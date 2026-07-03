# Email Phishing Detection

A Python tool that classifies email content as **phishing** or **safe** using machine learning, with additional rule-based checks for suspicious keywords and URLs.

## How It Works

The analyzer combines two approaches:

1. **Machine learning** — A TF-IDF vectorizer + Multinomial Naive Bayes classifier trained on labeled email samples.
2. **Rule-based scoring** — Flags suspicious keywords (e.g. "urgent", "verify", "click here") and URLs, then assigns a risk score and level (LOW / MEDIUM / HIGH).

The final verdict (`PHISHING` or `SAFE`) comes from the ML model. The risk score provides extra context about potentially dangerous content.

## Project Structure

```
phishing detection/
├── dataset/
│   └── emails.csv          # Training data (text + label)
├── model/
│   └── phishing_model.pkl  # Saved model (created after training)
├── static/
│   ├── css/style.css       # Frontend styles
│   └── js/app.js           # Frontend logic
├── templates/
│   └── index.html          # Web UI
├── app.py                  # Flask web server
├── detect_email.py         # CLI email analyzer
├── train_model.py          # Train and save the model
├── requirements.txt        # Python dependencies
└── README.md
```

## Requirements

- Python 3.8+
- pandas
- scikit-learn
- joblib
- flask

## Setup

```powershell
cd "path\to\phishing detection"
pip install -r requirements.txt
```

## Training the Model

Train (or retrain) the classifier on `dataset/emails.csv`:

```powershell
python train_model.py
```

This splits the data 80/20 for training and testing, prints accuracy and a confusion matrix, and saves the model to `model/phishing_model.pkl`.

Run this again whenever you update the dataset.

## Web Frontend

Start the Flask server:

```powershell
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser, paste email content, and click **Analyze Email**. Results show the status, risk level, detected URLs, and suspicious keywords.

## CLI Analyzer

```powershell
python detect_email.py
```

Paste email content when prompted. The tool will report:

- Detected URLs
- Suspicious keywords found
- Risk score and risk level
- Email status (PHISHING or SAFE)

### Example Output

```
========== RESULTS ==========

URLs Found: 1

Detected URLs:
http://secure-login.fake.com

Suspicious Keywords Found: urgent, verify, click here

Risk Score: 11
Risk Level: HIGH

EMAIL STATUS: PHISHING
Recommendation: Do not click links or share credentials.
```

## Dataset Format

`dataset/emails.csv` uses two columns:

| Column | Description |
|--------|-------------|
| `text` | Email subject or body text |
| `label` | `1` = phishing, `0` = safe |

Example:

```csv
text,label
"URGENT! Verify your account now",1
"Meeting scheduled for tomorrow",0
```

The current dataset contains **974** labeled samples (322 phishing, 652 safe).

## Limitations

- The model is trained on a small, synthetic dataset and is intended for learning and demonstration — not production use.
- It analyzes pasted text only; it does not parse full email headers, attachments, or HTML.
- Legitimate emails that mention words like "payment" or "confirm" may be flagged by the keyword scorer even when the ML model classifies them as safe.
- Always treat results as one signal among many; never rely on this tool alone for security decisions.

## License

For educational and personal use.
