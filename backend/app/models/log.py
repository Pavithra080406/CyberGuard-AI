from pydantic import BaseModel
from datetime import datetime

class LogMetadata(BaseModel):
    filename: str
    filepath: str
    uploaded_at: datetime