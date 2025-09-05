
from flask import Flask,render_template,request

# Intilaize the flask app
'''
It creates an instance of the Flask class,
which will be your WSGI(web server Gateway Interface) application.
interact with the web server it self
'''
### WSGI Application

app = Flask(__name__)

@app.route("/") #Decorator for the homepage
def welcome():
    return "<html><H1> Welcome to Udemy course<H1><html>"

@app.route("/index",methods=['GET'])
def index():
    return render_template('index.html')

# post
# @app.route("/form",methods=['GET','POST'])
# def form():
#     if request.method == 'POST':
#         name = request.form['name']
#         age = request.form['age']
        
#         if name and age:
#             return f'Hello {name}..! and Age is {age}'
#         else:
#             return "please fill the details"
#     return render_template('form.html')

@app.route("/submit",methods=['GET','POST'])
def submit():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        
        if name and age:
            return f'Hello {name}..! and Age is {age}'
        else:
            return "please fill the details"
    return render_template('form.html')

if __name__ == "__main__": # from here the execution is starts
    app.run(debug=True) #it tells the app to run