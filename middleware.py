import time
import uuid
from fastapi import Request
from metrics import REQUEST_COUNT, ERROR_COUNT, REQUEST_LATENCY
from logger import logger


async def observability_middleware(request: Request, call_next):
    trace_id = str(uuid.uuid4())

    start_time = time.time()
    REQUEST_COUNT.inc()

    try:
        response = await call_next(request)
    except Exception as e:
        ERROR_COUNT.inc()
        logger.error(
            "Request failed",
            extra={"trace_id": trace_id}
        )
        raise e

    latency = time.time() - start_time
    REQUEST_LATENCY.observe(latency)

    logger.info(
        f"{request.method} {request.url} latency={latency:.3f}s",
        extra={"trace_id": trace_id}
    )

    response.headers["X-Trace-ID"] = trace_id
    return response
