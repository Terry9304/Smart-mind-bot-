from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import BigInteger, Integer, String, DateTime
from datetime import datetime
class Base(DeclarativeBase):
    pass
class User(Base):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    lang: Mapped[str] = mapped_column(String(2), default='ru')
    plan: Mapped[str] = mapped_column(String(20), default='free')
    quota_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    smart_quota: Mapped[int] = mapped_column(Integer, default=3)
    resume_quota: Mapped[int] = mapped_column(Integer, default=1)
    insta_quota: Mapped[int] = mapped_column(Integer, default=3)
    lang_quota: Mapped[int] = mapped_column(Integer, default=3)
    pdf_quota: Mapped[int] = mapped_column(Integer, default=1)
    referral: Mapped[str | None] = mapped_column(String(64), default=None)
