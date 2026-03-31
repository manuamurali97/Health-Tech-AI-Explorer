from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "HealthTech AI Explorer"
    api_prefix: str = "/api"
    allowed_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]


settings = Settings()

