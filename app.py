from flask import Flask, request, render_template, redirect, url_for, session
from repository.employee_repository import create_employee, get_employee_by_email

app = Flask(__name__)
app.secret_key = "secret123"   # Required for session management


# ---------------- HOME ----------------
@app.route("/")
def home():
    return redirect(url_for("register"))


# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        employee_id = request.form["employee_id"]
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        department = request.form["department"]

        result = create_employee(employee_id, name, email, password, department)

        if result:
            return redirect(url_for("login"))
        else:
            return "Registration Failed"

    return render_template("register.html")


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        employee = get_employee_by_email(email)

        if employee and employee["password"] == password:
            session["user"] = employee["name"]
            return redirect(url_for("dashboard"))
        else:
            return "Invalid Email or Password"

    return render_template("login.html")


# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "user" in session:
        return render_template("dashboard.html", name=session["user"])
    return redirect(url_for("login"))


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)