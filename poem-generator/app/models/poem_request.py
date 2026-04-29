from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime, timezone
from app.extensions import Base


class PoemRequest(Base):
    __tablename__ = "poem_requests"

    id           = Column(Integer, primary_key=True)
    theme        = Column(String(100))
    mood         = Column(String(50))
    stanza_count = Column(Integer)
    created_at   = Column(DateTime, default=lambda: datetime.now(timezone.utc))
