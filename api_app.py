from fastapi import FastAPI
from domain.item import Item

app = FastAPI()

@app.put("/item")
def add_item(item:Item):
    return "Item Added"

@app.post("/item")
def update_item():
    return "Item Updated"

@app.get("/item")
def get_item():
    return "Sample Item"

@app.delete("/item")
def delete_item():
    return "Item deleted"

