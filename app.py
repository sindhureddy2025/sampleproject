from flask import Flask,render_template
app=Flask(__name__)
@app.route("/")
def index():
    return "Welcome to Mrecw"
@app.route("/")
def home():
    return "Home"
if __name__=="__main__":
    app.run(host='0.0.0.0',port=10000)
