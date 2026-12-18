from argparse import ArgumentParser
from dotenv import dotenv_values
import requests
import sys

API_URL = dotenv_values().get("API_URL", None)

def main() -> None:
    parser = ArgumentParser(description="cli interface for email spam detection")
    parser.add_argument(
        "email_body",
        type=str,
        action="store",
        nargs="?",
        help="email message content. if left blank, user will be prompted to input email body"
    )

    args = parser.parse_args()

    if API_URL is None:
        sys.exit("Cannot connect to backend - url not found")

    content = args.email_body or input("Enter email content: ")
    if not content:
        sys.exit("email content not provided")

    request_data = {"body": content}
    
    r = requests.post(
        f"{API_URL}/detect-spam/predict",
        json=request_data
    )

    if not r.ok:
        print(f"Request generated the following status code: {r.status_code}")

    r_data = r.json()
    print("This message is likely spam." if r_data.get("is_spam") else "This message is likely not spam.")
