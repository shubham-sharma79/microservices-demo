from fastapi import FastAPI
from fastapi.responses import Response
from prometheus_client import Counter, Histogram, generate_latest

import random
import logging
import time

app = FastAPI()

logging.basicConfig(level=logging.INFO)

REQUESTS = Counter(
    "order_requests_total",
    "Total order requests"
)

ERRORS = Counter(
    "order_errors_total",
    "Total order failures"
)

LATENCY = Histogram(
    "order_request_duration_seconds",
    "Order request latency"
)

@app.get("/")
def home():
    return {"service":"order-service"}

@app.get("/health")
def health():
    return {"status":"healthy"}

@app.get("/orders")
def orders():

    REQUESTS.inc()

    start = time.time()

    delay = random.uniform(0.1,3)

    time.sleep(delay)

    LATENCY.observe(
        time.time() - start
    )

    logging.info(
        "Order request received"
    )

    if random.random() < 0.15:

        ERRORS.inc()

        logging.error(
            "Order service failed"
        )

        return {
            "status":"FAILED"
        }

    return {
        "orders":[
            {
                "id":101,
                "status":"SUCCESS"
            }
        ]
    }

@app.get("/metrics")
def metrics():

    return Response(
        generate_latest(),
        media_type="text/plain"
    )