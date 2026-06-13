from fastapi import FastAPI
from app.routes.predict import router as predict_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()   


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Mental Health AI API Running"}

app.include_router(predict_router)
