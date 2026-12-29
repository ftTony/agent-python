from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, HTTPException, Path, Query
from pydantic import BaseModel, Field, HttpUrl
from decimal import Decimal
from typing import Annotated, Literal
from collections.abc import Iterator, AsyncIterable
from fastapi.sse import EventSourceResponse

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
    # for product in products:
    #     if product_id == product["id"]:
    #         return product
    return get_product_or_404((product_id))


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


class ProductCreate(BaseModel):
    """新增商品客户端"""

    category_id: int = Field(gt=0, description="商品分类的ID，必须是一些事数")
    name: str = Field(
        min_length=1, max_length=50, description="商品名称必填，不超过50个字符"
    )
    price: Decimal = Field(
        ge=0, decimal_places=2, max_digits=8, description="商品价格，保留2位"
    )
    stock: int = Field(default=0, ge=0, description="库存不小于0")
    shelf_status: bool = Field(default=True, description="上架状态")


class ProductUpdate(BaseModel):
    """商品客户端局部修改"""

    category_id: int | None = Field(
        default=None, gt=0, description="商品分类的ID，必须是一些事数"
    )
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=50,
        description="商品名称必填，不超过50个字符",
    )
    price: Decimal | None = Field(
        default=None,
        ge=0,
        decimal_places=2,
        max_digits=8,
        description="商品价格，保留2位",
    )
    stock: int | None = Field(default=None, ge=0, description="库存不小于0")
    shelf_status: bool | None = Field(default=None, description="上架状态")


@router.post("/v2")
def create_product2(payload: ProductCreate):
    """接收商品新增的数据，暂时先返回校验后数据"""
    name = payload.name.strip()
    if not name:
        raise HTTPException(status_code=400, detail="商品的名称不能为空")
    # id_exsits = False
    # for category in categories:
    #     if payload.category_id == category["id"]:
    #         id_exsits = True
    #         break

    # if not id_exsits:
    #     raise HTTPException(status_code=400, detail="分类id不存在")
    if not any(payload.category_id == category["id"] for category in categories):
        raise HTTPException(status_code=400, detail="分类id不存在")
    payload.name = name
    next_id = max((product["id"] for product in products), default=0) + 1
    payload.model_dump()
    product = {
        **payload.model_dump(),
        "id": next_id,
        "create_time": datetime.now(timezone(timedelta(hours=8))).strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
    }  # **解构
    products.append((product))
    return products


def get_product_or_404(product_id: int):
    """"""
    product = next((item for item in products if item["id"] == product_id), None)
    if product is None:
        raise HTTPException(status_code=404, detail="商品不存在")
    return product


@router.patch("/{product_id}")
def update_product(payload: ProductUpdate, product_id: int = Path(gt=0)):
    """接收商品修改字段的数据，更新对应的商品字段数据，返回修改后的商品数据"""
    # 确认商品是否存在
    product = get_product_or_404(product_id)
    # 看下本次提交的数据有无新增的字段需要改动
    changes = payload.model_dump(exclude_unset=True, exclude_none=True)
    if not changes:
        raise HTTPException(status_code=400, detail="至少提交一个需要修改")
    for field, value in changes.items():
        if value is None:
            # 判断客户端是否提交了 值为None
            raise HTTPException(status_code=400, detail=f"{field}的值不允许为 null")
    if "name" in changes:
        changes["name"] = changes["name"].strip()  # 去掉空格
        if not changes["name"]:
            raise HTTPException(status_code=400, detail="商品名称不能为空")

    if "category_id" in changes:
        if not any(category["id"] == changes["category_id"] for category in categories):
            raise HTTPException(status_code=400, detail="商品分类不存在")

    product.update(changes)
    return product


@router.delete("/{product_id}")
def delete_product(product_id: int):
    """根据商品ID删除商品"""
    product = get_product_or_404(product_id)
    products.remove(product)
    return {"message": "商品删除成功！"}


class FilterParams(BaseModel):
    model_config = {"extra": "forbid"}

    limit: int = Field(default=100, ge=1, le=100)
    offset: int = Field(default=0, ge=0)
    order_by: Literal["created_at", "updated_at"] = "created_at"
    tags: list[str] = []


class Item(BaseModel):
    name: str
    description: str | None


items = [
    Item(name="Plumbus", description="A multi-purpose household device."),
    Item(name="Portal Gun", description="A portal opening device."),
    Item(name="Meeseeks Box", description="A box that summons a Meeseeks."),
]


# 静态路径必须写在 /items/{item_id} 前面，否则 "stream" 会被当成 item_id
@router.get("/items/stream", response_class=EventSourceResponse)
async def sse_items() -> AsyncIterable[Item]:
    for item in items:
        yield item


@router.get("/items/")
async def read_items_filter(
    filter_query: Annotated[FilterParams, Query()],
):
    return filter_query


@router.get("/items/{item_id}")
async def read_items(
    item_id: Annotated[int, Path(title="The ID of the item to get", gt=0, le=1000)],
    q: str,
):
    results = {"item_id": item_id}
    if q:
        results.update({"q": q})
    return results


class Image(BaseModel):
    url: HttpUrl
    name: str


class Item1(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None
    tags: set[str] = set()
    image: Image | None = None


@router.put("/items1/{item_id}")
async def update_item(item_id: int, item: Item):
    results = {"item_id": item_id, "item": item}
    return results
