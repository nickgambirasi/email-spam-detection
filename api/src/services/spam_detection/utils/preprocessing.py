import re
import string

_WHITESPACE_TO_REMOVE = rf"[{re.escape(string.whitespace)}]"
_PUNCTUATION_TO_REMOVE = rf"[{re.escape(string.punctuation)}]"

def remove_punctuation(s: str) -> str:
    return re.sub(_PUNCTUATION_TO_REMOVE, "", s)

def remove_whitespace(s: str) -> str:
    return re.sub(_WHITESPACE_TO_REMOVE, " ", s)

def convert_to_lowercase(s: str) -> str:
    return s.lower()