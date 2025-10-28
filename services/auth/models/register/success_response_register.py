from pydantic import BaseModel, ConfigDict, EmailStr, model_validator


class SuccessResponse(BaseModel):
    detail: str


