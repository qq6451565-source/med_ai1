from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)
    sender_id = Column(Integer, ForeignKey("users.id"))  # kim yuborgan
    receiver_id = Column(Integer, ForeignKey("users.id"))  # kimga yuborgan
    message = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_ai = Column(Boolean, default=False)  # Agar AI yuborgan bo'lsa

    sender = relationship("User", foreign_keys=[sender_id])
    receiver = relationship("User", foreign_keys=[receiver_id])