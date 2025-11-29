from flask import Flask, redirect, render_template, request

from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier

app = Flask(__name__)

IRIS = load_iris() # data, target(0, 1, 2), target name(vesticolor, verginica), feature_name(sepal length, ...)
X = IRIS.data
Y = IRIS.target

ml_algo = DecisionTreeClassifier() #algorithm
ml_algo.fit(X, Y)  # training

def validate(length):
    try:
        length = float(length)
        if length < 0:
            return None
        return length
    except:
        return None

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":    
        return render_template("index.html")
    else:

        se_len = request.form.get("sepal_length")
        if not se_len:
            return render_template("error.html", message="enter values")
        
        se_len = validate(se_len)

        se_wid = request.form.get("sepal_width")
        if not se_wid:
            return render_template("error.html", message="enter values")
        
        se_wid = validate(se_wid)

        pe_len = request.form.get("petal_length")
        if not pe_len:
            return render_template("error.html", message="entaer values")
        
        pe_len = validate(pe_len)

        pe_wid = request.form.get("petal_width")
        if not pe_wid:
            return render_template("error.html", message="enter values")
        
        pe_wid = validate(pe_wid)

        flower = [se_len, se_wid, pe_len, pe_wid]

        for value in flower:
            if value == None:
                return render_template("error.html", message="invalid values")

        flowers = []
        flowers.append(flower)

        

        prediction = ml_algo.predict(flowers)

        specie = IRIS.target_names[prediction[0]]

        if specie[0] == "setosa":
            return render_template("setosa.html")
        elif specie[0] == "versicolor":
            return render_template("versicolor.html")
        else:
            return render_template("verginica.html")
             
        
        



