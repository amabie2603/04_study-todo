from fastapi import FastAPI
from todo.router import router

app = FastAPI(title="Todo API")
app.include_router(router)
