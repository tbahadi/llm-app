import time
import random
from flask import Flask, request, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False


def ask_llm(question):
    time.sleep(random.uniform(0.5, 2))
    return "هذا رد من تركي باهادي تجريبي", random.randint(50, 300)


@app.route("/health")
def health():
    return {"status": "ok"}


@app.route("/ask", methods=["POST"])
def ask():
    question = request.get_json().get("question", "")
    start = time.time()
    answer, tokens = ask_llm(question)
    elapsed = round(time.time() - start, 2)
    return jsonify(answer=answer, tokens=tokens, elapsed=elapsed)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
