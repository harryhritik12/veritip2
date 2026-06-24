from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Sender(Base):
    __tablename__ = "senders"

    id = Column(Integer, primary_key=True, index=True)
    handle = Column(String, unique=True, index=True, nullable=False)
    sebi_registered = Column(Boolean, default=False)
    sebi_reg_number = Column(String, nullable=True)
    risk_score = Column(Float, default=0.0)  # Historical risk based on their past flagged tips
    created_at = Column(DateTime, default=datetime.utcnow)

    tips = relationship("Tip", back_populates="sender_rel")

class Tip(Base):
    __tablename__ = "tips"

    id = Column(Integer, primary_key=True, index=True)
    raw_text = Column(Text, nullable=False)
    ticker = Column(String, index=True, nullable=False)
    price = Column(Float, nullable=True)
    sender = Column(String, ForeignKey("senders.handle"), nullable=False)
    channel = Column(String, nullable=True)  # Name of Telegram channel or YouTube URL
    timestamp = Column(DateTime, default=datetime.utcnow)

    sender_rel = relationship("Sender", back_populates="tips")
    verdict = relationship("Verdict", back_populates="tip", uselist=False, cascade="all, delete-orphan")

class Verdict(Base):
    __tablename__ = "verdicts"

    id = Column(Integer, primary_key=True, index=True)
    tip_id = Column(Integer, ForeignKey("tips.id"), unique=True, nullable=False)
    manipulation_score = Column(Float, default=0.0)
    
    # Flags aggregated during verification
    is_registered_advisor = Column(Boolean, default=False)
    has_volume_anomaly = Column(Boolean, default=False)
    has_signature_match = Column(Boolean, default=False)
    
    # Language Risk Cards / Verdict outputs
    verdict_english = Column(Text, nullable=True)
    verdict_hindi = Column(Text, nullable=True)
    verdict_tamil = Column(Text, nullable=True)
    verdict_telugu = Column(Text, nullable=True)
    
    generated_at = Column(DateTime, default=datetime.utcnow)

    tip = relationship("Tip", back_populates="verdict")
