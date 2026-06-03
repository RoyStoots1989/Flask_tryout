from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<p>Ik heb het voor elkaar gekregen, maar ik snap niet hoe</p>"

if __name__ == "__main__":
    app.run(port=5000, debug=True)
    #code lijkt te kloppen