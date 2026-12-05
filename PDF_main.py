from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_community.document_loaders import TextLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import PyPDFLoader

load_dotenv()

data = PyPDFLoader("document_loaders/PDF_RAG.pdf")
docs = data.load()

templete = ChatPromptTemplate.from_messages(
    [("system","you are a AI that samarizes text"), 
     ("human","{data}")]
)

model = init_chat_model("openai/gpt-oss-120b",  model_provider="groq")

prompt = templete.format_messages(data = docs)

result = model.invoke(prompt)

print(result.content)