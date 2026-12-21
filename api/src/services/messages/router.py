from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

import requests

from sqlalchemy import func
from sqlalchemy.orm import Session

from common.db import get_session
from .models import MessageRetrieve, MessageCreate
from .schemas import Message

router = APIRouter()

@router.get("/", response_model=list[MessageRetrieve])
def get_messages(db: Annotated[Session, Depends(get_session)]):
    return db.query(Message).where(Message.sent_at != None).all()

@router.post("/", response_model=MessageRetrieve)
def create_message(message: MessageCreate, db: Annotated[Session, Depends(get_session)]):
    created_message = Message(**message.model_dump())
    db.add(created_message)
    db.commit()
    db.refresh(created_message)

    return created_message

@router.post("/simulate-send", response_model=MessageRetrieve)
def simulate_message_send(db: Annotated[Session, Depends(get_session)]):
    message_to_send = db.query(Message).where(Message.sent_at == None).order_by(func.random()).first()
    if message_to_send is None:
        raise HTTPException(status_code=500, detail="No unsent messages found")
    r = requests.post("http://127.0.0.1/detect-spam/predict", json={"body": message_to_send.body})
    if r.ok:
        json = r.json()
        message_to_send.is_spam = json.get("is_spam")
    message_to_send.sent_at = func.now()
    db.commit()
    db.refresh(message_to_send)
    return message_to_send


@router.get("/{message_id}", response_model=MessageRetrieve)
def retrieve_message(message_id: int, db: Annotated[Session, Depends(get_session)]):
    message = db.get(Message, message_id)
    if message is None:
        raise HTTPException(status_code=404, detail="Not Found")
    return message

@router.post("/{message_id}/delete", response_model=MessageRetrieve)
def delete_message(message_id: int, db: Annotated[Session, Depends(get_session)]):
    message = db.get(Message, message_id)
    if message is None:
        raise HTTPException(status_code=404, detail="Not Found")

    message.deleted_at = func.now()
    db.commit()
    db.refresh(message)

    return message

@router.post("/{message_id}/restore", response_model=MessageRetrieve)
def restore_message(message_id: int, db: Annotated[Session, Depends(get_session)]):
    message = db.get(Message, message_id)
    if message is None:
        raise HTTPException(status_code=404, detail="Not Found")

    message.deleted_at = None
    db.commit()
    db.refresh(message)

    return message
