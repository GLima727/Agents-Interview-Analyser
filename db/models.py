from sqlalchemy import Column, DateTime, Integer, String, Text
from sqlalchemy.sql import func

from db.database import Base
 
class Analysis(Base):
    __tablename__ = "analyses"

    id = Column(Integer, primary_key=True, index=True)
    transcript = Column(Text, nullable=False)
    summary = Column(Text, nullable=False)
    pain_points = Column(Text, nullable=False)   # JSON array string
    objections = Column(Text, nullable=False)    # JSON array string
    next_action = Column(Text, nullable=False)
    sentiment_rep = Column(String, nullable=False)
    sentiment_customer = Column(String, nullable=False)
    win_probability = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=func.now())
