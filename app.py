from flask import Flask, request, jsonify
import dateparser

app = Flask(__name__)

@app.post("/parse")
def parse_date():
    text = request.json.get("text", "")
    dt = dateparser.parse(text)
    if dt:
        return jsonify({"date": dt.date().isoformat()})
    return jsonify({"date": None})
