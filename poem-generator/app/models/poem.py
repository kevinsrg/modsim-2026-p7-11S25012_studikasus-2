from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from datetime import datetime, timezone
from app.extensions import Base


class Poem(Base):
    __tablename__ = "poems"

    id         = Column(Integer, primary_key=True)
    title      = Column(String(200))
    content    = Column(Text)
    request_id = Column(Integer, ForeignKey("poem_requests.id"))
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
