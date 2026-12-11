import os
import socket
import time

from flask import Flask, Response, jsonify, request
from prometheus_client import (CONTENT_TYPE_LATEST, CollectorRegistry, Counter,
                               Gauge, Histogram, generate_latest, multiprocess)

app = Flask(__name__)

REQUESTS = Counter("http_requests_total", "Requêtes HTTP", ["method", "endpoint", "status"])
LATENCY = Histogram(
    "http_request_duration_seconds",
    "Latence des requêtes HTTP",
    ["method", "endpoint"],
    buckets=(0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5),
)
IN_PROGRESS = Gauge("http_requests_in_progress", "Requêtes en cours", multiprocess_mode="livesum")
APP_INFO = Gauge("app_info", "Version de l'application", ["version"], multiprocess_mode="max")
APP_INFO.labels(os.getenv("APP_VERSION", "inconnue")).set(1)

IGNORED_PATHS = {"/metrics", "/health"}


@app.before_request
def _metrics_start():
    request._start = time.time()
    IN_PROGRESS.inc()


@app.after_request
def _metrics_record(resp):
    IN_PROGRESS.dec()
    if request.path not in IGNORED_PATHS:
        endpoint = request.url_rule.rule if request.url_rule else "inconnu"
        LATENCY.labels(request.method, endpoint).observe(time.time() - request._start)
        REQUESTS.labels(request.method, endpoint, str(resp.status_code)).inc()
    return resp


@app.get("/metrics")
def metrics():
    if os.getenv("PROMETHEUS_MULTIPROC_DIR"):
        registry = CollectorRegistry()
        multiprocess.MultiProcessCollector(registry)
        data = generate_latest(registry)
    else:
        data = generate_latest()
    return Response(data, mimetype=CONTENT_TYPE_LATEST)


@app.get("/")
def index():
    return jsonify(message="Hello DevSecOps", pod=socket.gethostname())


@app.get("/health")
def health():
    return jsonify(status="ok")
