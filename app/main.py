from fastapi import FastAPI
from app.agents.agent import handle_query
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all (for dev)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"msg": "AI Agent Running"}

@app.post("/chat")
def chat(query: str):
    return handle_query(query)