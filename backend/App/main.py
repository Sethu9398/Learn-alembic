from fastapi import FastAPI
from App.database import engine,Base

app = FastAPI()


try:
    with engine.connect() as connection:
        print("SQL Server connected successfully!")
except Exception as e:
    print("SQL Server connection failed:", e)

Base.metadata.create_all(bind=engine)

@app.get("/")
async def read_root():
    return {"Hello": "World"}