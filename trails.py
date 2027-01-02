
# trails.py

from flask import make_response, abort

from config import db
from models import Trail, Person, trail_schema


def read_one(trail_id): #Reads a User's stat by the trail_id
    trail = Trail.query.get(trail_id)

    if trail is not None:
        return trail_schema.dump(trail)
    else:
        abort(
            404, f"Trail with ID {trail_id} not found"
        )


def create(trail): #Creates a new saved trail for a specific user
    Person_ID = trail.get("Person_ID")
    person = Person.query.get(Person_ID)

    if person:
        new_trail = trail_schema.load(trail, session=db.session)
        person.Trails.append(new_trail)
        db.session.commit()
        return trail_schema.dump(new_trail), 201
    else:
        abort(
            404,
            f"Person not found for ID: {Person_ID}"
        )


def update(trail_id, trail): #update content within the saved trail
    existing_trail = Trail.query.get(trail_id) 

    if existing_trail:
        update_trail = trail_schema.load(trail, session=db.session)
        existing_trail.Content = update_trail.Content
        existing_trail.Trail = update_trail.Trail
        db.session.merge(existing_trail)
        db.session.commit()
        return trail_schema.dump(existing_trail), 201
    else:
        abort(404, f"Trail with ID {trail_id} not found")
        


def delete(trail_id): #delete a user's saved trail
    existing_trail = Trail.query.get(trail_id)

    if existing_trail:
        db.session.delete(existing_trail)
        db.session.commit()
        return make_response(f"{trail_id} successfully deleted", 204)
    else:
         abort(404, f"Trail with ID {trail_id} not found")
