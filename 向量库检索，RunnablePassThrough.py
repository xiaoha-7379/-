from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_core.runnables import RunnablePassthrough
import  os
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings
a=OpenAIEmbeddings(
    api_key=os.getenv("api,ai"),
    base_url="https://cn-beijing.maas.qianwenaiapi.com/compatible-mode/v1",
    model="text-embedding-v4",
    dimensions=1024,
    check_embedding_ctx_length=False,
)
prompt=ChatPromptTemplate.from_messages([
    "system","根据我的资料告诉用户问题，{context}",
    "human","用户提问{input}",
])
c=InMemoryVectorStore(embedding=a)
retriever=c.as_retriever(search_kwargs={"k": 2, "lambda_mult": 0.25})
def format_func(a):
    if not a:
        return "1"
    b="["
    for i in a:
        b+=i.page_content
    b+="]"
    return b
model=ChatOpenAI(
    api_key=os.getenv("api,ai"),
    model="qwen3.8-flash",
    base_url="https://cn-beijing.maas.qianwenaiapi.com/compatible-mode/v1"
)
c.add_texts(["减肥要多打王者荣耀"])
d="我是天才"
chain=({"input":RunnablePassthrough(),"context":retriever | format_func} | prompt | model | StrOutputParser())
res=chain.invoke(d)
print(res)
