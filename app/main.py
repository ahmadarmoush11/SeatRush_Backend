from fastapi import FastAPI

app = FastAPI(title="SeatRush API")


@app.get("/health")
async def health():
    return {"status": "ok"}