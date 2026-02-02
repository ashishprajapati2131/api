from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/ashish/<int:no>")
def is_prime(no):
    prime = True

    if no < 2:
        prime = False
    else:
        for i in range(2, int(no ** 0.5) + 1):
            if no % i == 0:
                prime = False
                break

    result = {
        "no": no,
        "answer": prime
    }
    return jsonify(result)

@app.route("/")
def hello():
    return "hello world"

if __name__ == "__main__":
    app.run(debug=True)
