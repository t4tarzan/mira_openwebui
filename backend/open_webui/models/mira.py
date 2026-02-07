"""
MIRA Database Models - SQLAlchemy models for all MIRA entities.
"""

import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


def gen_id():
    return str(uuid.uuid4())


class User(Base):
    __tablename__ = "mira_users"

    id = Column(String, primary_key=True, default=gen_id)
    email = Column(String, unique=True, nullable=False, index=True)
    name = Column(String, nullable=False)
    password_hash = Column(String, nullable=False)
    avatar_url = Column(String, nullable=True)
    preferred_language = Column(String, default="english")
    created_at = Column(DateTime, default=datetime.utcnow)

    students = relationship("Student", back_populates="user")


class Student(Base):
    __tablename__ = "mira_students"

    id = Column(String, primary_key=True, default=gen_id)
    user_id = Column(String, ForeignKey("mira_users.id"), nullable=False)
    name = Column(String, nullable=False)
    avatar_url = Column(String, nullable=True)
    grade = Column(String, default="Class 10")
    curriculum = Column(String, default="CBSE")
    preferred_language = Column(String, default="english")
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="students")


class Chat(Base):
    __tablename__ = "mira_chats"

    id = Column(String, primary_key=True, default=gen_id)
    title = Column(String, nullable=False)
    created_by = Column(String, ForeignKey("mira_users.id"), nullable=False)
    language_setting = Column(String, default="english,hindi,tamil")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    messages = relationship("Message", back_populates="chat", order_by="Message.created_at")
    participants = relationship("ChatParticipant", back_populates="chat")


class Message(Base):
    __tablename__ = "mira_messages"

    id = Column(String, primary_key=True, default=gen_id)
    chat_id = Column(String, ForeignKey("mira_chats.id"), nullable=False)
    sender_type = Column(String, nullable=False)  # "user" or "ai"
    sender_id = Column(String, nullable=True)
    content = Column(Text, nullable=False)
    translated_content = Column(Text, nullable=True)
    language = Column(String, default="english")
    created_at = Column(DateTime, default=datetime.utcnow)

    chat = relationship("Chat", back_populates="messages")


class Subject(Base):
    __tablename__ = "mira_subjects"

    id = Column(String, primary_key=True, default=gen_id)
    name = Column(String, nullable=False, unique=True)
    icon_name = Column(String, nullable=False)
    color_hex = Column(String, nullable=False)
    display_order = Column(Integer, default=0)

    topics = relationship("Topic", back_populates="subject")


class Topic(Base):
    __tablename__ = "mira_topics"

    id = Column(String, primary_key=True, default=gen_id)
    question = Column(Text, nullable=False)
    subject_id = Column(String, ForeignKey("mira_subjects.id"), nullable=False)
    grade = Column(String, default="Class 10")
    learner_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

    subject = relationship("Subject", back_populates="topics")


class ChatParticipant(Base):
    __tablename__ = "mira_chat_participants"

    id = Column(String, primary_key=True, default=gen_id)
    chat_id = Column(String, ForeignKey("mira_chats.id"), nullable=False)
    student_id = Column(String, ForeignKey("mira_students.id"), nullable=False)
    joined_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)

    chat = relationship("Chat", back_populates="participants")


class TranslationHistory(Base):
    __tablename__ = "mira_translation_history"

    id = Column(String, primary_key=True, default=gen_id)
    source_text = Column(Text, nullable=False)
    translated_text = Column(Text, nullable=False)
    source_lang = Column(String, nullable=False)
    target_lang = Column(String, nullable=False)
    user_id = Column(String, ForeignKey("mira_users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
