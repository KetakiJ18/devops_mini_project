import pickle
import numpy as np
from flask import Flask,request,jsonify,render_template
import os
import warnings
warnings.filterwarnings("ignore")

app=Flask(__name__)

#load model
model=pickle.load(open("coffee_sales_rf_model.pkl","rb"))

#feature order must match the PyCaret-trained model
feature_order=[
"hours",
"time_of_day",
"day_of_week",
"month",
"coffee_name"
]

def preprocess_input(data_dict):
    """Convert input dict to numpy array for prediction"""
    input_list=[data_dict[col] for col in feature_order]
    input_array=np.array(input_list,dtype=object).reshape(1,-1)
    return input_array

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict_api",methods=["POST"])
def predict_api():
    data=request.json["data"]
    processed=preprocess_input(data)
    output=model.predict(processed)[0]
    return jsonify(float(output))

@app.route("/predict",methods=["POST"])
def predict():
    data={col:request.form[col] for col in feature_order}
    processed=preprocess_input(data)
    output=model.predict(processed)[0]
    prediction_text="Predicted Price: ₹"+str(round(float(output),2))
    return render_template("index.html",prediction_text=prediction_text)

if __name__=="__main__":
    app.run(host="0.0.0.0",port=int(os.environ.get("PORT",5000)))