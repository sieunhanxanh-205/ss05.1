"""
STT 1: SP001, name: laptop dell, price 16000000 stock: 5
Kết quả hiện tại: vẫn tạo thành công sản phẩm mới 
Kết quả mong muốn: hệ thống phải chặn lại và báo lỗi
Lỗi phát hiện: API ko hề kiểm tra sự trùng lặp trước khi append

STT2: SP002, name: chuột ko dây, price: 600000 stock: 6
Kết quả hiện tại: vẫn tạo thành công sản phẩm mới
Kết quả mong muốn: Hệ thống báo lỗi 
"""
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
app = FastAPI()
products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]

class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int
    
@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    for p in products:
        if p["code"] == product.code:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail = f"Mã sản phẩm {product.code} đã tồn tại trong hệ thống"
            )
    new_product ={
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }
    products.append(new_product)
    return {
        "message": "Thêm thành công",
        "data": new_product
    }