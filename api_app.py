from fastapi import FastAPI
from domain.item import Item
from controller.address_book_api import router as address_book_router

app = FastAPI()
app.include_router(address_book_router)


