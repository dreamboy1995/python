import asyncio

from models import OrderItem


async def check_inventory(item: OrderItem) -> bool:
    """模拟调用库存服务，返回是否有库存"""
    await asyncio.sleep(0.5)  # 模拟IO延迟
    # 简单逻辑：如果商品ID是"PRD999"则视为缺货
    return item.product_id != "PRD999"


async def send_notification(order_id: str):
    """模拟发送订单通知（邮件/短信）"""
    await asyncio.sleep(0.3)
    print(f"通知已发送，订单号：{order_id}")
