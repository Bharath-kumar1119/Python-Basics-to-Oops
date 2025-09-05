from flask import Flask

# Intilaize the flask app
'''
It creates an instance of the Flask class,
which will be your WSGI(web server Gateway Interface) application.
interact with the web server it self
'''
### WSGI Application

app = Flask(__name__)

### define the route for the root url
@app.route("/") #Decorator for the homepage
def welcome():
    return "Welcome to the best of Flask Course. This Should be an Amazing course"

@app.route("/index")
def index():
    return "This is a Homepage Index"

@app.route("/bharath")
def me():
    return "This is bharath"


if __name__ == "__main__":
    app.run(debug=True)

