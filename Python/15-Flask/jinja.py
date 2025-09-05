## Building URL Dynamically
## VAriable Rule
## Jinja2 Template Engine


###Jinja2 Template Engine
"""
{{ }} expressions to print output in html
{%...%} condiational, for loops
{#..#} Comments
"""

from flask import Flask,render_template,request

### WSGI Application

app = Flask(__name__)

@app.route("/") #Decorator for the homepage
def welcome():
    return "<html><H1> Welcome to Udemy course<H1><html>"


@app.route("/submit",methods=['GET','POST'])
def submit():
    if request.method == 'POST':
        name = request.form['name']
        return f"Hello {name}"
    return render_template('form.html')

## Variable Rule 

@app.route("/success/<int:score>")
def success(score):
    # return "The marks You got is "+ str(score)
    res=""
    if score>50:
        res="PASS"
    else:
        res = "FAIL"
    return render_template('result.html',results = res)



## By for Loop

@app.route("/success_result/<int:score>")
def successres(score):
    # return "The marks You got is "+ str(score)
    res=""
    if score>50:
        res="PASS"
    else:
        res = "FAIL"

    exp = {'score is':score,'res is':res}
    return render_template('result1.html',results = exp)

# BY using if conditiomns
@app.route("/success_res/<int:score>")
def successres1(score):
    # return "The marks You got is "+ str(score)
    return render_template('result.html',result = score)


if __name__ == "__main__": 
    app.run(debug=True)