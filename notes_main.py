from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_community.document_loaders import TextLoader
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

data = TextLoader("document_loaders/notes.txt")
docs = data.load()

templete = ChatPromptTemplate.from_messages(
    [("system","you are a AI that samarizes text"), 
     ("human","{data}")]
)

model = init_chat_model("openai/gpt-oss-120b",  model_provider="groq")

prompt = templete.format_messages(data = docs[0].page_content)

result = model.invoke(prompt)

print(result.content)