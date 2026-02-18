from prometheus_client import Counter, Histogram

# request count (throughput)
REQUEST_COUNT = Counter(
    "tts_requests_total", "Total TTS requests"
)

# error count
ERROR_COUNT = Counter(
    "tts_errors_total", "Total TTS errors"
)

# latency
REQUEST_LATENCY = Histogram(
    "tts_request_latency_seconds", "TTS latency"
)
