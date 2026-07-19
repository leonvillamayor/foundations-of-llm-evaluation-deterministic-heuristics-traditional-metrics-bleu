from pydantic import BaseModel, Field

class SupportResponse(BaseModel):
    ticket_id: str = Field(min_length=1)
    status: Literal["open", "pending", "resolved"]
    summary: str = Field(max_length=300)