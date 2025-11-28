from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="basic-fastapi", version="0.1.0")


class Item(BaseModel):
    id: int
    name: str
    description: str | None = None


fake_db: dict[int, Item] = {}


@app.get("/", tags=["root"])
def read_root() -> dict[str, str]:
    return {"message": "Hello from basic-fastapi"}


@app.get("/items/{item_id}", response_model=Item, tags=["items"])
def read_item(item_id: int):
    item = fake_db.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.post("/items", response_model=Item, tags=["items"]) 
def create_item(item: Item):
    if item.id in fake_db:
        raise HTTPException(status_code=400, detail="Item id already exists")
    fake_db[item.id] = item
    return item
