from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from api.routes import router

app = FastAPI(title="Estate Planning AI (Hackathon)")
app.include_router(router)
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")
