
# models.py

from datetime import datetime
from marshmallow_sqlalchemy import fields
from werkzeug.security import generate_password_hash, check_password_hash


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

    Saved_Trail_ID = ma.auto_field() 
    Person_ID = ma.auto_field()
    Trail = ma.auto_field()
    Content = ma.auto_field()
    Date_added = ma.auto_field()
    #sets the columns into a designated order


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

    Statistic_ID = ma.auto_field()
    Person_ID = ma.auto_field()
    Stats = ma.auto_field()
    Date_added = ma.auto_field()
    #sets the columns into a designated order




class Person(db.Model):
    __tablename__ = "Persons"
    __table_args__ = {"schema": "CW2"}
    Person_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Username = db.Column(db.String(100), unique=True)
    Email = db.Column(db.String(100))
    Password = db.Column(db.String(255))
    Date_added = db.Column(
        db.DateTime, default=lambda: datetime.now(pytz.timezone('Europe/London')),
        onupdate=lambda: datetime.now(pytz.timezone('Europe/London'))
    )
    Trails = db.relationship(  #Link to other database table
        Trail,
        backref="Persons",
        cascade="all, delete, delete-orphan",
        single_parent=True,
        order_by="asc(Trail.Saved_Trail_ID)"
    )
    Statistics = db.relationship( #Link to other database table
            Stat,
            backref="Persons",
            cascade="all, delete, delete-orphan",
            single_parent=True,
            order_by="asc(Stat.Statistic_ID)"
    )
    def set_password(self, password):  #Hashes password
        self.Password = generate_password_hash(password)

    def check_password(self, password): #Checks that password entered is correct
        return check_password_hash(self.Password, password)
 


class PersonSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Person
        load_instance = True
        sqla_session = db.session
        include_relationships = True


    Person_ID = ma.auto_field()
    Username = ma.auto_field()
    Email = ma.auto_field()
    Password = ma.auto_field()
    Date_added = ma.auto_field()
    Trails = ma.Nested(TrailSchema, many=True)
    Statistics = ma.Nested(StatSchema, many=True)
    #sets the columns into a designated order, and links the 2 other schemas with PersonSchema




trail_schema = TrailSchema()
stat_schema = StatSchema()
person_schema = PersonSchema()
people_schema = PersonSchema(many=True)
