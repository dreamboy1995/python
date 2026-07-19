import asyncio

from fastapi import FastAPI, Depends

from dependencies import verify_api_key
from models import Order
from services import check_inventory, send_notification

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/create_order")
async def create_order(
        order: Order,
        api_key: str = Depends(verify_api_key)
):
    # 1.并发检查所有商品库存
    inventory_tasks = [check_inventory(item) for item in order.items]
    results = await asyncio.gather(*inventory_tasks)
    if not all(results):
        return {"error": "部分商品库存不足，订单创建失败"}

    # 2.生成订单ID
    order.assign_id()

    # 3.异步发送通知，不等待完成，提高响应速度
    asyncio.create_task(send_notification(order.order_id))

    return {
        "message": "订单创建成功",
        "order_id": order.order_id,
        "total_amount": order.total_amount
    }
