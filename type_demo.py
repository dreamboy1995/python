from datetime import datetime
from typing import Optional, Dict, List

from dotenv.parser import parse_value


def greet(name: str, age: int) -> str:
    return f'Hello {name}! I am {age} years old'


def find_user(user_id: int) -> Optional[str]:
    if user_id == 1:
        return 'Alice'
    return None


def process_tags(tags: List[str]) -> Dict[str, int]:
    return {tag: len(tags) for tag in tags}


def process_order(
        order_id: int,
        items: List[str],
        note: Optional[str] = None,
        created_at: Optional[datetime] = None
) -> Dict:
    if created_at is None:
        created_at = datetime.now()
    return {
        'order_id': order_id,
        'items_count': len(items),
        'note': note,
        'created_at': created_at.isoformat()
    }


if __name__ == '__main__':
    print(greet('Alice', 1))
    print(find_user(1))
    print(process_tags(['python', 'type', 'hint']))
    # print(parse_value(42))
    print(process_order(1, ['item1', 'item2', 'item3'], note='test'))
