from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from limiter import TokenBucket

app = FastAPI()
buckets = {}

CAPACITY = 5
REFILL_RATE = 1

def get_bucket(ip):
    if ip not in buckets:
        buckets[ip] = TokenBucket(
            capacity=CAPACITY,
            refill_rate=REFILL_RATE
        )
    return buckets[ip]

@app.middleware("http")
async def rate_limit(request: Request, call_next):
    client_ip = request.client.host
    bucket = get_bucket(client_ip)

    if not bucket.consume():
        return JSONResponse(
            status_code=429,
            content={"message": "Too Many Requests"}
        )
    return await call_next(request)
    return response

@app.get("/")
async def home():
    return{
        "message": "API Working!!"
    }

@app.get("/data")
async def get_data():
    return{
        "data": "Protected API Data"
    }