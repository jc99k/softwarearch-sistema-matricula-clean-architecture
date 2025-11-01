import uvicorn

from src.infrastructure.adapter.ins.controllers import app

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
