from fastapi import FastAPI

app = FastAPI()

@app.get('/new/')
async def simple():
    return {"msg": "Hello Prasanta 🚀"}


@app.get('/hello/')
async def hello():
    return {"msg": "Hello World"}


@app.get('/user/{name}')
async def get_user(name: str):
    return {"msg": f"Hello {name}"}
