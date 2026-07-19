from fastapi import Header, HTTPException
from typing import Annotated


async def verify_api_key(x_api_key: Annotated[str, Header()]):
    """从请求头X-API-Key获取密钥并校验"""
    if x_api_key != "secret_api_key_2024":
        raise HTTPException(status_code=403, detail="无效的API密钥")
    return x_api_key

