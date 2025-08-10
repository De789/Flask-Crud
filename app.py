from fastapi import FastAPI 
from flask import Flask,render_template,request,redirect
from models import db,StudentModel

app=FastAPI()

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)


def create_table():
    pass