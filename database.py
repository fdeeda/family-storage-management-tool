from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin,LoginManager

db=SQLAlchemy()
login_manager=LoginManager()

class Book(db.Model):
    __tablename__="books"
    id=db.Column(db.String(50),unique=True,primary_key=True)
    name=db.Column(db.String(100),index=True)
    type=db.Column(db.String(10),index=True)
    timestamp=db.Column(db.String(50),index=True)
    place=db.Column(db.String(100),index=True)
    imgdire=db.Column(db.String(50),index=True)
    belong=db.Column(db.String(50),index=True)
    searchtimes=db.Column(db.Integer,index=True,default=0)

class User(UserMixin,db.Model):
    __tablename__="users"
    id=db.Column(db.Integer,primary_key=True,unique=True,index=True)
    username=db.Column(db.String(20),index=True)
    password=db.Column(db.String(50),index=True)
    email=db.Column(db.String(50),index=True)
    have_email=db.Column(db.Boolean)
    timestamp=db.Column(db.String(50))