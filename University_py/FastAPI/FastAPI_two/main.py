from fastapi import FastAPI, Query, Depends

app = FastAPI()

# 中间件(自下而上开始执行)：在每次请求进入fastapi应用时都会被执行的函数
# 它在路由函数处理之前和响应返回给客户端之前执行
@app.middleware("http")
# 中间件函数顶部要用@app.middleware("http")装饰器
async def middleware1(request,call_next):
# 参2：传递请求给路径处理函数
    print('中间件1处理开始---start')
    response = await call_next(request)
    print('中间件1处理完成---end')
    return response

@app.middleware("http")
async def middleware2(request,call_next):
    print('中间件2处理开始---start')
    response = await call_next(request)
    print('中间件2处理完成---end')
    return response

# 中间件作用：给每个请求添加统一的处理逻辑（处理日志、身份验证、跨域、设置响应头、性能监控等）
@app.get("/")
async def root():
    return {"message": "Hello World"}

# 依赖注入：使用依赖注入系统来共享通用逻辑，避免代码重复
# 依赖项：可重复的组件（函数、类、模块等）
# 注入：fastapi自动帮你调用依赖项，将结果注入到路由函数中

# 简单来说：跟中间件类似，只是依赖注入由开发者手动指定，中间件在全局作用域中
from fastapi import Depends
# 分页参数共用逻辑
async def common_parameters(
        skip:int = Query(0,ge=0),
        limit:int = Query(10,le=60)
):
    return {"skip":skip,"limit":limit}

# 声明依赖项，依赖注入
@app.get("/news/news_list")
async def get_news_list(commons=Depends(common_parameters)):
    return commons

@app.get("/user/user_list")
async def get_user_list(commons=Depends(common_parameters)):
    return commons













