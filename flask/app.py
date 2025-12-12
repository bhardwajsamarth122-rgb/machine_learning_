from flask import Flask
'''
 It creates an instance of the Flask class, 
 which will be your WSGI (Web Server Gateway Interface) application.
'''
### WSGI applicaton 
app=Flask(__name__)

@app.route("/")
def welcome():
    return "welcome to this flask course. this should be an amazing course"

@app.route("/index")
def index():
    return "welcome to the index page"

if __name__ == "__main__":
    app.run(debug=True)