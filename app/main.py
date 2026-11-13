from fastapi import FastAPI

app = FastAPI(
    title="JobMatch API",
    version="0.1.0",
    description="Simple job matching service",
)


@app.get("/health")
def health_check():
    return {"status": "ok"}
