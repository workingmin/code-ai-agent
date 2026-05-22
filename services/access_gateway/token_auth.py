"""接入网关 - 应用层 token 鉴权模块。

职责:
- 校验请求头 `Authorization: Bearer <token>`
- 对接公司既有研发权限管控体系(业内通用方案 + 标准对接接口表述,详 SADS §1.4 #5)
- 鉴权失败返回 401

注意:nginx 前置已做按 token 维度限速 + 黑名单(详 deploy/nginx/nginx.conf 与 SADS §5.5.5);
本模块为应用层补充鉴权,不与 nginx 限速冲突。
"""


async def verify_token(authorization: str | None) -> str:
    """校验 Bearer token 并返回 user_token。

    Args:
        authorization: 请求头 Authorization 值,期望 `Bearer <token>` 格式。

    Returns:
        user_token 字符串(用于操作日志元数据 user_token 字段)。

    Raises:
        HTTPException(401): 鉴权失败。
    """
    raise NotImplementedError
