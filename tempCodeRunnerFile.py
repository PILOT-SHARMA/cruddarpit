from flask import Flask , render_template , request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)   
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///employee.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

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

if __name__ == "__main__":
    app.run(debug=True)
