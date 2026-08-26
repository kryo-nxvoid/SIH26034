from fastapi import FastAPI

app = FastAPI(
    title="SIH26034 Compliance Checker API",
    description="Backend API for checking packaged commodity compliance",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "SIH26034 Backend is running"
    }