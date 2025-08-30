# FastAPI 带认证的 HelloWorld 接口

这个项目使用 FastAPI 实现了两个接口：
1. 用户名密码登录接口
2. 需要认证的 HelloWorld 接口


## 技术栈
- FastAPI：用于构建 API 服务
- JWT：用于生成和验证认证令牌
- bcrypt：用于密码加密存储


## 安装依赖pip install -r requirements.txt
## 运行项目 终端 python main.py
服务将运行在 http://127.0.0.1:8000

## 接口说明

### 1. 登录接口
- 地址: POST /auth/login
- 参数: 
  - username: 用户名 (测试用: test)
  - password: 密码 (测试用: 123456)
- 返回: 包含 access_token 的 JSON

### 2. HelloWorld 接口
- 地址: GET /api/hello
- 请求头: Authorization: Bearer {access_token}
- 返回: "Hello World"

## 测试方法
1. 访问 http://127.0.0.1:8000/docs 查看自动生成的接口文档
2. 先调用 /auth/login 接口获取令牌
3. 点击右上角的 "Authorize" 按钮，输入令牌（格式: Bearer {token}）
4. 调用 /api/hello 接口，将返回 "Hello World"
 
或者使用接口测试工具 如postman apifox