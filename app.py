import os
from flask import Flask, render_template, request, redirect, flash
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)   

# Database Configuration
db_path = os.getenv('DATABASE_URL', 'sqlite:///employee.db')
# Handle Postgres URLs from Render
if db_path.startswith('postgresql://'):
    db_path = db_path.replace('postgresql://', 'postgresql+psycopg2://', 1)

app.config["SQLALCHEMY_DATABASE_URI"] = db_path
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

db = SQLAlchemy(app)
app.app_context().push()

class Employee(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(200), nullable=False)

db.create_all()

@app.route("/" , methods = ["GET" , "POST"])
def home():
    if request.method == "POST":  
        name = request.form['name']
        email = request.form['email']
        employee = Employee(name = name , email= email)
        db.session.add(employee)
        db.session.commit()
    allemployee = Employee.query.all()
    return render_template("index.html" , allemployee=allemployee)

@app.route("/about")
def about(): 
    return render_template("about.html")

@app.route("/list")
def list():
    courses = ["Python", "JavaScript", "Java", "C++", "Ruby"]
    return render_template("list.html" , all = courses)

@app.route("/delete/<int:sno>")
def delete(sno):
    employee = Employee.query.filter_by(sno=sno).first()
    db.session.delete(employee)
    db.session.commit()
    return redirect("/")

@app.route("/update/<int:sno>", methods=['GET', 'POST'])
def update(sno):
    if request.method=='POST':
        name = request.form['name']
        email= request.form['email']
        employee = Employee.query.filter_by(sno=sno).first()
        employee.name = name
        employee.email = email
        db.session.add(employee)
        db.session.commit()
        return redirect("/")

    employee = Employee.query.filter_by(sno=sno).first()
    return render_template("update.html", employee=employee)


if __name__ == "__main__":
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug)
 