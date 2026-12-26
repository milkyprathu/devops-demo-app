from flask import Flask, jsonify
import socket

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head>
        <title>DevOps Demo Application</title>
    </head>
    <body style="font-family: Arial; text-align: center; margin-top: 100px;">
        <h1>Welcome to DevOps Demo Application!</h1>
        <h2>Application Status: Running</h2>
        <p>Deployed using Jenkins, Docker and Kubernetes.</p>
        <p>Hostname: """ + socket.gethostname() + """</p>
    </body>
    </html>
    """

@app.route('/health')
def health():
    return jsonify(status="healthy"), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
