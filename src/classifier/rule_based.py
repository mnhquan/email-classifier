import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SAMPLES = ROOT / "data" / "samples" / "emails.json"

def load_emails():
    with SAMPLES.open(encoding="utf-8") as file:
        return json.load(file)

PARTNERS = {"partner@studio.example"}
IMPORTANT_PHRASES = (
    "mời phỏng vấn",
    "thư mời làm việc",
    "tự động gia hạn",
    "thu phí tháng tiếp theo",
    "invation to"
)
SPAM_PHRASES = ("flash sale", "giảm giá", "đã thích bài viết")

def classify(email):
    sender = (email.get("sender") or "").strip().casefold()
    subject = email.get("subject") or ""
    body = email.get("body") or ""
    text = " ".join(f"{subject} {body}".casefold().split())

    if sender in PARTNERS or any(phrase in text for phrase in IMPORTANT_PHRASES):
        return "Important"
    if any(phrase in text for phrase in SPAM_PHRASES):
        return "Spam"
    return "Normal"

def main():
    emails = load_emails()
    correct = 0
    for email in emails:
        predicted = classify(email)
        expected = email["label"]
        if predicted == expected:
            correct += 1
        else:
            print(f"{email['id']} | dự đoán {predicted} | kỳ vọng {expected}")
    print(f"Đúng {correct}/{len(emails)}")

if __name__ == "__main__":
    main()
