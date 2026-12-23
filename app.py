from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
      <head>
        <title>Docker Kubernetes AWS Project</title>
      </head>
      <body>
        <h1>Hello Gayatri Version 2!</h1>
        <h2>Docker + Kubernetes Deployment</h2>
        <p>Application successfully running on AWS EC2.</p>
        <p>Deployed using Docker and Kubernetes.</p>
      </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
