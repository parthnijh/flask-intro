from flask import Flask,render_template,request,jsonify

##create a simple flask application
app=Flask(__name__)

## Url routing
@app.route("/",methods=["GET"])
def welcome():
    return "<h1>Welcome to the project</h1>"

@app.route("/index",methods=["GET"])
def index():
    return "Welcome to the index page"

## Variable rule
# score is the parameteer variable
# we can assign the data typeto the parameter variable as well
@app.route("/sucess/<int:score>") ## default method is GET
def sucess(score):
    return "The person has passed and the score is :"+str(score)

@app.route("/form",methods=["GET","POST"])
def form():
    if(request.method=="GET"):
        return render_template('form.html')
    
    else:
        subject=float(request.form["subject"])
        return render_template("form.html",score=subject)
    
## creating an api
@app.route("/api",methods=["POST"])
def cal_sum():
    data=request.get_json()
    a_val=float(dict(data)["a"])
    b_val=float(dict(data)["b"])
    return jsonify(a_val+b_val)


if(__name__=="__main__"):
    app.run(debug=True) # re runs when change in code i.e reloads