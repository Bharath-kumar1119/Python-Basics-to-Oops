from flask import Flask,redirect,url_for

app = Flask(__name__)

@app.route('/sucess/<int:score>')
def success(score):
    return"the person passed" + str(score)

@app.route('/fail/<int:score>')
def fail(score):
    return"the person failed" + str(score)

@app.route('/result/<int:marks>')
def result(marks):
    result = " "
    if marks >= 60:
        result = "pass"
    else:
        result = "fail"
    # return result
    return redirect(url_for(result, score=marks))



if __name__ == '__main__':
    app.run(debug=True)