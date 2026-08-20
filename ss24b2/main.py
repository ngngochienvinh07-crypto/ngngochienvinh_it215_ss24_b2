from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config.cors_config import CORS_SETTINGS
from middleware.role_middleware import RoleCheckMiddleware
from routers.order_router import router as order_router

app = FastAPI()


app.add_middleware(RoleCheckMiddleware)
app.add_middleware(CORSMiddleware, **CORS_SETTINGS)

app.include_router(order_router)
