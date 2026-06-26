from flask import Flask, jsonify
import platform
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "app": "SecureOps Pipeline",
        "company": "dPhish Style Project",
        "status": "running",
        "version": "1.0.0"
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": str(datetime.datetime.now()),
        "system": platform.system()
    })

@app.route('/info')
def info():
    return jsonify({
        "python_version": platform.python_version(),
        "machine": platform.machine(),
        "node": platform.node()
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)