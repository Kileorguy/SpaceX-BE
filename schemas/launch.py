from pydantic import BaseModel


class LaunchResponse(BaseModel):
    id: int
    name: str | None
    status: str | None
    success: bool | None

    model_config = {
        "from_attributes": True
    }