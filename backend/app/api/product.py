from fastapi import APIRouter, Path, Query
from pydantic import BaseModel, Field
from decimal import Decimal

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
        "price": 3.5,
        "stock": 100,
        "shelf_status": True,
        "create_time": "2026-10-13 10:00:00",
    },
    {
        "id": 2,
        "category_id": 1,
        "name": "可乐",
        "price": 5.0,
        "stock": 80,
        "shelf_status": True,
        "create_time": "2026-10-13 10:00:00",
    },
    {
        "id": 3,
        "category_id": 2,
        "name": "USB 数据线",
        "price": 19.9,
        "stock": 0,
        "shelf_status": True,
        "create_time": "2026-10-13 10:00:00",
    },
]


@router.get("/hello")
def hello():
    return {"message": "Hello world"}


@router.get("/count")
def get_products_count():
    return {"count": len(products)}


@router.get("/{product_id}")
def read_product(product_id: int = Path(gt=0)):
    for product in products:
        if product_id == product["id"]:
            return product


@router.get("/")
def read_product(
    page: int = Query(default=1, ge=1, description="页码，从1开始"),
    page_size: int = Query(default=2, ge=1, le=100, description="每页的条数，默认是2"),
    keywords: str | None = Query(
        default=None, max_length=50, description="查询关键字，根据商品名称筛选"
    ),
):
    """接收页码和每页的条数"""
    print(keywords)
    filter_products = products
    if keywords and keywords.strip():
        search_text = keywords.strip().lower()
        filter_products = []
        for product in products:
            if search_text in product["name"].lower():  # 根据输入的关键字 匹配商品名称
                filter_products.append(product)

    start = (page - 1) * page_size
    end = start + page_size
    return {
        # "filter_products": filter_products,
        "item": filter_products,
        "total": len(products),
        "page": page,
        "page_size": page_size,
    }


class ProductCreat(BaseModel):
    """新增商品客户端"""

    category_id: int = Field(gt=0, description="商品分类的ID，必须是一些事数")
    name: str
    price: Decimal
    stock: int = 0
    shelf_status: bool = True


@router.post("/v2")
def read_product2(payload: ProductCreat):
    """接收商品新增的数据，暂时先返回校验后数据"""
    return payload.model_dump()
