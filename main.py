from fastapi import FastAPI
from middleware import observability_middleware
from prometheus_client import generate_latest
from fastapi.responses import Response
from tts import generate_tts

app = FastAPI(title="TTS Observability Service")

# middleware
app.middleware("http")(observability_middleware)


# health check
@app.get("/health")
async def health():
    return {"status": "healthy"}


# TTS endpoint
@app.post("/tts")
async def tts(text: str):
    audio = await generate_tts(text)
    return {"audio": audio}


# metrics endpoint (Prometheus scrape)
@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")


# simple monitoring dashboard
@app.get("/dashboard")
def dashboard():
    return {
        "service": "tts",
        "metrics": {
            "latency": "available in /metrics",
            "error_rate": "available in /metrics",
            "throughput": "available in /metrics",
        },
        "health": "/health",
        "tracing": "trace id in headers",
    }


# graceful shutdown
@app.on_event("shutdown")
def shutdown():
    print("Shutting down TTS service gracefully...")
