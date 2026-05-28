import os
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

class Base(DeclarativeBase):
  pass

db = SQLAlchemy(model_class=Base)

class ScriptRuns(db.Model):
    __tablename__ = 'script_runs'
    # Define the schema here
    __table_args__ = {'schema': 'logging'}
    id: Mapped[int] = mapped_column(primary_key=True)
    script_name: Mapped[str]
    run_at: Mapped[datetime]
    succeeded: Mapped[bool]
    error_message: Mapped[str]

app = Flask(__name__)

# configure the SQLite database, relative to the app instance folder
app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URL
# initialize the app with the extension
db.init_app(app)

@app.route("/dashboard")
def dashboard():
    runs = ScriptRuns.query.order_by(ScriptRuns.run_at.desc()).all()
    return render_template("dashboard.html", logs=runs)


if __name__ == "__main__":
    app.run(debug=True)
