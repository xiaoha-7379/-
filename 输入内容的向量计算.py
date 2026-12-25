import os
from math import sqrt
from openai import OpenAI
a=OpenAI(
    api_key=os.getenv("api,ai"),
    base_url="https://cn-beijing.maas.qianwenaiapi.com/compatible-mode/v1"
)
def aaa(a,b):
    p=0
    for i,j in zip(a,b):
        p+=i*j
    return p
def bbb(a):
    p=0
    for i in a:
        p+=i*i
    return sqrt(p)
def ccc(a,b):
    d=aaa(a,b)/(bbb(a)+bbb(b))
    return d
def ddd(text):
    b=a.embeddings.create(
        model="text-embedding-v4",
        input=text,
    )
    return [d.embedding for d in b.data]
b=a.responses.create(
    model="qwen3.8-flash",
    input="你好"
)
v=ddd(["猫猫","狗狗","窝窝头"])
print(v)
print(ccc(v[0],v[1]))
print(b.output_text)
