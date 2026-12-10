import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-change-this")
DATABASE = os.environ.get("DATABASE_PATH", "employees.db")

def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                role TEXT NOT NULL
            )
        """)

@app.route("/", methods=["GET"])
def index():
    with get_db() as db:
        employees = db.execute(
            "SELECT id, name, email, role FROM employees ORDER BY id DESC"
        ).fetchall()
    return render_template("index.html", employees=employees)

@app.route("/employees", methods=["POST"])
def add_employee():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    role = request.form.get("role", "").strip()

    if not name or not email or not role:
        flash("Please fill in all fields.", "error")
        return redirect(url_for("index"))

    try:
        with get_db() as db:
            db.execute(
                "INSERT INTO employees (name, email, role) VALUES (?, ?, ?)",
                (name, email, role)
            )
        flash("Employee added successfully.", "success")
    except sqlite3.IntegrityError:
        flash("That email address is already registered.", "error")

    return redirect(url_for("index"))

@app.route("/employees/<int:employee_id>/delete", methods=["POST"])
def delete_employee(employee_id):
    with get_db() as db:
        db.execute("DELETE FROM employees WHERE id = ?", (employee_id,))
    flash("Employee deleted.", "success")
    return redirect(url_for("index"))

@app.get("/health")
def health():
    return {"status": "ok"}, 200

# Initialize the database when the application starts.
init_db()

if __name__ == "__main__":
    # Local development only. Use Gunicorn in production.
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=False)
