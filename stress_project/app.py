import os
import sqlite3
from flask import Flask, flash, redirect, render_template, request, session, url_for
import pandas as pd
from sklearn.linear_model import LogisticRegression
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-only-change-in-production-stress-project")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "db.sqlite3")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS flask_users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS stress_predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                sleep_hours REAL NOT NULL,
                work_hours REAL NOT NULL,
                exercise_hours REAL NOT NULL,
                screen_time REAL NOT NULL,
                social_time REAL NOT NULL,
                result TEXT NOT NULL,
                confidence REAL NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES flask_users (id)
            )
            """
        )


def get_recent_predictions(user_id, limit=5):
    with get_db() as conn:
        return conn.execute(
            """
            SELECT sleep_hours, work_hours, exercise_hours, screen_time, social_time,
                   result, confidence, created_at
            FROM stress_predictions
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (user_id, limit),
        ).fetchall()


# Sample dataset
data = {
    "sleep_hours": [8, 7, 6, 5, 4, 6, 7, 8, 5, 4],
    "work_hours": [6, 7, 8, 9, 10, 8, 7, 6, 9, 10],
    "exercise_hours": [1, 1, 0.5, 0.2, 0, 0.5, 1, 1.5, 0.2, 0],
    "screen_time": [3, 4, 6, 7, 8, 5, 4, 3, 7, 9],
    "social_time": [2, 2, 1, 1, 0.5, 1.5, 2, 3, 1, 0.5],
    "stress_level": [0, 0, 1, 2, 2, 1, 0, 0, 2, 2],
}

df = pd.DataFrame(data)
X = df.drop("stress_level", axis=1)
y = df["stress_level"]

model = LogisticRegression()
model.fit(X, y)

LABELS = {
    0: ("Low Stress", "low"),
    1: ("Moderate Stress", "moderate"),
    2: ("High Stress", "high"),
}

init_db()


@app.route("/")
def login():
    if "user_id" in session:
        return redirect(url_for("predictor"))
    return render_template("login.html")


@app.route("/login_user", methods=["POST"])
def login_user():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    if not username or not password:
        flash("Please enter both username and password.", "error")
        return redirect(url_for("login"))

    with get_db() as conn:
        user = conn.execute(
            "SELECT id, username, password_hash FROM flask_users WHERE username = ?",
            (username,),
        ).fetchone()

    if user is None or not check_password_hash(user["password_hash"], password):
        flash("Invalid username or password.", "error")
        return redirect(url_for("login"))

    session.clear()
    session["user_id"] = user["id"]
    session["username"] = user["username"]
    return redirect(url_for("predictor"))


@app.route("/register")
def register():
    if "user_id" in session:
        return redirect(url_for("predictor"))
    return render_template("register.html")


@app.route("/register_user", methods=["POST"])
def register_user():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    if not username or not password:
        flash("Username and password are required.", "error")
        return redirect(url_for("register"))

    if len(password) < 4:
        flash("Password must be at least 4 characters long.", "error")
        return redirect(url_for("register"))

    password_hash = generate_password_hash(password)

    try:
        with get_db() as conn:
            conn.execute(
                "INSERT INTO flask_users (username, password_hash) VALUES (?, ?)",
                (username, password_hash),
            )
    except sqlite3.IntegrityError:
        flash("That username is already taken.", "error")
        return redirect(url_for("register"))

    flash("Account created successfully! Please log in.", "success")
    return redirect(url_for("login"))


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("login"))


@app.route("/predictor")
def predictor():
    if "user_id" not in session:
        flash("Please log in to access the stress predictor.", "error")
        return redirect(url_for("login"))

    history = get_recent_predictions(session["user_id"])
    return render_template("predictor.html", username=session["username"], history=history)


@app.route("/predict", methods=["POST"])
def predict():
    if "user_id" not in session:
        flash("Please log in to run a prediction.", "error")
        return redirect(url_for("login"))

    try:
        sleep = float(request.form["sleep"])
        work = float(request.form["work"])
        exercise = float(request.form["exercise"])
        screen = float(request.form["screen"])
        social = float(request.form["social"])
    except (KeyError, ValueError):
        flash("Please enter valid numbers for all fields.", "error")
        return redirect(url_for("predictor"))

    if any(v < 0 or v > 24 for v in (sleep, work, exercise, screen, social)):
        flash("Hours must be between 0 and 24.", "error")
        return redirect(url_for("predictor"))

    user_data = pd.DataFrame(
        [[sleep, work, exercise, screen, social]],
        columns=["sleep_hours", "work_hours", "exercise_hours", "screen_time", "social_time"],
    )

    prediction = int(model.predict(user_data)[0])
    probability = model.predict_proba(user_data)[0]
    stress_percentage = round(float(max(probability)) * 100, 2)
    result, level_class = LABELS[prediction]

    with get_db() as conn:
        conn.execute(
            """
            INSERT INTO stress_predictions
                (user_id, sleep_hours, work_hours, exercise_hours, screen_time, social_time, result, confidence)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (session["user_id"], sleep, work, exercise, screen, social, result, stress_percentage),
        )

    history = get_recent_predictions(session["user_id"])
    inputs = {
        "sleep": sleep,
        "work": work,
        "exercise": exercise,
        "screen": screen,
        "social": social,
    }

    return render_template(
        "predictor.html",
        username=session["username"],
        result=result,
        percentage=stress_percentage,
        level_class=level_class,
        inputs=inputs,
        history=history,
    )


if __name__ == "__main__":
    app.run(debug=True)
