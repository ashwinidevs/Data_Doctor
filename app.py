from flask import *
from data_analyzing import *
app=Flask(__name__)
app.secret_key="secret"
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/clean",methods=["POST"])
def clean():
    uploaded_file=request.files["file"]
    result=analyze(uploaded_file)
    return render_template("result.html",**result)

if __name__=="__main__":
    app.run(debug=True)