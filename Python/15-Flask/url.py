from flask import Flask,render_template,request,redirect,url_for

app = Flask(__name__)


@app.route('/successres/<int:marks>')
def successres(marks):
    res=""
    if marks >= 65:
        res = "Excellent"
    else:
        res = "Failed"
    exp = {'MARKS':marks ,"grade": res}

    return render_template('lastresult.html',result = exp)

@app.route('/submit',methods=['POST','GET'])
def submit():
    Avg=0
    if request.method == 'POST':
        science = float(request.form['science'])
        maths = float(request.form['maths'])
        cs = float(request.form['cs'])
        data = float(request.form['data'])

        Avg = (science+maths+cs+data)/4

    return redirect(url_for('successres', marks=Avg))





if __name__ == '__main__':
    app.run(debug=True)