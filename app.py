from flask import Flask, render_template, request, redirect, url_for
from database import get_db_connection, create_table

app = Flask(__name__)

create_table()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/projects")
def projects():
    connection = get_db_connection()

    project_list = connection.execute(
        "SELECT * FROM projects"
    ).fetchall()

    connection.close()

    return render_template(
        "projects.html",
        projects=project_list
    )

@app.route("/add_project", methods=["POST"])
def add_project():
    name = request.form["name"]
    description = request.form["description"]
    technology = request.form["technology"]

    connection = get_db_connection()

    connection.execute(
        "INSERT INTO projects (name, description, technology) VALUES (?, ?, ?)",
        (name, description, technology)
    )

    connection.commit()
    connection.close()

    return redirect(url_for("projects"))


@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/submit_contact", methods=["POST"])
def submit_contact():
    name = request.form["name"]
    email = request.form["email"]
    subject = request.form["subject"]
    message = request.form["message"]

    connection = get_db_connection()

    connection.execute(
        "INSERT INTO contact_messages (name, email, subject, message) VALUES (?, ?, ?, ?)",
        (name, email, subject, message)
    )

    connection.commit()
    connection.close()

    return redirect(url_for("contact", success=1))

if __name__ == "__main__":
    app.run(debug=True)
