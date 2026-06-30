""" 
Input: product_id lấy từ URL path, và body JSON gồm code, name, price, stock.
Output thành công: status 200, trả về thông tin sản phẩm sau khi cập nhật (id, code, name, price, stock).
Output thất bại:

product_id không tồn tại: 404, {"detail": "Product not found"}
code trùng với sản phẩm khác: 400, {"detail": "Product code already exists"}
name rỗng: 400, {"detail": "Name cannot be empty"}
price <= 0: 400, {"detail": "Price must be greater than 0"}
stock < 0: 400, {"detail": "Stock must be greater than or equal to 0"}

"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]


class ProductUpdate(BaseModel):
    code: str
    name: str
    price: int
    stock: int


@app.put("/products/{product_id}")
def update_product(product_id: int, data: ProductUpdate):
    product = None
    for p in products:
        if p["id"] == product_id:
            product = p
            break
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    for p in products:
        if p["code"] == data.code and p["id"] != product_id:
            raise HTTPException(status_code=400, detail="Product code already exists")

    if data.name.strip() == "":
        raise HTTPException(status_code=400, detail="Name cannot be empty")

    if data.price <= 0:
        raise HTTPException(status_code=400, detail="Price must be greater than 0")

    if data.stock < 0:
        raise HTTPException(status_code=400, detail="Stock must be greater than or equal to 0")

    product["code"] = data.code
    product["name"] = data.name
    product["price"] = data.price
    product["stock"] = data.stock

    return product