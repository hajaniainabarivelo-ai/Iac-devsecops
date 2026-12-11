from app import app


def test_metrics_expose_http_counters():
    client = app.test_client()
    client.get("/")
    client.get("/inexistant")
    body = client.get("/metrics").get_data(as_text=True)
    assert "http_requests_total" in body
    assert 'endpoint="/"' in body
    assert "http_request_duration_seconds_bucket" in body


def test_health_not_counted():
    client = app.test_client()
    client.get("/health")
    body = client.get("/metrics").get_data(as_text=True)
    assert 'endpoint="/health"' not in body
