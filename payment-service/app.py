from fastapi import FastAPI
from fastapi.responses import Response
from prometheus_client import Counter, Histogram, generate_latest

import random
import time
import logging

app = FastAPI()

logging.basicConfig(level=logging.INFO)

REQUESTS = Counter(
    "payment_requests_total",
    "Total payment requests"
)

ERRORS = Counter(
    "payment_errors_total",
    "Total payment failures"
)

LATENCY = Histogram(
    "payment_request_duration_seconds",
    "Payment request duration"
)

@app.get("/")
def home():
    return {"service":"payment-service"}

@app.get("/health")
def health():
    return {"status":"healthy"}

@app.get("/payments")
def payments():

    REQUESTS.inc()

    start = time.time()

    delay = random.uniform(0.1,2)

    time.sleep(delay)

    LATENCY.observe(
        time.time() - start
    )

    logging.info(
        "Payment request received"
    )

    if random.random() < 0.1:

        ERRORS.inc()

        logging.error(
            "Payment failed"
        )

        return {
            "payment":"FAILED"
        }

    return {
        "payment":"SUCCESS"
    }

@app.get("/metrics")
def metrics():

    return Response(
        generate_latest(),
        media_type="text/plain"
    )