from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import requests

app = FastAPI()

@app.get("/")
def home():

    response = requests.get(
        "http://localhost:8002/dashboard"
    )

    data = response.json()

    return HTMLResponse(f"""
    <html>
    <body>

        <h1>Microservice Demo</h1>

        <h2>Users</h2>

        <pre>{data['users']}</pre>

        <h2>Orders</h2>

<pre>{data['orders']}</pre>

<h2>Payments</h2>

<pre>{data['payments']}</pre>

    </body>
    </html>
    """)