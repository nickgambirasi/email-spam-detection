from fastapi import APIRouter
import numpy as np

from .models import ForInference
from .objects import vectorizer, model
from .utils.preprocessing import remove_punctuation, remove_whitespace, convert_to_lowercase

router = APIRouter()

@router.post("/predict")
def predict(data: ForInference):
    message_content = data.body
    for f in [remove_punctuation, remove_whitespace, convert_to_lowercase]:
        message_content = f(message_content)
    x = vectorizer.transform([message_content])
    y = [int(_y) for _y in model.predict(x)]

    return {"is_spam": bool(y[0])}
