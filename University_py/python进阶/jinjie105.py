# 105.正则表达式入门
# 1.导包
import re
# 2.正则检验
# match是从前往后匹配，成功就返回
# 参1：正则规则  参2：要校验的字符串
# result = re.match('.it','你it')
# result = re.match('.it','\nit')
# result = re.match('\.it','.it')
# result = re.match('[abc]it','bit')
# result = re.match('[^cdv]it','ait')
# result = re.match('[^cdv]it','a it')
# result = re.match('[^cdv]it','aitfsds')
# result = re.match('[^cdv]it','ait')

# search是有一段匹配成功就行了
# result = re.search('[^cdv]it','dscdaitcsdca')
# result = re.search('^\d+hm','ghj1hm')

# result = re.match('[1-5]it','ait')
# result = re.match('a\dhm','a1hm')
# result = re.match('.*hm','sacahm')
# result = re.match('\d{3}hm','123hm')
# result = re.match('\d{1,3}hm','123hm')
# result = re.match('\d+hm','123hm')
# result = re.match('\d?hm','123hm')
# result = re.match('^\d+hm','ghj1hm')
# result = re.match('^\d+hm','12hm')



# 正则替换
# result = re.compile('正则表达式').sub(替换后的内容,要被替换的字符串)
s = '你他妈真牛逼，哈哈哈，呵呵呵，嘿嘿嘿'
# result = re.compile('哈|呵|嘿').sub('*',s)
# 新的api写法：参1=正则表达式 参2=替换后的内容 参3=要被替换的字符串
# result = re.sub('嘿|哈|呵','*',s)


# .:    的意思就是匹配任意一个字符  \n除外
# \.:   取消.的特殊含义，就是一个普通的.
# a:    代表一个普通的字母a
#[abc]: 任意一个字母
# [^abc]:除了abc以外的任意一个字母
# [3-7]:相当于[34567]
# \d:   任意数字
# \D:   任意非数字
# \s:   任意空白符，空格，TAB，[\n\t\r]
# \S:   任意非空白符
# |:    代表或者
# \w:   非特殊字符，字母，数字，汉字，_
# \W:   特殊字符，非字母，非数字，非汉字，非下划线

# 106.正则替换
# *：    数量词，至少0次，至多无限（所以.*意思就是任意多个字符）

# 107.正则表达式的编写

# 108.re模块匹配多个字符
# *:        任意，可有可无
# +:        至少一次
# ?:        要么一次，要么没有
# {m}:      匹配一个字符出现m次
# {m,}:     匹配至少m次或m次以上
# {m,n}:    匹配一个字符m到n次，包括m和n

# 109.匹配开头和结尾(search也遵守)
# ^:    表示开头
# $:    表示结尾

# 3.获取匹配结果
# if result:
#     print(result,'校验成功')
# else:
#     print("检验失败")

# 110.re模块提取分组数据
# |:    匹配左右任意一个表达式         代表或者的意思
# (ab): 将括号中的字符作为一个分组      代表分组，从左往右数，第几个左小括号（，就代表第几组
# \num: 引用分组num匹配到的字符串      代表引用第几组的内容
# 扩展：
# (?p<分组名>)         设置分组
# (?p=分组名)          使用分组
# fruits = ['apple','banana','orange','pear']
# for fruit in fruits:
#     if re.match('apple|orange',fruit):
#         print("xihuanchi:", fruit)
#     else:
#         print("buxihuanchi:", fruit)

# 111.案列
# email1 = 'abcd@163.com'
# # result = re.match('^[a-zA-Z_0-9]{4,20}@126|163|qq\.com$', email1)
# result = re.match('^[a-zA-Z_0-9]{4,20}@(126|163|qq)\.com$', email1)
# # print(result.group() if result else "邮箱不合法")
# if result:
#     print(result.group())   #默认整个字符串是第0组
#     print(result.group(0))  #获取到的是第0组，也就是一整个email1
#     print(result.group(1))  #获取到的是第一组，也就是小括号里面的
# else:
#     print("检验失败")

# 112.
# s = 'qq:1234546'
# result = re.match('^(qq):(\d{6,11})$', s)
# # 需要的时候就拿第几组就好了，非常方便
# if result:
#     print(result.group())
#     print(result.group(0))
#     print(result.group(1))
#     print(result.group(2))
# else:
#     print("不行")

# 113.
# html_s = '<html>我是一个html标签</html>'
# # 下面的\1意思就是引用前面第一组的内容去匹配
# result = re.match(r'<([a-zA-Z]{1,4})>.*</\1>',html_s)
# if result:
#     print(result.group())
#     print(result.group(1))
# else:
#     print("不成功")

html_s = '<html><body>我是一个html标签</body></html>'
result = re.match(r'<(?P<A>[a-zA-Z]{1,4})><(?P<B>[a-zA-Z]{1,5})>.*</(?P=B)></(?P=A)>',html_s)
if result:
    print(result.group())
    print('匹配成功')
else:
    print("不成功")

