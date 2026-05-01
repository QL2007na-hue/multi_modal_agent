from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA

# 模拟知识库
knowledge_texts = [
    "退货流程：请在30天内提供订单号和退货原因。",
    "账户密码重置：点击‘忘记密码’，按照邮件指示操作。",
    "发票申请：可在订单页面选择‘申请发票’。"
]

embeddings = OpenAIEmbeddings()
vectorstore = FAISS.from_texts(knowledge_texts, embeddings)
retriever = vectorstore.as_retriever()

qa_chain = RetrievalQA.from_chain_type(
    llm=ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0),
    retriever=retriever
)

def generate_answer(text):
    return qa_chain.run(text)