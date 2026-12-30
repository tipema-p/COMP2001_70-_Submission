
# models.py

from datetime import datetime
from marshmallow_sqlalchemy import fields

from config import db, ma

import pytz

class Trail(db.Model):
    __tablename__ = "Saved_Trails"
    __table_args__ = {"schema": "CW2"}
    Saved_Trail_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Person_ID = db.Column(db.Integer, db.ForeignKey("CW2.Persons.Person_ID"))
    Trail = db.Column(db.String)
    Content = db.Column(db.String)
    Date_added = db.Column(
        db.DateTime, default=lambda: datetime.now(pytz.timezone('Europe/London')),
        onupdate=lambda: datetime.now(pytz.timezone('Europe/London'))
    )


class TrailSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Trail
        load_instance = True
        sql_session = db.session
        include_fk = True


class Stat(db.Model):
    __tablename__ = "Statistics"
    __table_args__ = {"schema": "CW2"}
    Statistic_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Person_ID = db.Column(db.Integer, db.ForeignKey("CW2.Persons.Person_ID"))
    Stats = db.Column(db.String)
    Date_added = db.Column(
        db.DateTime, default=lambda: datetime.now(pytz.timezone('Europe/London')),
        onupdate=lambda: datetime.now(pytz.timezone('Europe/London'))
    )


class StatSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Stat
        load_instance = True
        sql_session = db.session
        include_fk = True





class Person(db.Model):
    __tablename__ = "Persons"
    __table_args__ = {"schema": "CW2"}
    Person_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Username = db.Column(db.String(100), unique=True)
    Email = db.Column(db.String(100))
    Password = db.Column(db.String(255))
    Trails = db.relationship(
        Trail,
        backref="Persons",
        cascade="all, delete, delete-orphan",
        single_parent=True,
        order_by="desc(Trail.Date_added)"
    )
    Statistics = db.relationship(
            Stat,
            backref="Persons",
            cascade="all, delete, delete-orphan",
            single_parent=True,
            order_by="desc(Stat.Date_added)"
    )
 


class PersonSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Person
        load_instance = True
        sqla_session = db.session
        include_relationships = True
        
    Trails = fields.Nested(TrailSchema, many=True)
    Statistics = fields.Nested(StatSchema, many=True)



class PersonInfo(db.Model):
    __tablename__ = "Person_Info"
    __table_args__ = {"schema": "CW2"}
    Person_ID = db.Column(db.Integer, db.ForeignKey("CW2.Persons.Person_ID"), primary_key=True )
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




    
    



trail_schema = TrailSchema()
person_schema = PersonSchema()
people_schema = PersonSchema(many=True)
