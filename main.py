from fastapi import FastAPI
from fastapi.responses import JSONResponse

import uvicorn

app = FastAPI()

@app.get('/life')
async def life_check():
    return JSONResponse(status_code=200, content={"life": "ok"})

if __name__ == "__main__":
    uvicorn.run(app, port=3000, host="localhost")