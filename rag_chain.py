# rag_chain.py
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
import os

# Charger les documents
loader = DirectoryLoader('data/faq/', glob="**/*.txt", loader_cls=TextLoader)
docs = loader.load()

# Découper
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
texts = text_splitter.split_documents(docs)

# Embeddings + Vector DB
embeddings = OllamaEmbeddings(model="llama3.2:3b")
db_path = "./vector_db"

if os.path.exists(db_path):
    vectorstore = Chroma(persist_directory=db_path, embedding_function=embeddings)
    vectorstore.add_documents(texts)
else:
    vectorstore = Chroma.from_documents(texts, embeddings, persist_directory=db_path)

vectorstore.persist()

# LLM
llm = Ollama(model="llama3.2:3b", temperature=0.7)

# Prompt personnalisé
prompt_template = """
Tu es un assistant client pour **GreenWear**, marque éco-responsable.
Ton ton : chaleureux, pro, positif, avec des emojis.

Contexte : {context}
Question : {question}

Réponse utile, concise et naturelle :
"""

prompt = PromptTemplate.from_template(prompt_template)

# Créer la chaîne RAG manuellement (méthode moderne)
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

rag_chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

def ask(question):
    try:
        response = rag_chain.invoke(question)
        return response
    except Exception as e:
        return "Désolé, je n'ai pas trouvé de réponse. Contacte le support humain !"