from fastapi import APIRouter, Path, Query

router = APIRouter(prefix="/product", tags=["权限验证"])

categories = [
    {
        "id": 1,
        "name": "饮料",
        "create_time": "2026-10-13 08:00:00",
    },
    {
        "id": 2,
        "name": "数码配件",
        "create_time": "2026-10-13 08:00:00",
    },
    {
        "id": 3,
        "name": "零食",
        "create_time": "2026-10-13 08:00:00",
    },
]

products = [
    {
        "id": 1,
        "category_id": 1,
        "name": "矿泉水",
        "price": "3.5",
        "stock": 100,
        "shelf_status": True,
        "create_time": "2026-10-13 10:00:00",
    },
    {
        "id": 2,
        "category_id": 1,
        "name": "可乐",
        "price": "5",
        "stock": 80,
        "shelf_status": True,
        "create_time": "2026-10-13 10:00:00",
    },
    {
        "id": 3,
        "category_id": 2,
        "name": "USB 数据线",
        "price": "19.9",
        "stock": 0,
        "shelf_status": True,
        "create_time": "2026-10-13 10:00:00",
    },
]


@router.get("/hello")
def hello():
    return {"message": "Hello world"}


@router.get("/{product_id}")
def read_product(product_id: int = Path(gt=0)):
    for product in products:
        if product_id == product["id"]:
            return product


@router.get("/")
def read_product(page: int = 1, page_size: int = 2):
    """接收页码和每页的条数"""
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "item": products[start:end],
        "total": len(products),
        "page": page,
        "page_size": page_size,
    }
