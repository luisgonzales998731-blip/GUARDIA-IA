from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator

Answer = Literal["yes", "no", "partial", "unknown", "not_applicable"]

class AssessmentRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    system_name: str = Field(min_length=2, max_length=120)
    organization: str = Field(default="No especificada", max_length=120)
    purpose: str = Field(min_length=10, max_length=1200)
    deployment_context: str = Field(default="No especificado", max_length=600)
    answers: dict[str, Answer]
    reviewer: str = Field(default="Revisión humana pendiente", max_length=120)

    @field_validator("answers")
    @classmethod
    def validate_answers_size(cls, value):
        if len(value) > 200:
            raise ValueError("Demasiadas respuestas para una evaluación.")
        return value
