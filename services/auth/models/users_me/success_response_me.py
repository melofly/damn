from pydantic import BaseModel, EmailStr


class SuccessResponseMe(BaseModel):
    id: int
    username: str
    email: EmailStr
    is_enabled: bool