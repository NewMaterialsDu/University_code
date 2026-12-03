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


