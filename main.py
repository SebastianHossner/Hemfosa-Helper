import requests
from flask import Flask, render_template

app = Flask(__name__)

# ==================================================== #

def get_Hemfosa_SL_data() -> list:
    url = "https://transport.integration.sl.se/v1/sites/9725/departures"
    resp = requests.get(url)
    x = resp.json()
    ret_list = []
    for i, v in enumerate(x["departures"]):
        ret_list.append((x["departures"][i]["destination"], x["departures"][i]["display"]))

    print("-> Requested departure data")

    return ret_list

@app.route("/")
def profile():
    trainList = list(get_Hemfosa_SL_data())
    return render_template("homepage.html", trainList=trainList)

if __name__ == "__main__": 
    app.run(debug=True, host="0.0.0.0", port=5003)
