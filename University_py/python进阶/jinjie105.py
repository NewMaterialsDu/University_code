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
# result = re.match('[1-5]it','ait')

# 正则替换
# result = re.compile('正则表达式').sub(替换后的内容,要被替换的字符串)
s = '你他妈真牛逼，哈哈哈，呵呵呵，嘿嘿嘿'
# result = re.compile('哈|呵|嘿').sub('*',s)
# 新的api写法：参1=正则表达式 参2=替换后的内容 参3=要被替换的字符串
result = re.sub('嘿|哈|呵','*',s)


# 3.获取匹配结果
if result:
    print(result)
else:
    print("检验失败")
# .:    的意思就是匹配任意一个字符  \n除外
# \.:   取消.的特殊含义，就是一个普通的.
# a:    代表一个普通的字母a
#[abc]: 任意一个字母
# [^abc]:除了abc以外的任意一个字母
# [3-7]:相当于[34567]
# \d:   任意数字
# \D:   任意非数字
# \s:   任意空白符，空格，TAB
# \S:   任意非空白符
# |:    代表或者
# \w:   非特殊字符，字母，数字，汉字，_
# \W:   特殊字符，非字母，非数字，非汉字，非下划线

# 106.正则替换
# *：    数量词，至少0次，至多无限（所以.*意思就是任意多个字符）

# 107.正则表达式的编写


















