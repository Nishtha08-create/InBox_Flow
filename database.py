import logging
from sqlalchemy import create_engine, Column, String, Float, Boolean, DateTime, Text, Integer
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

logger = logging.getLogger(__name__)

DATABASE_URL = "sqlite:///./inboxflow.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class UserDB(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    encrypted_token = Column(Text, nullable=True)
    is_authenticated = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_login = Column(DateTime, default=datetime.utcnow)


class EmailDB(Base):
    __tablename__ = "emails"

    id = Column(String(100), primary_key=True)
    user_email = Column(String(255), nullable=False, index=True)
    thread_id = Column(String(100))
    subject = Column(Text, default="")
    sender_name = Column(String(255), default="")
    sender_email = Column(String(255), default="")
    snippet = Column(Text, default="")
    body = Column(Text, default="")
    date = Column(DateTime)
    is_read = Column(Boolean, default=False)
    category = Column(String(50), default="Personal")
    urgency_score = Column(Float, default=0.5)
    is_classified = Column(Boolean, default=False)
    labels = Column(Text, default="")  # JSON string
    attachments = Column(Text, default="")  # JSON string
    fetched_at = Column(DateTime, default=datetime.utcnow)


class DraftDB(Base):
    __tablename__ = "drafts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_email = Column(String(255), nullable=False, index=True)
    email_id = Column(String(100), nullable=False)
    subject = Column(Text, default="")
    body = Column(Text, default="")
    tone = Column(String(50), default="professional")
    gmail_draft_id = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


def init_db():
    """Create all tables."""
    Base.metadata.create_all(bind=engine)
    logger.info("Database initialized successfully")


def get_db():
    """Get database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
