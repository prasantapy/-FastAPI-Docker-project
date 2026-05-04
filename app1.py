@app.get('/user/{name}')
async def get_user(name: str):
    return {"msg": f"Hello {name}"}    
