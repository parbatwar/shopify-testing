from fastapi import FastAPI
import uvicorn
from routers import router
app = FastAPI()
app.include_router(router, prefix="/api/v1", tags=["Shopify"])

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
