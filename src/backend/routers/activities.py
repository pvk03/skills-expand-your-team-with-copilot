"""Endpoints for saree catalog and order placement."""

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, field_validator

from ..database import orders_collection, sarees_collection

router = APIRouter(prefix="/sarees", tags=["sarees"])


class OrderRequest(BaseModel):
    saree_id: str = Field(..., min_length=2)
    customer_name: str = Field(..., min_length=2, max_length=80)
    customer_email: str = Field(..., min_length=5, max_length=120)
    quantity: int = Field(default=1, ge=1, le=10)
    shipping_address: str = Field(..., min_length=10, max_length=250)

    @field_validator("customer_email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        if "@" not in value or "." not in value.split("@")[-1]:
            raise ValueError("Invalid email format")
        return value.lower()


@router.get("", response_model=List[Dict[str, Any]])
@router.get("/", response_model=List[Dict[str, Any]])
def get_sarees(
    q: Optional[str] = None,
    fabric: Optional[str] = None,
    region: Optional[str] = None,
    occasion: Optional[str] = None,
    max_price: Optional[int] = None,
) -> List[Dict[str, Any]]:
    query: Dict[str, Any] = {}

    if q:
        query["$or"] = [
            {"name": {"$regex": q, "$options": "i"}},
            {"description": {"$regex": q, "$options": "i"}},
        ]
    if fabric:
        query["fabric"] = {"$regex": f"^{fabric}$", "$options": "i"}
    if region:
        query["region"] = {"$regex": f"^{region}$", "$options": "i"}
    if occasion:
        query["occasion"] = {"$regex": f"^{occasion}$", "$options": "i"}
    if max_price is not None:
        query["price_inr"] = {"$lte": max_price}

    sarees: List[Dict[str, Any]] = []
    for saree in sarees_collection.find(query).sort("price_inr", 1):
        saree["id"] = saree.pop("_id")
        sarees.append(saree)
    return sarees


@router.get("/meta/filters", response_model=Dict[str, List[str]])
def get_filter_values() -> Dict[str, List[str]]:
    def unique_values(field: str) -> List[str]:
        return sorted(
            [value for value in sarees_collection.distinct(field) if isinstance(value, str)]
        )

    return {
        "fabrics": unique_values("fabric"),
        "regions": unique_values("region"),
        "occasions": unique_values("occasion"),
    }


@router.post("/orders")
def place_order(order: OrderRequest) -> Dict[str, Any]:
    saree = sarees_collection.find_one({"_id": order.saree_id})
    if not saree:
        raise HTTPException(status_code=404, detail="Saree not found")

    if saree["stock"] < order.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    stock_update = sarees_collection.update_one(
        {"_id": order.saree_id, "stock": {"$gte": order.quantity}},
        {"$inc": {"stock": -order.quantity}},
    )
    if stock_update.modified_count == 0:
        raise HTTPException(status_code=400, detail="Stock changed, please retry")

    total_price = saree["price_inr"] * order.quantity
    order_data = {
        "saree_id": order.saree_id,
        "saree_name": saree["name"],
        "customer_name": order.customer_name,
        "customer_email": order.customer_email,
        "quantity": order.quantity,
        "shipping_address": order.shipping_address,
        "total_price_inr": total_price,
        "status": "confirmed",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    result = orders_collection.insert_one(order_data)

    return {
        "order_id": str(result.inserted_id),
        "message": f"Order placed for {order.quantity} x {saree['name']}",
        "total_price_inr": total_price,
    }


@router.get("/orders", response_model=List[Dict[str, Any]])
def get_orders(customer_email: Optional[str] = None) -> List[Dict[str, Any]]:
    query: Dict[str, Any] = {}
    if customer_email:
        query["customer_email"] = customer_email

    orders: List[Dict[str, Any]] = []
    for order in orders_collection.find(query).sort("created_at", -1):
        order["id"] = str(order.pop("_id"))
        orders.append(order)
    return orders