from pydantic import BaseModel


class ProgressUpdateRequest(BaseModel):
    user_id: int
    success: bool
