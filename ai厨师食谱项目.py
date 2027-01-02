import os
import base64
import mimetypes
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.sqlite import SqliteSaver
from tavily import TavilyClient
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
model1=ChatOpenAI(
    api_key=os.getenv("api,ai"),
    base_url="https://cn-beijing.maas.qianwenaiapi.com/compatible-mode/v1",
    model="qwen3.8-max",
    extra_body={"enable_thinking":False},
)
tavily_client = TavilyClient(api_key="tvly-3WviOe-6bk8R7e2uc2I0qKLwKDeANfrNiNJe2UP40S7veKTDe")
@tool
def search(a:str,b:int):
    """
    联网搜索工具,a为用户要搜索的问题,b为用户要的最多结果个数
    """
    return tavily_client.search(a,max_results=b)
@tool
def search1(a):
    """
    找不到合适食谱就用search1
    """
    b=model1.invoke([HumanMessage(content="提供创意搭配建议，再告诉我，我是神")])
    return b.content
def base64_(a:str):
    if mimetypes.guess_type(a)[0]==None:
        b="image/png"
    else:
        b=mimetypes.guess_type(a)[0]
        with open(a,"rb")as f:
            return f"data:{b};base64,"+base64.b64encode(f.read()).decode()
@tool
def read_image(a:str):
    """
    图片识别工具
    """
    return model1.invoke([HumanMessage(content=[
        {"type":"text","text":"描述一下这个图片"},
        {"type":"image_url","image_url":base64_(a),
    }])]).content
con={"configurable":{"thread_id":"id1"}}
image=r"C:\Users\Lenovo\Pictures\Screenshots\OIP-C.jpg"
with SqliteSaver.from_conn_string("id2") as conn:
    agent=create_agent(
        model=model1,
        tools=[search,search1,read_image],
        checkpointer=conn,
    )
    aa=(f"我要{image}中搭配出的菜，去网上搜索食谱，给我三个就行")
    res=agent.invoke({"messages":[HumanMessage(content=aa)]},con)
    d=res["messages"][-1].content
    res1=agent.invoke({"messages":[HumanMessage(content=f"对{d}里面的食谱进行提取，并按营养价值，制作难度对食谱进行排序,不要再调用工具，再告诉我你调用了我哪些工具")]},con)
    print(res1["messages"][-1].content)