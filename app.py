
# app.py


from flask import render_template, request, redirect, session, url_for


import requests
import config
from config import db
from models import Person, Trail, Stat


app = config.connex_app
app.add_api(config.basedir / "swagger.yml")


auth_url = 'https://web.socem.plymouth.ac.uk/COMP2001/auth/api/users'
# API used to check if User is in a seperate database, also used to check for Admin Users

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
#checks for specific '"Verified", "True"' value, as the authenticator always returns a value of 200, usually along the lines of '"Verified", "False"'


# Home Route
@app.route("/")
def home():
    if "username" in session: #if a user is logged in the session, then send them to the dashboard
        return redirect(url_for('dashboard')) 
    return render_template("index.html")



# Login Route
@app.route("/login", methods=["POST"])
def login():
    login_message = None

    username = request.form["username"]
    email = request.form["email"]
    password = request.form["password"]

    user = Person.query.filter_by(Username=username).first()
    user_email = Person.query.filter_by(Email=email).first()


    if admin_authentication(email, password):  #calls Authernticator to check if a user is an Admin or regular user
        session.clear()
        session['username'] = username
        session['role'] = "admin"    
        return redirect(url_for('admin_dashboard'))

    
    
    if user and user_email and user.check_password(password): #Logs the user in as a standaard user instead of an admin
        session.clear()
        session['username'] = username
        session['role'] = "user"
        return redirect(url_for('dashboard'))
    else:
        login_message = f"Login Failed, Please try again or Register a new account."
        return render_template("index.html", login_message=login_message)




# Register Route
@app.route("/register", methods=["POST"])
def register():
    username = request.form["username"]
    email = request.form["email"]
    password = request.form["password"]
    user = Person.query.filter_by(Username=username).first()
    user_email = Person.query.filter_by(Email=email).first()
    if user or user_email:  #checks if user already exists in database
        return render_template("index.html", error="User already in Database!")
    else: 
        new_user = Person(Username=username, Email=email)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        session['username'] = username
        session['role'] = "user"
        return redirect(url_for('dashboard')) #adds user to database and immediatly logs them in



# Dashboard Route
@app.route("/dashboard")
def dashboard():
     if session.get("role") != "user":
        return redirect(url_for("home"))

     person = Person.query.filter_by(Username=session['username']).first()
     
     return render_template("dashboard.html", username=session['username'], person=person) #makes sure that the user is in session
      


# Logout Route
@app.route("/logout")
def logout():
    session.pop('username', None)  #gets rid of the username in the session
    session.clear() # clears the entire session to make sure that user roles do not carry over
    return redirect(url_for('home'))



def current_person():
    if session.get("role") != "user":
        return None
    return Person.query.filter_by(Username=session["username"]).first()
#Easier to call function and create "person" value quickly


# Add data to Trails route
@app.route("/dashboard/trail/add", methods=["POST"])
def trail_add(): #first, connect to lines in html

    person = current_person()

    trail_name = request.form["trail"].strip() #makes it required
    content = request.form.get("content", "").strip() #makes it so that if field is empty, reutrns "" (doesnt need to be filled out, notes are what the user chooses to write)
    
    if trail_name:
        db.session.add(Trail(Person_ID=person.Person_ID, Trail=trail_name, Content=content))
        db.session.commit()
    return redirect(url_for("dashboard"))


# Delete data from Trails route
@app.route("/dashboard/trail/delete/<int:trail_id>", methods=["POST"])
def trail_delete(trail_id):

    person = current_person()

    trail = Trail.query.filter_by(Saved_Trail_ID=trail_id, Person_ID=person.Person_ID).first()
    if trail:  #deletes saved trail related to user
        db.session.delete(trail)
        db.session.commit()
    return redirect(url_for("dashboard"))



# Add data to Stats route
@app.route("/dashboard/stat/add", methods=["POST"])
def stat_add(): 

    person = current_person()

    stat_add = request.form["stat"].strip() #makes it required
   
    if stat_add:
        db.session.add(Stat(Person_ID=person.Person_ID, Stats=stat_add))
        db.session.commit()
    return redirect(url_for("dashboard"))


# Delete data from Stats route
@app.route("/dashboard/stat/delete/<int:stat_id>", methods=["POST"])
def stat_delete(stat_id):

    person = current_person()

    stats = Stat.query.filter_by(Statistic_ID=stat_id, Person_ID=person.Person_ID).first()
    if stats:
        db.session.delete(stats)
        db.session.commit()
    return redirect(url_for("dashboard"))


#Delete account route
@app.route("/dashboard/account/delete", methods=["POST"])
def delete_user():

    person = current_person()

    db.session.delete(person)
    db.session.commit()
    session.clear()
    return redirect(url_for("home"))





# Admin Dashboard Route
@app.route("/admin")
def admin_dashboard():
    if session.get("role") != "admin": #makes sure that user has an admin role, if not then they cannot access the admin features
        return redirect(url_for("home"))

    people = Person.query.order_by(Person.Person_ID).all()
    
    return render_template("admin.html", username=session['username'],  people=people)


#Update Password Route
@app.route("/admin/update_password", methods=["POST"])
def admin_update_password():
    if session.get("role") != "admin":
        return redirect(url_for("home"))
    
    message_password = None

    person_id = int(request.form["person_id"])
    person = db.session.get(Person, person_id)
   
    new_pass = request.form["new_password"]
    confirm_pass = request.form["confirm_password"]

    if new_pass != confirm_pass:  #checks if both passwords entered are the same 
        message_password = f"Please confirm your password in both boxes."
    elif person is None:
        message_password = f"No user found with ID {person_id}."
    else:
        person.set_password(new_pass)
        db.session.commit()
        message_password = f"Password Updated."

    
    people = Person.query.order_by(Person.Person_ID).all()
    return render_template("admin.html", people=people, message_password=message_password)



#Update Username Route
@app.route("/admin/update_username", methods=["POST"])
def admin_update_username():
    if session.get("role") != "admin":
        return redirect(url_for("home"))
    
    message_username = None

    person_id = int(request.form["person_id"])
    person = db.session.get(Person, person_id)
   
    new_username = request.form["new_username"]
    
    if person is None:
        message_username = f"No user found with ID {person_id}."
    else:
        person.Username = new_username
        db.session.commit()
        message_username = f"Username Updated."

        
    people = Person.query.order_by(Person.Person_ID).all()
    return render_template("admin.html", people=people, message_username=message_username)



#Update Email Route
@app.route("/admin/update_email", methods=["POST"])
def admin_update_email():
    if session.get("role") != "admin":
        return redirect(url_for("home"))
    
    message_email = None

    person_id = int(request.form["person_id"])
    person = db.session.get(Person, person_id)
   
    new_email = request.form["new_email"]
        
    if person is None:
        message_email = f"No user found with ID {person_id}."
    else:
        person.Email = new_email
        db.session.commit()
        message_email = f"Email Updated."

        
    people = Person.query.order_by(Person.Person_ID).all()
    return render_template("admin.html", people=people, message_email=message_email)


# Delete User from Admin view
@app.route("/admin/delete/<int:person_id>", methods=["POST"])
def admin_delete_user(person_id):
    delete_message = None
    person = db.session.get(Person, person_id)

    if person:
        db.session.delete(person)
        db.session.commit()
        delete_message = f"User Deleted"
    

    people = Person.query.order_by(Person.Person_ID).all()
    return render_template("admin.html", people=people, delete_message=delete_message)
    



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
