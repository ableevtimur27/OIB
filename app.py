from flask import Flask, jsonify
import os
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Приложение успешно размещено в облаке",
        "provider": "Render.com (Free Web Service)",
        "student_project": "Курсовая / лабораторная работа по ТСППО",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "status": "running"
    })

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
print('Hello')
