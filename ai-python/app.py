
from flask import Flask, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
vectorizer = TfidfVectorizer()

@app.route("/match", methods=["POST"])
def match_resume():
    data = request.json
    resume = data["resume"]
    job = data["job"]
    vectors = vectorizer.fit_transform([resume, job])
    score = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
    return jsonify({"match_score": float(score)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
