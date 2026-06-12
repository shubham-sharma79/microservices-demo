from fastapi import FastAPI
from fastapi.responses import Response
from prometheus_client import Counter, Histogram, generate_latest

import logging
import random
import time

app = FastAPI()

logging.basicConfig(level=logging.INFO)

REQUESTS = Counter(
    "user_requests_total",
    "Total user requests"
)

LATENCY = Histogram(
    "user_request_duration_seconds",
    "User request latency"
)

@app.get("/")
def home():
    return {"service": "user-service"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/users")
def users():

    REQUESTS.inc()

    start = time.time()

    delay = random.uniform(0.1,1)

    time.sleep(delay)

    LATENCY.observe(
        time.time() - start
    )

    logging.info(
        "User API called"
    )

    return {
        "users":[
            {
                "id":1,
                "name":"John"
            },
            {
                "id":2,
                "name":"Alice"
            }
        ]
    }

@app.get("/metrics")
def metrics():

    return Response(
        generate_latest(),
        media_type="text/plain"
    )