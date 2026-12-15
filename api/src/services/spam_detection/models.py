from pydantic import BaseModel

class ForInference(BaseModel):
    """pydantic model for message content given to model for inference"""
    body: str