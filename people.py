# people.py


from flask import abort, make_response



from config import db

from models import Person, PersonInfo, people_schema, person_schema




def read_all():
    people = Person.query.all()
    return people_schema.dump(people)


def read_one(username):
    person = Person.query.filter(Person.Username == username).one_or_none()

    if person is not None:
        return person_schema.dump(person)
    else:
        abort(404, f"User with Username {username} not found")



def create(person):
    username = person.get("Username")
    existing_person = Person.query.filter(Person.Username == username).one_or_none()

    if existing_person is None:
        new_person = person_schema.load(person, session=db.session)
        db.session.add(new_person)
        db.session.commit()
        return person_schema.dump(new_person), 201
    else:
        abort(406, f"User with Useranme {username} already exists")




def update(username, person):
    existing_person = Person.query.filter(Person.Username == username).one_or_none()

    if existing_person:
        update_person = person_schema.load(person, session=db.session)
        existing_person.fname = update_person.fname
        db.session.merge(existing_person)
        db.session.commit()
        return person_schema.dump(existing_person), 201
    else:
        abort(404, f"User with Useranme {username} not found")

def delete(username):
    existing_person = Person.query.filter(Person.Useranme == username).one_or_none()

    if existing_person:
        db.session.delete(existing_person)
        db.session.commit()
        return make_response(f"{username} successfully deleted", 200)
    else:
        abort(404, f"User with Useranme {username} not found")

