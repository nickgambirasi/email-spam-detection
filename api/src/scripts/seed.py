from argparse import ArgumentParser
import email
import email.policy
from io import BytesIO
import random
import sys
import tarfile
import urllib.request

from bs4 import BeautifulSoup
from sqlalchemy import func

from common.db import LocalSession, create_db_from_meta
from services.messages.schemas import Message

ROOT_URL = "https://spamassassin.apache.org/old/publiccorpus/{}"
FILES = ["20030228_easy_ham.tar.bz2", "20030228_hard_ham.tar.bz2", "20030228_spam.tar.bz2"]

def main():

    parser = ArgumentParser()
    parser.add_argument(
        "n_send",
        action="store",
        type=int,
        nargs="?",
        default=0,
        help="number of emails to initially mark as sent"
    )

    args = parser.parse_args()

    # create database from metadata
    create_db_from_meta()
    
    # query database to see if it already has messages in it
    with LocalSession() as session:
        message = session.query(Message).first()
        if message is not None:
            sys.exit("database already exists and contains messages")

    data = []

    for filename in FILES:
        file_url = ROOT_URL.format(filename)
        r = urllib.request.urlopen(file_url)

        if not (200 <= r.status < 400):
            print(f"Error retrieving file: {filename}")
            continue

        tar_bytes = BytesIO(r.read())

        with tarfile.open(fileobj=tar_bytes, mode="r:bz2") as tar:
            for member in tar:
                if member.isfile():
                    f = tar.extractfile(member)
                    if f is None:
                        print(f"Failed to get file object for member {member.name}")
                        continue
                    file_content = f.read()
                    email_msg = email.message_from_bytes(file_content, policy=email.policy.default)
                    subject = email_msg.get("Subject")
                    _body = email_msg.get_body()
                    body = None
                    if _body:
                        try:
                            _body = _body.get_content()
                        except Exception as e:
                            print(e)
                            continue
                        body_soup = BeautifulSoup(_body, "html.parser")
                        body = body_soup.get_text(separator=" ")

                    if subject is None and body is None:
                        continue

                    data.append(Message(subject=subject, body=body))

    if data:
        random.shuffle(data)

    n_send = args.n_send
    if n_send > len(data):
        sys.exit(f"Tried to mark {n_send} examples as sent but there are only {len(data)} total examples")

    for i in range(n_send):
        data[i].sent_at = func.now()

    with LocalSession() as session:
        session.add_all(data)
        session.commit()

    print("Successfully seeded database")
    sys.exit(0)
