from fastapi import FastAPI,Path,Query

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}

# 路由写法
@app.get("/hello")
async def say_hello():
    return {"message": "Hello"}

# 路径参数：指向唯一的、特定的资源
# URL路径的一部分：/book/{id}  方法：get
@app.get("/book/{id}")
# 这里的id：int意思是约定传入的参数类型为int(python原生类型参数注解)
# 更严格的类型注解可以用Path(Path参数：...代表必填，gt/ge 大于/大于等于，lt/le 小于/小于等于 ，description 概述，min_length/max_length 长度限制)
async def say_book(id: int = Path(...,gt=0,lt=101,description="书籍id，取值范围1-100")):
    return {"id":id, "title":f"这是第{id}本书" }

# 查询参数：对资源集合进行过滤、排序、分页等操作
# URL？之后：k1=v1&k2=v2    方法：get
# 无法识别的路径参数会被解释为查询参数，查询参数可以设置默认值
@app.get("/news/news_list")
# Query类型注解,...代表必填，gt/ge 大于/大于等于，lt/le 小于/小于等于 ，description 概述
async def get_news_list(
        skip:int = Query(0,description="skip是跳过的记录数",lt=100),
        limit:int = Query(10,description="limit是返回的记录数",lt=100)
):
    return {"skip":skip,"limit":limit}

# 请求体：创建、更新资源携带大量数据，如：JSON
# HTTP请求的消息体（body）中   方法：POST、PUT等
# 在HTTP协议中，一个完整的请求消息由请求行（请求方法、URL、http协议版本）、请求头（元数据信息Content-Type、Authorization）、请求体（实际要发送的数据内容）组成
# 用法：定义类型并做类型注解
from pydantic import BaseModel,Field
# 用户注册功能
# 请求体参数的类型注解：Field函数,...代表必填，gt/ge 大于/大于等于，lt/le 小于/小于等于，default 默认值 ，description 概述，min_length/max_length 长度限制
class User(BaseModel):
    username: str = Field(default='张三',min_length=2,max_length=10)
    password: str = Field(...)

@app.post("/register")
async def register(user: User):
    return user

# 默认情况下，fastapi会自动将路径操作函数返回的py对象经由jsonable_encoder转换为JSON格式
# 如果需要返回非JSON数据，fastapi提供了丰富的响应类型来返回不同数据
#   HTMLResponse        返回HTML内容    return HTMLResponse(html_content)
#   PlainResponse       返回纯文本      return  PlainResponse("text")
#   FileResponse        返回文件下载      return FileResponse(path)
#   StreamingResponse   流式响应        生成器返回数据
#   RedirectResponse    重定向         return  RedirectResponse(url)

# 设置响应类型的方式：装饰器中指定响应类（比较简单的HTML、纯文本）   或者  返回响应对象（文件下载、图片、流式响应）
from fastapi.responses import HTMLResponse
@app.get("/html",response_class=HTMLResponse)
async def get_html():
    return "<h1>Hello World</h1>"

from fastapi.responses import FileResponse
@app.get("/files")
async def get_files():
    return FileResponse("./main.py")

# 当响应类型是JSON时，可以自定义响应格式，其实就是自己建一个类，然后定义了里面有什么属性
class News(BaseModel):
    id:int
    title: str
    content: str

@app.get("/news/{id}",response_model=News)
async def get_news(id:int):
    return {
        "id":id,
        "title":f"这是我的第{id}本书",
        "content":"这是一本好书"
    }

# 异常处理：4xx客户端错误，5xx服务端错误
# 可以使用fastapi.HTTPException来中断正常处理流程，并返回标准错误响应
from fastapi import HTTPException
@app.get("/id_news/{id}")
async def get_news(id:int):
    id_list = [1,2,3,4,5,6,7,8,9]
    if id not in id_list:
        raise HTTPException(status_code=404,detail="当前id不存在")
    return {"id":id}









