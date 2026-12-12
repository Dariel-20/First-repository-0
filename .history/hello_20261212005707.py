from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", title="My Site")

@app.route("/greet", methods=["POST"])
def greet():
    name = request.form.get("name", "friend")
    return f"Hello, {name}!"

if __name__ == "__main__":
    app.run(debug=True)