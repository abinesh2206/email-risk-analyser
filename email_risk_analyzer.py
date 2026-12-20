import csv
import re
from urllib.parse import urlparse

SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "ow.ly", "is.gd"}
BRANDS = ("paypal", "google", "microsoft", "amazon", "apple", "netflix")
URL_PATTERN = re.compile(r"https?://[^\s<>()\"']+", re.IGNORECASE)
IP_PATTERN = re.compile(r"^(?:\d{1,3}\.){3}\d{1,3}$")

URGENT_WORDS = ("immediately", "urgent", "account suspended", "act now", "final warning")
SENSITIVE_WORDS = ("password", "one-time password", "otp", "bank details", "card number",
                   "verify your login", "security code")


def get_domain(url):
    """Return a lowercase hostname without a leading www."""
    host = urlparse(url).hostname or ""
    return host.lower().removeprefix("www.")


def is_brand_lookalike(domain):
    """Flag a brand name used in a domain that is not the genuine brand domain."""
    for brand in BRANDS:
        if brand in domain and not (
            domain == brand + ".com" or domain.endswith("." + brand + ".com")
        ):
            return True
    return False


def analyze_email(email):
    """Return a score, risk label, reasons and extracted links for one email."""
    text = (email.get("subject", "") + " " + email.get("body", "")).lower()
    links = URL_PATTERN.findall(email.get("body", ""))
    reasons = []
    score = 0

    if any(word in text for word in URGENT_WORDS):
        score += 1
        reasons.append("Uses urgent or pressure-related wording.")

    if any(word in text for word in SENSITIVE_WORDS):
        score += 3
        reasons.append("Requests or mentions sensitive login or financial information.")

    if "attachment" in text or "attached file" in text:
        score += 1
        reasons.append("Mentions an attachment that should be checked carefully.")

    for link in links:
        domain = get_domain(link)
        if domain in SHORTENERS:
            score += 2
            reasons.append(f"Contains a shortened link ({domain}).")
        if IP_PATTERN.match(domain):
            score += 2
            reasons.append("Contains a link using a raw IP address.")
        if is_brand_lookalike(domain):
            score += 3
            reasons.append(f"Domain may imitate a known brand ({domain}).")

    # Avoid counting the same warning repeatedly.
    reasons = list(dict.fromkeys(reasons))
    if score >= 5:
        label = "High"
    elif score >= 2:
        label = "Medium"
    else:
        label = "Low"

    return {"score": score, "label": label, "reasons": reasons, "links": links}


def main():
    print("EMAIL RISK ANALYZER")
    print("-------------------")
    filename = input("Enter CSV file name [sample_emails.csv]: ").strip()
    if not filename:
        filename = "sample_emails.csv"

    try:
        with open(filename, newline="", encoding="utf-8") as file:
            emails = list(csv.DictReader(file))
    except FileNotFoundError:
        print("Error: CSV file not found. Keep it in the same folder as this program.")
        return

    for number, email in enumerate(emails, start=1):
        result = analyze_email(email)
        print(f"\nEmail {number}: {email['subject']}")
        print(f"Risk score: {result['score']} | Risk label: {result['label']}")
        print("Links:", ", ".join(result["links"]) if result["links"] else "None")
        print("Reasons:")
        if result["reasons"]:
            for reason in result["reasons"]:
                print("-", reason)
        else:
            print("- No listed warning signs were found.")


if __name__ == "__main__":
    main()
