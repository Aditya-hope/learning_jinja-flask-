

from flask import Flask,render_template
app=Flask(__name__)
import requests
genderize_endpoint="https://api.genderize.io"
agify_endpoint="https://api.agify.io"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/guess/<name>")
def guess(name):
    parameters = {
        "name": name
    }

    response_genderize = requests.get(url=genderize_endpoint, params=parameters)
    temp_1=response_genderize.json()
    gender=temp_1["gender"]
    response_agify=requests.get(url=agify_endpoint,params=parameters)
    temp_2=response_agify.json()
    age=temp_2["age"]
    return render_template("guess.html",name=name,gender=gender,age=age)

@app.route("/blog/<num>")
def get_blog(num):
    print(num)
    blog_url=" https://api.npoint.io/c790b4d5cab58020d391"
    response=requests.get(url=blog_url)
    all_posts=response.json()
    return render_template("blog.html",posts=all_posts)





if __name__=="__main__":
    app.run(debug=True)
