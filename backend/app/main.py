from fastapi import FastAPI
from app.controllers.user_controller import router
from app.config.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(router)