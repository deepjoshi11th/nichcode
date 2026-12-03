"""Pydantic models for request/response validation."""
from pydantic import BaseModel, Field


class SignupRequest(BaseModel):
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str


class UserResponse(BaseModel):
    id: str
    email: str


class ProfileDetailsRequest(BaseModel):
    sensitive_part: str


class ProfileDetailsResponse(BaseModel):
    id: str
    sensitive_part: str

class QRCodeRequest(BaseModel):
    text: str
    size: int = 5
    back_color: str = "#000000"
    fill_color: str = "#FFFFFF"
class Question(BaseModel):
    text: str
    semantic_id: str = Field(pattern=r"^[a-z][a-z0-9]*(?:_[a-z0-9]+)*$", description="semantic id for the question")
    options: list[Option]
    selected: str
    cont: bool

class Game(BaseModel):
    id: str
    userId: str
    questions: list[Question]

# In There are Two Judgements in this model. In gujarati bij menas seed. While this one is opposite of seed.
class BiJ(BaseModel):
    comformity: Judgement
    critical: Judgement

class Judgement(BaseModel):
    title: str
    justification: str

class Option(BaseModel):
    text: str
    semantic_id: str = Field(pattern=r"^[a-z][a-z0-9]*(?:_[a-z0-9]+)*$", description="semantic id for the option")