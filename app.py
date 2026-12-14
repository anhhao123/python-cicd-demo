from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Hello from Python Flask - Auto Deployed via GitHub Actions!</h1>
    <h2>Cap nhat lan 2 - CI/CD hoat dong thanh cong!</h2>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)