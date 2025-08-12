from flask import Flask, render_template

app = Flask(__name__)

name = "Muthu lakshmi"
skills = ["Python", "Flask", "HTML", "CSS", "JavaScript"]
projects = [
    {"title": "E-commerce Website", "description": "A full-featured online store."},
    {"title": "Portfolio Site", "description": "A personal portfolio with Flask."},
    {"title": "Blog Platform", "description": "A multi-user blog application."}
]
available_for_hire = True

@app.route("/")
def home():
    return render_template("home.html", name=name, skills=skills, available_for_hire=available_for_hire)

@app.route("/about")
def about():
    return render_template("about.html", name=name)

@app.route("/projects")
def project_list():
    return render_template("projects.html", projects=projects)

@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)
