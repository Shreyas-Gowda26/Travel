from fastapi import FastAPI
from travel_backend.routes import bus_stand
app = FastAPI()
@app.get("/")
def read_root():
    return {"message": "Welcome to the Travel Backend🚀"}

app.include_router(bus_stand.router)