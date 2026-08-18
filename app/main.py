from fastapi import FastAPI

app = FastAPI(title="ACDYON Job Ingestion")


@app.get("/health")
def health_check():
    return {"status": "ok"}