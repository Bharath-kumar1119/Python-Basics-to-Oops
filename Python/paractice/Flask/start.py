from flask import Flask

### WSGI app instance create 

app = Flask(__name__)

@app.route('/practicals')
def practicals():
    return "Prcticals are going on"

@app.route('/21-10')
def mon():
    return "KLSS for Cyber \n DDS for AI \n DBMS fo CSE core "

@app.route('/21-10-ai')
def ai():
    return"for all AI students Carry your own Laptops"

@app.route('/21-10-cyb')
def cyb():
    return"No need to carry your own laptops except hall-tickets"

@app.route('/22-10')
def tues():
    return"JAVA for cyber \n DBMS for AI \n COMA for cse core"

if __name__ == '__main__':
    app.run(debug=True)
