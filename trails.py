
# notes.py

from flask import make_response, abort

from config import db
from models import Trail, Person, trail_schema


def read_one(trail_id):
    note = Trail.query.get(trail_id)

    if note is not None:
        return trail_schema.dump(note)
    else:
        abort(
            404, f"Note with ID {trail_id} not found"
        )

def create(note):
    Person_ID = note.get("Person_ID")
    person = Person.query.get(Person_ID)

    if person:
        new_note = trail_schema.load(note, session=db.session)
        person.notes.append(new_note)
        db.session.commit()
        return trail_schema.dump(new_note), 201
    else:
        abort(
            404,
            f"Person not found for ID: {Person_ID}"
        )


def update(trail_id, note):
    existing_note = Trail.query.get(trail_id)

    if existing_note:
        update_note = trail_schema.load(note, session=db.session)
        existing_note.Content = update_note.Content
        db.session.merge(existing_note)
        db.session.commit()
        return trail_schema.dump(existing_note), 201
    else:
        abort(404, f"Note with ID {trail_id} not found")


def delete(trail_id):
    existing_note = Trail.query.get(trail_id)

    if existing_note:
        db.session.delete(existing_note)
        db.session.commit()
        return make_response(f"{trail_id} successfully deleted", 204)
    else:
         abort(404, f"Note with ID {trail_id} not found")
