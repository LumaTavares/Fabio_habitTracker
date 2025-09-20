from fastapi import FastAPI
from App.util.database import init_db
from App.controller.item import router 

App=FastAPI(title="Fabio app")

init_db()

App.include_router(router)

@App.get("/") #post - criar get - ler put - atualizar - delete
async def root():
    return {"message":"ok"}