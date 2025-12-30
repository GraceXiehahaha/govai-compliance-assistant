from fastapi import FastAPI

app = FastAPI(
    title="GovAI Compliance Assistant",
    version="0.1.0",
    description="MVP backend for GovAI Compliance Assistant"
)

@app.get("/health")
def health_check():
    return {"status": "ok"}
