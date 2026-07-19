import uuid
from datetime import datetime
from typing import Optional
from typing import List

from pydantic import BaseModel, Field, field_validator


class OrderItem(BaseModel):
    product_id: str
    quantity: int = Field(gt=0, description='数量必须大于0')
    unit_price: float = Field(gt=0, description='单价必须大于0')

    @field_validator('product_id')
    @classmethod
    def validate_product_id(cls, v: str) -> str:
        if not v.startswith('PRD'):
            raise ValueError('产品ID必须以 PRD 开头')
        return v

    @property
    def total_price(self) -> float:
        return self.quantity * self.unit_price


class Order(BaseModel):
    order_id: Optional[str] = None
    items: List[OrderItem]
    created_at: datetime = Field(default_factory=datetime.now)
    special_note: Optional[str] = None

    @property
    def total_amount(self) -> float:
        return sum(item.total_price for item in self.items)

    def assign_id(self):
        self.order_id = str(uuid.uuid4())[:8]


if __name__ == '__main__':
    item1 = OrderItem(product_id='PRD001', quantity=2, unit_price=99.9)
    item2 = OrderItem(product_id='PRD002', quantity=1, unit_price=199.9)

    order = Order(items=[item1, item2], special_note='请工作日配送')
    order.assign_id()

    print(order.model_dump_json(indent=2))
    print(f'\n订单总金额： ￥{order.total_amount}')

    # 测试校验
    try:
        bad_item = OrderItem(product_id='BAD', quantity=0, unit_price=10)
    except Exception as e:
        print(f'校验错误：{e}')

    try:
        bad_item2 = OrderItem(product_id='ABC123', quantity=1, unit_price=10)
    except Exception as e:
        print(f'校验错误：{e}')
