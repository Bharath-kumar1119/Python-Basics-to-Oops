from flask import Flask,render_template,request

app = Flask(__name__)

@app.route('/')
def welcome():
    return "it's a application "
@app.route('/score/<int:marks>')
def submit(marks):
    return "The marks you got are "+ str(marks)

@app.route('/grade/<int:score>')
def scoe(score):
    res = " "
    if score>24:
        res = "Passed"
    else:
        res = "Failed"
    
    return render_template('result.html',result=res)
        

if __name__ == '__main__':
    app.run(debug = True)