from flask import Flask,render_template,request

app = Flask(__name__)

@app.route("/")
def trial():
    return"It is a Trail Web Application"

@app.route("/portfolio",methods=['GET','POST'])
def MyDetails():
    if request.method=='POST':
        name = request.form['name']
        email = request.form['email']
        gender = request.form['gender']
        intersets = request.form['interests']
        bio = request.form['bio']

        if name and email and gender and intersets and bio:
            return f"Hello {name}, welcome to my channel..! \n Your joined with {email} and gender:{gender} \n Here your Intersets and Bio: {intersets} & {bio}"

        else:
            return"Fill every Details before joining..! Thank You"
    return render_template('project.html')

@app.route("/submit",methods=['GET','POST'])
def submit():
    if request.method=='POST':
        name = request.form['name']
        email = request.form['email']
        gender = request.form['gender']
        intersets = request.form['interests']
        bio = request.form['bio']

        if name and email and gender and intersets and bio:
            return f"Hello {name}, welcome to my channel..! \n Your joined with {email} and gender:{gender} \n Here your Intersets and Bio: {intersets} & {bio}"

        else:
            return"Fill every Details before joining..! Thank You"
    return render_template('project.html')


if(__name__) == "__main__":
    app.run(debug = True)