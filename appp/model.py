from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import Integer,String,ForeignKey,Text,UniqueConstraint
from appp import database

class Users(database.Base):
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    username : Mapped[str] = mapped_column(String(50))
    email : Mapped[str] = mapped_column(String(100),unique=True)
    password : Mapped[str] = mapped_column(String(255))
    role : Mapped[str] = mapped_column(String(50))


class Jobs(database.Base):
    __tablename__ = "jobs"
    id : Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    title : Mapped[str] = mapped_column(String(50))
    description : Mapped[str] = mapped_column(Text)
    location : Mapped[str] = mapped_column(String(200))
    salary : Mapped[int] = mapped_column(Integer)
    recruiter_id : Mapped[int] = mapped_column(ForeignKey("users.id"))

class Applications(database.Base):
    __tablename__ = "applications"
    __table_args__ = (UniqueConstraint("job_id","applicant_id"),)
    id : Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    job_id : Mapped[int] = mapped_column(ForeignKey("jobs.id"))
    applicant_id : Mapped[int] = mapped_column(ForeignKey("users.id"))
    status : Mapped[str] = mapped_column(String(50),default="pending")   