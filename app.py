from flask import Flask, request, jsonify
from paraphraser import paraphrase_text

app = Flask(__name__)

@app.route('/paraphrase', methods=['POST'])
def paraphrase():
    data = request.json.get('text', '')
    result = paraphrase_text(data)
    return jsonify({"paraphrased": result})

@app.route('/', methods=['GET'])
def home():
    return {"message": "Paraphraser API is running"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
