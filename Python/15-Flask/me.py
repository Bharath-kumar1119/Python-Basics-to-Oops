from flask import Flask

app = Flask(__name__)

@app.route("/")
def university():
    return "Heartly,Welcome to Parul University..!"

@app.route("/bharath")
def studentName():
    return"Your name is added to Gnums Site, once go and check it..!"

@app.route("/ai")
def si3():
    return" Your new section is added to AI-4"
if __name__ == "__main__":
    app.run(debug=True)