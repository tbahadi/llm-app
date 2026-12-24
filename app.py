import time
import random
from flask import Flask, request, jsonify, g, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
app.json.ensure_ascii = False

REQUESTS = Counter("app_requests_total", "Total requests", ["endpoint", "status"])
LATENCY = Histogram("app_request_seconds", "Request time in seconds", ["endpoint"])
TOKENS = Counter("llm_tokens_total", "Total tokens")


@app.before_request
def start_timer():
    g.start = time.time()


@app.after_request
def record_metrics(response):
    endpoint = request.url_rule.rule if request.url_rule else "unknown"
    if endpoint != "/metrics":
        REQUESTS.labels(endpoint, response.status_code).inc()
        LATENCY.labels(endpoint).observe(time.time() - g.start)
    return response


def ask_llm(question):
    time.sleep(random.uniform(0.5, 2))
    return "This is a test reply", random.randint(50, 300)


@app.route("/health")
def health():
    return {"status": "ok"}


@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


@app.route("/ask", methods=["POST"])
def ask():
    question = request.get_json().get("question", "")
    start = time.time()
    answer, tokens = ask_llm(question)
    TOKENS.inc(tokens)
    elapsed = round(time.time() - start, 2)
    return jsonify(answer=answer, tokens=tokens, elapsed=elapsed)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
