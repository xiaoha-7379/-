import hashlib
import os
import data as config
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import  datetime,timedelta
def check_md5 (a):
    if not os.path.exists(config.data_1):
        open(config.data_1,"w",encoding="utf-8").close()
        return False
    else:
        for i in open(config.data_1,"r",encoding="utf-8").read().split():
            if i == a:
                return True
    return False
def save_md5(a):
    with open(config.data_1,"a",encoding="utf-8") as f:
        f.write(a + "\n")
def get_string_md5(a,encoding="utf-8"):
    aa=a.encode(encoding=encoding)
    md5 = hashlib.md5()
    md5.update(aa)
    md5 = md5.hexdigest()
    return md5
class Knowledge(object):
    def __init__(self):
        os.makedirs(config.name2,exist_ok=True)
        self.a=Chroma(
            collection_name=config.name1,
            embedding_function=DashScopeEmbeddings(model="text-embedding-v4",dashscope_api_key=os.getenv("api,ai")),
            persist_directory=config.name2,
        )
        self.split=RecursiveCharacterTextSplitter(
            chunk_size=config.name3,
            chunk_overlap=config.name4,
            separators=config.name5,
        )
    def upload_by_str(self,data,filename):
        text1=get_string_md5(data,encoding="utf-8")
        if check_md5(text1):
            return "已存在"
        if len(data) > config.name6:
            knowledge=self.split.split_text(data)
        else:
            knowledge=[data]
        metadatas={
            "time":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "source":filename,
        }
        self.a.add_texts(
            texts=knowledge,
            metadatas=[metadatas for i in range(len(knowledge))],
        )
        save_md5(text1)
        return "成功"
if __name__=="__main__":
    data2=["zsq","zzb"]
    for i in data2:
        xiaoha=Knowledge()
        r=xiaoha.upload_by_str(i,"xiaoha11")
        print(r)
    