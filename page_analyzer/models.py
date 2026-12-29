from datetime import UTC, datetime

from sqlmodel import Field, SQLModel


class Url(SQLModel, table=True):
    __tablename__ = "urls"

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=255, unique=True)
    # Дата обязательно с часовым поясом: свежий SQLModel иначе даёт ValueError.
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))