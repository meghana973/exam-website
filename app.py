from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import json
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Required for session management

# Load exam data
with open("exams.json", "r") as f:
    exams = json.load(f)

USERS_FILE = "users.json"

# Utility to load users
def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as f:
        return json.load(f)

# Utility to save users
def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

# Route: Auth page (signup/login)
@app.route("/auth")
def auth():
    if "email" in session:
        return redirect(url_for("home"))
    return render_template("auth.html")

# Route: Home (exam info) - only for logged-in users
@app.route("/")
def home():
    if "email" not in session:
        return redirect(url_for("auth"))
    user_email = session["email"]
    return render_template("index.html", user_email=user_email)

# Route: Logout
@app.route("/logout")
def logout():
    session.pop("email", None)
    return redirect(url_for("auth"))

# Route: Get exam info
@app.route("/get_exam", methods=["POST"])
def get_exam():
    if "email" not in session:
        return jsonify({"status":"error", "message":"Unauthorized access. Please login."})
    exam_name = request.form.get("exam_name", "").lower()
    exam = exams.get(exam_name, exams.get("default"))
    return jsonify({"status":"success", "exam": exam})

# Signup route
@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()
    email = data.get("email").lower()
    password = data.get("password")
    users = load_users()
    if email in users:
        return jsonify({"status":"error", "message":"Account already exists. Please login."})
    users[email] = {"password": password}
    save_users(users)
    return jsonify({"status":"success", "message":"Account created successfully! You can login now."})

# Login route
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email").lower()
    password = data.get("password")
    users = load_users()
    if email not in users:
        return jsonify({"status":"error", "message":"Account does not exist. Please signup first."})
    if users[email]["password"] != password:
        return jsonify({"status":"error", "message":"Incorrect password."})
    session["email"] = email
    return jsonify({"status":"success", "message":"Login successful! Redirecting..."})

# Forgot password route
@app.route("/forgot_password", methods=["POST"])
def forgot_password():
    data = request.get_json()
    email = data.get("email").lower()
    users = load_users()
    if email not in users:
        return jsonify({"status":"error", "message":"Account does not exist."})
    return jsonify({"status":"success", "message":f"Your password is: {users[email]['password']}"})

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import json
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Required for session management

# Load exam data
with open("exams.json", "r") as f:
    exams = json.load(f)

USERS_FILE = "users.json"

# Utility to load users
def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as f:
        return json.load(f)

# Utility to save users
def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

# Route: Auth page (signup/login)
@app.route("/auth")
def auth():
    if "email" in session:
        return redirect(url_for("home"))
    return render_template("auth.html")

# Route: Home (exam info) - only for logged-in users
@app.route("/")
def home():
    if "email" not in session:
        return redirect(url_for("auth"))
    user_email = session["email"]
    return render_template("index.html", user_email=user_email)

# Route: Logout
@app.route("/logout")
def logout():
    session.pop("email", None)
    return redirect(url_for("auth"))

# Route: Get exam info
@app.route("/get_exam", methods=["POST"])
def get_exam():
    if "email" not in session:
        return jsonify({"status":"error", "message":"Unauthorized access. Please login."})
    exam_name = request.form.get("exam_name", "").lower()
    exam = exams.get(exam_name, exams.get("default"))
    return jsonify({"status":"success", "exam": exam})

# Signup route
@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()
    email = data.get("email").lower()
    password = data.get("password")
    users = load_users()
    if email in users:
        return jsonify({"status":"error", "message":"Account already exists. Please login."})
    users[email] = {"password": password}
    save_users(users)
    return jsonify({"status":"success", "message":"Account created successfully! You can login now."})

# Login route
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email").lower()
    password = data.get("password")
    users = load_users()
    if email not in users:
        return jsonify({"status":"error", "message":"Account does not exist. Please signup first."})
    if users[email]["password"] != password:
        return jsonify({"status":"error", "message":"Incorrect password."})
    session["email"] = email
    return jsonify({"status":"success", "message":"Login successful! Redirecting..."})

# Forgot password route
@app.route("/forgot_password", methods=["POST"])
def forgot_password():
    data = request.get_json()
    email = data.get("email").lower()
    users = load_users()
    if email not in users:
        return jsonify({"status":"error", "message":"Account does not exist."})
    return jsonify({"status":"success", "message":f"Your password is: {users[email]['password']}"})

if __name__ == "__main__":
    app.run(debug=True)
