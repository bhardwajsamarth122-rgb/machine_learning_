### bulding url dynamically 
## variable rule
## jinja 2 Template engien

'''
{{ }} expression to print the output in html
{% %} conditionn, for loops
{#...#} this is for comments
'''

from flask import Flask, render_template, request, redirect, url_for

app=Flask(__name__)

@app.route("/")
def welcome():
    return "<html><H1>Welcome to the flask course</H1></html>"

## variable rule
@app.route('/successres/<int:score>')
def successres(score):
    res=""
    if score>=50:
        res="PASSED"
    else:
        res="FAILED"
    
    exp={'score':score,"res":res}

    return render_template('result1.html',results=exp)

    
if __name__=="__main__":
    app.run(debug=True)