
# models.py

from datetime import datetime
from marshmallow_sqlalchemy import fields

from config import db, ma

import pytz

class Note(db.Model):
    __tablename__ = "Notes"
    __tableschema__ = {"schema": "CW2"}
    ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Person_id = db.Column(db.Integer, db.ForeignKey("Cw2.Person.Person_id"))
    Content = db.Column(db.String)
    Statistics = db.Column(db.String)
    Saved_Trails = db.Column(db.String)
    Date_added = db.Column(
        db.DateTime, default=lambda: datetime.now(pytz.timezone('Europe/London')),
        onupdate=lambda: datetime.now(pytz.timezone('Europe/London'))
    )


class NoteSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Note
        load_instance = True
        sql_session = db.session
        include_fk = True


class Person(db.Model):
    __tablename__ = "Persons"
    __tableschema__ = {"schema": "CW2"}
    Person_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Username = db.Column(db.String(100), unique=True)
    Email = db.Column(db.String(100))
    Password = db.Column(db.String(255))
 


class PersonSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Person
        load_instance = True
        sqla_session = db.session
        include_relationships = True


class PersonInfo(db.Model):
    __tablename__ = "Person_Info"
    __tableschema__ = {"schema": "CW2"}
    Person_id = db.Column(db.Integer, db.ForeignKey("Cw2.Person.Person_id"), primary_key=True )
    First_name = db.Column(db.String(25))
    Last_name = db.Column(db.String(25))
    Date_added = db.Column(
        db.DateTime, default=lambda: datetime.now(pytz.timezone('Europe/London')),
        onupdate=lambda: datetime.now(pytz.timezone('Europe/London'))
    )


class PersonInfoSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = PersonInfo
        load_instance = True
        sqla_session = db.session
        include_relationships = True




    #info = fields.Nested(PersonInfoSchema)
    notes = fields.Nested(NoteSchema, many=True)



note_schema = NoteSchema()
person_schema = PersonSchema()
people_schema = PersonSchema(many=True)
