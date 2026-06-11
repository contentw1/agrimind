from typing import Dict, Any
from fastapi import FastAPI
import uvicorn


class Dashboard:
    def __init__(self, port: int = 8080):
        self.port = port
        self.app = FastAPI(title="AgriMind Dashboard")
        self.data_store: Dict[str, Any] = {}
        self._setup_routes()

    def _setup_routes(self):
        @self.app.get("/")
        async def root():
            return {"message": "AgriMind Dashboard"}
        
        @self.app.get("/data")
        async def get_data():
            return self.data_store

    def update_data(self, key: str, value: Any):
        self.data_store[key] = value

    def start(self):
        uvicorn.run(self.app, host="0.0.0.0", port=self.port)
