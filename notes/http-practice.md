# HTTP Practice

## GET /todos/1
- 状态码: 200
- Content-Type: application/json
- 说明: 请求成功

## GET /todos/999999
- 状态码: 404
- 说明: 资源不存在

## 常见状态码
- 200 OK: 请求成功
- 201 Created: 创建成功
- 400 Bad Request: 参数错误
- 401 Unauthorized: 未登录或 Token 无效
- 403 Forbidden: 已登录但无权限
- 404 Not Found: 资源不存在
- 500 Internal Server Error: 服务端异常