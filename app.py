
# app.py

from flask import render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash

import config
from models import Person


app = config.connex_app
app.add_api(config.basedir / "swagger.yml")

Username = Person.Username
Email = Person.Email
Password = Person.Password


def set_password(self, password):  #Hashes password
    self.password_hash = generate_password_hash(password)

def check_password(self, password): #Checks that password entered is correct
    return check_password_hash(self.password_hash, password)
    



# Home Route
@app.route("/")
def home():
    if "username" in session:
        return redirect(url_for('dashboard'))
    return render_template("index.html")


# Login Route
@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]
    user = Person.query.filter_by(Username=username).first()
    if user and user.check_password(password):
        session['username'] = username
        return redirect(url_for('dashboard'))
    else:
        return render_template("index.html")



# Register Route


# Dashboard Route


# Logout Route


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
