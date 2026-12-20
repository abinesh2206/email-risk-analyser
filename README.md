# Email Risk Analyzer

## Project overview
This Python program checks 10 made-up email examples and assigns each one a risk score and a Low, Medium or High label. It looks for pressure wording, requests for sensitive information, attachment references, shortened links, raw IP links and domains that may imitate well-known brands.

## Files
- `email_risk_analyzer.py` — program code
- `sample_emails.csv` — five safe and five suspicious sample emails

## Requirements
Python 3. No external packages are required.

## Run
Keep both files in the same folder and run:
```bash
python email_risk_analyzer.py
```
Press Enter to use `sample_emails.csv`, or enter another CSV filename with the same columns.

## Scoring rules
- Urgent or pressure wording: +1
- Sensitive information request: +3
- Attachment mention: +1
- Shortened link: +2
- Raw IP address link: +2
- Possible brand-lookalike domain: +3

Labels: 0–1 Low, 2–4 Medium, 5 or more High.

## Test data and privacy
All examples are fictional and created for this project. They do not contain real personal information. The example links use reserved `.test` domains or documentation-only IP addresses and should not be opened.

## Limitations and one possible false alarm
This is a rule-based learning project, not a complete email security product. A genuine message may use urgent wording or mention an attachment, so it could receive a Medium label even when it is safe. This is a possible false alarm. The program does not open links or download attachments.
