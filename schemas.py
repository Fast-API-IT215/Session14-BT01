from pydantic import BaseModel

# Schema chung chứa các trường cơ bản
class ProductBase(BaseModel):
    name: str
    price: float

# Schema dùng khi Client gửi dữ liệu lên để Thêm/Sửa sản phẩm
class ProductCreate(ProductBase):
    pass

# Schema dùng khi trả dữ liệu về cho Client (bao gồm cả ID)
class ProductResponse(ProductBase):
    id: int

    class Config:
        from_attributes = True