
# app.py

from flask import render_template
# Remove: import connexion
import config
from models import Person


app = config.connex_app
app.add_api(config.basedir / "swagger.yml")

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
