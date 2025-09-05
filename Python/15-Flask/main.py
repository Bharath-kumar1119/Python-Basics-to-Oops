from flask import Flask,render_template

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

@app.route("/index")
def index():
    return render_template('index1.html')

@app.route("/html")
def html():
    return render_template('index.html')
@app.route("/about")
def about():
    return render_template('about.js')

if __name__ == "__main__": # from here the execution is starts
    app.run(debug=True) #it tells the app to run