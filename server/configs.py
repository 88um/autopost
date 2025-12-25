import os
from sqlite3 import IntegrityError
from sqlalchemy.exc import IntegrityError as IERROR
from sqlalchemy import create_engine, Column, String, Boolean, JSON, DateTime, Integer
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from models.account import Account as AccountModel, AccountWrapper
from models.customer import Customer as CustomerModel
from models.logmodel import Log as LogModel
from models.user import User as UserModel
from datetime import datetime


current_dir = os.path.dirname(os.path.abspath(__file__))
database_path = os.path.join(current_dir, 'database', 'database.db')
engine = create_engine(f'sqlite:///{database_path}',connect_args={'check_same_thread': False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


# Account model
class Account(Base):
    __tablename__ = 'accounts'

    username = Column(String, primary_key=True)
    password = Column(String)
    owner = Column(String)
    ctx = Column(JSON)
    collab_id = Column(String)
    collab_acc = Column(JSON,default=None)
    paused = Column(Boolean, default=False)
    relogin = Column(Boolean, default=False)
    posts = Column(JSON)
    state = Column(JSON)
    configs = Column(JSON)
    credentials = Column(JSON)
    created_at = Column(DateTime, default=datetime.now)


class BackupAccount(Base):
    __tablename__ = 'backup'

    username = Column(String, primary_key=True)
    password = Column(String)
    owner = Column(String)
    ctx = Column(JSON)
    collab_id = Column(String)
    collab_acc = Column(JSON,default=None)
    paused = Column(Boolean, default=False)
    relogin = Column(Boolean, default=False)
    posts = Column(JSON)
    state = Column(JSON)
    configs = Column(JSON)
    credentials = Column(JSON)
    created_at = Column(DateTime, default=datetime.now)


class User(Base):
    __tablename__ = 'users'

    user_id = Column(String)
    username = Column(String, primary_key=True)
    pfp = Column(String)
    private = Column(Boolean)


class Log(Base):
    __tablename__ = 'logs'
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String)
    log = Column(String)


class Customer(Base):
    __tablename__ = 'customers'
    name = Column(String)
    user_id = Column(String, primary_key=True)
    channel_id = Column(String)
    expire_at = Column(DateTime)
    accounts = Column(JSON)