# Shivam's Simple RAG Chatbot Guide 📚🤖

Hello Shivam! Ye guide mene specially tumhare liye banayi hai taaki tum is project ka ek-ek line of code samajh sako aur agar koi puche ki *"Bhai ye kaise banaya?"*, to tum confidence se aasaani se explain kar sako! 😎

---

## 1. Project Ka Matlab Kya Hai? (What is RAG?)
Project ka naam hai **RAG** (Retrieval-Augmented Generation). Iska simple matlab hai ki AI ko ek book ya PDF padhana, aur fir us ussi PDF se questions pochna.

* **R (Retrieval)** -> PDF me se sahi answer dhoondhna.
* **A (Augmented)** -> Us answer ko AI engine (Gemini) me daalna.
* **G (Generation)** -> AI ka us information ko human language me generate karna!

---

## 2. Humne Kya Use Kiya Hai?
Kyunki project "Simple and Basic" likhna tha beginner style me, humne sirf do cheeze use ki hai:
1. **Frontend:** `Streamlit` (Web page banane ke liye jisme button aur text dikhte hain)
2. **Backend Engine:** `LangChain` & `Google Gemini API` (Dimag aur logic chalani ke liye, aur free me access mil jaata hai!)

Project ke sirf 2 main files hain (Aasan rakhne ke liye):
1. `app.py` (Screen dikhane wali file)
2. `rag_backend.py` (Dimag chalane wali file)

---

## 3. Code Kaise Kaam Karta Hai? (Step-by-Step)

### Step 1: `rag_backend.py` me PDF ko Tukde karna
```python
loader = PyPDFLoader(file_path)
pages = loader.load()

text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
text_chunks = text_splitter.split_documents(pages)
```
**Explanation for Shivam:**
AI ek baar me puri 1000 pages ki book nai padh sakta. Isliye `PyPDFLoader` pehle book ko text banata hai, aur fir `RecursiveCharacterTextSplitter` us text ke chhote-chhote 1000 letters ke pieces (chunks) kar deta hai. 

### Step 2: "Embeddings" nikalna aur Vector Database me save karna
```python
embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
vector_store = Chroma.from_documents(text_chunks, embeddings, persist_directory="./data")
```
**Explanation:** 
Computers ko English/Hindi samajh nahi aati, unhe sirf numbers samajh aate hain. To `GoogleGenerativeAIEmbeddings` har sentence ko numbers me convert krta hai. Is number waali list ko hum **"Vector"** kehte hain. <br>
*Aur in vectors ko save karne ke database ko hum **Chroma DB** kehte hain!*

### Step 3: Question poochna aur chain banana
```python
llm = ChatGoogleGenerativeAI(model="gemini-pro")
retriever = vector_store.as_retriever()
chat_chain = ConversationalRetrievalChain.from_llm(llm=llm, retriever=retriever, memory=memory)
```
**Explanation:** 
`gemini-pro` hamara main Dimaag (LLM) hai. Jab user question pushtha hai, to "retriever" hamare database (Chroma) me search karta hai ki question kis tukde se milta julta hai. Wo tukda dhoondh ke LLM (Gemini) ko de deta hai aur Gemini aapko final human answer de deta hai!

### Step 4: `app.py` me web page banana
Streamlit me buttons waghera banana easy hai. Humne variables ka istemal kiya hai UI dikhane k liye (Left panel ke lie `st.sidebar` aur chat boxes ke lie `st.chat_message`). Background me jab bhi user `Submit` pe click krta hai, hum backend waale functions chala detey hai jo direct chat_history me save ho jaate.

---

## 4. How to Run? (Chalayenge Kaise?)
1. CMD kholo apne environment me (`.\venv\Scripts\activate`).
2. Type command: `streamlit run app.py`
3. Left me API key dalo (AI key internet se Google Gemini wali), PDF select karo.
4. Start Chatting! 🎉

Agar koi aur sawal puche toh yahi points batana! Happy coding Shivam! ✨
