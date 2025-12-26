from fastapi import FastAPI
from routes import auth, devices

app = FastAPI(title="Vizvolt API")

app.include_router(auth.router)
app.include_router(devices.router)

@app.get("/health")
def health():
    return {"status": "ok"}
