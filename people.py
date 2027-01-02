# people.py


from flask import abort, make_response



from config import db

from models import Person, people_schema, person_schema



def read_all(): #reads all users within the database table
    people = Person.query.all()
    return people_schema.dump(people)  


def read_one(Username): #reads all data of a specific user
    person = Person.query.filter(Person.Username == Username).one_or_none()

    if person is not None:
        return person_schema.dump(person)
    else:
        abort(404, f"User with Username {Username} not found")



def create(person): #creates a new user into the table with just a Username
    Username = person.get("Username")
    existing_person = Person.query.filter(Person.Username == Username).one_or_none()

    if existing_person is None:
        new_person = person_schema.load(person, session=db.session)
        db.session.add(new_person)
        db.session.commit()
        return person_schema.dump(new_person), 201
    else:
        abort(406, f"User with Useranme {Username} already exists")




def update(Username, person): #lets user Update Username, Email and Password feilds within swagger
    existing_person = Person.query.filter(Person.Username == Username).one_or_none()

    if existing_person:
        update_person = person_schema.load(person, session=db.session)
        existing_person.Username = update_person.Username
        existing_person.Email = update_person.Email
        existing_person.Password = update_person.Password
        db.session.merge(existing_person)
        db.session.commit()
        return person_schema.dump(existing_person), 201
    else:
        abort(404, f"User with Useranme {Username} not found")


def delete(Username): #Deletes a User by finding their Username
    existing_person = Person.query.filter(Person.Username == Username).one_or_none()

    if existing_person:
        db.session.delete(existing_person)
        db.session.commit()
        return make_response(f"{Username} successfully deleted", 200)
    else:
        abort(404, f"User with Useranme {Username} not found")

