from fastapi import FastAPI
from app.database import engine, Base
from app.routers.product import router as product_router

# Tự động tạo bảng trong MySQL nếu chưa tồn tại
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Product Management API",
    description="Hệ thống quản lý sản phẩm CRUD với FastAPI & MySQL",
    version="1.0.0"
)

# Gắn router sản phẩm vào hệ thống
app.include_router(product_router)

@app.get("/")
def root():
    return {"message": "Welcome to Product Management API. Go to /docs for Swagger UI."}