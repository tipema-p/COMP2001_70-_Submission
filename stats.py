
# stats.py

from flask import make_response, abort

from config import db
from models import Stat, Person, stat_schema


def read_one(stat_id): #Reads a User's stat by the stat_id
    stat = Stat.query.get(stat_id)

    if stat is not None:
        return stat_schema.dump(stat)
    else:
        abort(
            404, f"Stat with ID {stat_id} not found"
        )


def create(stat): #Creates a new stat for a specific user
    Person_ID = stat.get("Person_ID")
    person = Person.query.get(Person_ID)

    if person:
        new_stat = stat_schema.load(stat, session=db.session)
        person.Statistics.append(new_stat)
        db.session.commit()
        return stat_schema.dump(new_stat), 201
    else:
        abort(
            404,
            f"Person not found for ID: {Person_ID}"
        )


def update(stat_id, stat): #update content within the stat
    existing_stat = Stat.query.get(stat_id)

    if existing_stat:
        update_stat = stat_schema.load(stat, session=db.session)
        existing_stat.Stats = update_stat.Stats
        db.session.merge(existing_stat)
        db.session.commit()
        return stat_schema.dump(existing_stat), 201
    else:
        abort(404, f"Stat with ID {stat_id} not found")
        


def delete(stat_id): #delete a user's stat
    existing_stat = Stat.query.get(stat_id)

    if existing_stat:
        db.session.delete(existing_stat)
        db.session.commit()
        return make_response(f"{stat_id} successfully deleted", 204)
    else:
         abort(404, f"Stat with ID {stat_id} not found")
