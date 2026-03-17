# import os
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
# from langchain_community.vectorstores import Chroma
# from langchain_core.prompts import PromptTemplate
# from langchain_classic.chains import ConversationalRetrievalChain
# from langchain_classic.memory import ConversationBufferMemory

# # --- Constants ---
# # hum yahan apne vector database (jahan data save hoga) ka folder banayenge
# VECTOR_DB_PATH = "./data/vector_stores/shivam_db"

# def initialize_chat_memory():
#     """
#     Ye function hamare chatbot ki yaad-daasht (memory) banata hai.
#     Pichli baatein yaad rakhne ke liye ye zaroori hai.
#     """
#     memory = ConversationBufferMemory(
#         memory_key="chat_history",
#         return_messages=True,
#         output_key="answer"
#     )
#     return memory

# def process_uploaded_pdf(file_path):
#     """
#     Ye function 3 kaam karta hai:
#     1. PDF ko load karta hai
#     2. Uske chhote-chhote tukde (chunks) karta hai
#     3. Unhe Vector Database me save karta hai jisse hum baad me search kar sakein
#     """
#     # 1. Load the PDF
#     # PyPDFLoader library hamaari PDF file ko padh kar text nikalti hai
#     loader = PyPDFLoader(file_path)
#     pages = loader.load()

#     # 2. Split the Text (Tukde karna)
#     # Text ko direct AI ko nahi de sakte, isliye chhote pieces me todna padta hai
#     text_splitter = RecursiveCharacterTextSplitter(
#         chunk_size=1000,   # Ek piece me max 1000 letters
#         chunk_overlap=200  # 200 letters repeat karenge taaki context na toote
#     )
#     text_chunks = text_splitter.split_documents(pages)

#     # 3. Create Embeddings & Save to Vector Database
#     # Hum Google ki free Gemini Embeddings use karenge 
#     # Embeddings ka matlab text ko numbers (vectors) me convert karna
#     embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")
    
#     # Chroma hamara Vector Database hai. Ye embeddings ko save karta hai.
#     vector_store = Chroma.from_documents(
#         documents=text_chunks, 
#         embedding=embeddings,
#         persist_directory=VECTOR_DB_PATH
#     )
    
#     return vector_store

# def get_gemini_chatbot_chain(vector_store, memory):
#     """
#     Ye function hamare system ka 'Brain' hai.
#     Ye Vector Database, Memory, aur Google Gemini AI ko aapas me connect karta hai.
#     """
#     # Google Gemini pro hamara main LLM (Aapka AI Brain) hai
#     llm = ChatGoogleGenerativeAI(
#         model="gemini-pro", 
#         temperature=0.3 # 0.3 matlab thoda precise aur kam creative
#     )

#     # Database se related information nikalne ke liye ek retriever
#     retriever = vector_store.as_retriever(search_kwargs={"k": 4}) # top 4 results lo

#     # Ye humari Conversational Chain hai (Jo chat handle karti hai)
#     chat_chain = ConversationalRetrievalChain.from_llm(
#         llm=llm,
#         retriever=retriever,
#         memory=memory,
#         return_source_documents=True
#     )

#     return chat_chain



import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import Chroma
from langchain_classic.chains import ConversationalRetrievalChain
from langchain_classic.memory import ConversationBufferMemory

# --- Configuration & API Key ---
os.environ["GOOGLE_API_KEY"] = "AIzaSyBq5L9ODgMQSRRYdNWV5EgxP_Hvg7N8IRQ"
VECTOR_DB_PATH = "./data/vector_stores/shivam_db"

def initialize_chat_memory():
    """
    Sets up the conversation memory to keep track of previous messages.
    """
    return ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="answer"
    )

def process_uploaded_pdf(file_path):
    """
    Loads a PDF, splits it into chunks, and stores it in the Chroma Vector Database.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"No file found at {file_path}")

    # 1. Load the PDF
    loader = PyPDFLoader(file_path)
    pages = loader.load()

    # 2. Split the Text into Chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,   
        chunk_overlap=200  
    )
    text_chunks = text_splitter.split_documents(pages)

    # Ensure the storage directory exists
    os.makedirs(os.path.dirname(VECTOR_DB_PATH), exist_ok=True)

    # 3. Create Embeddings & Save to Vector Database
    # Using 'gemini-embedding-001' which is supported by this API key
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    
    vector_store = Chroma.from_documents(
        documents=text_chunks, 
        embedding=embeddings,
        persist_directory=VECTOR_DB_PATH
    )
    
    return vector_store

def get_gemini_chatbot_chain(vector_store, memory):
    """
    Connects the Vector Database, Memory, and Gemini LLM into a retrieval chain.
    """
    # Initialize the Gemini Model (gemini-2.5-flash is fast and cost-effective)
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", 
        temperature=0.3 
    )

    # Set up the retriever to pull the top 4 relevant chunks
    retriever = vector_store.as_retriever(search_kwargs={"k": 4}) 

    # Create the Conversational Chain
    chat_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=retriever,
        memory=memory,
        return_source_documents=True
    )

    return chat_chain