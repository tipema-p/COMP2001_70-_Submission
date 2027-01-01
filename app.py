
# app.py


from flask import render_template, request, redirect, session, url_for


import requests
import config
from config import db
from models import Person


app = config.connex_app
app.add_api(config.basedir / "swagger.yml")


auth_url = 'https://web.socem.plymouth.ac.uk/COMP2001/auth/api/users'


def admin_authentication(email, password):
    try:
        response = requests.post(
            auth_url, 
            json={"email": email, "password": password}
            )
        if response.status_code != 200:
            return False
        data = response.json()
    except (requests.RequestException, ValueError):
        return False
    return data == ["Verified", "True"]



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
    email = request.form["email"]
    password = request.form["password"]

    user = Person.query.filter_by(Username=username).first()
    user_email = Person.query.filter_by(Email=email).first()


    if admin_authentication(email, password):
        session.clear()
        session['username'] = username
        session['role'] = "admin"
        return redirect(url_for('admin_dashboard'))

    
    
    if user and user_email and user.check_password(password):
        session.clear()
        session['username'] = username
        session['role'] = "user"
        return redirect(url_for('dashboard'))
    else:
        return render_template("index.html")




# Register Route
@app.route("/register", methods=["POST"])
def register():
    username = request.form["username"]
    email = request.form["email"]
    password = request.form["password"]
    user = Person.query.filter_by(Username=username).first()
    user_email = Person.query.filter_by(Email=email).first()
    if user or user_email:
        return render_template("index.html", error="User already in Database!")
    else: 
        new_user = Person(Username=username, Email=email)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        session['username'] = username
        session['role'] = "user"
        return redirect(url_for('dashboard'))



# Dashboard Route
@app.route("/dashboard")
def dashboard():
     if session.get("role") != "user":
        return redirect(url_for("home"))

     person = Person.query.filter_by(Username=session['username']).first()
     
     return render_template("dashboard.html", username=session['username'], person=person)
      



# Admin Dashboard Route
@app.route("/admin")
def admin_dashboard():
    if session.get("role") != "admin":
        return redirect(url_for("home"))

    person = Person.query.filter_by(Username=session['username']).first()
    return render_template("admin.html", username=session['username'],  person=person)
  


# Logout Route
@app.route("/logout")
def logout():
    session.pop('username', None)
    session.clear()
    return redirect(url_for('home'))
    



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
