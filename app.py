import streamlit as st
import os

from rag_backend import initialize_chat_memory, process_uploaded_pdf, get_gemini_chatbot_chain

# --- 1. SET UP THE PAGE CONFIGURE ---
# Sabse pehle hum page ka title aur icon set karenge
st.set_page_config(page_title="Shivam's Chatbot", page_icon="🤖")
st.title("🤖 ChatPDF - Built by Shivam")

# --- 2. INITIALIZATION (Pehli Baar Run Hone Par) ---
# Jab tak memory ya chain create na ho jaaye tab tak aage mat badho
if "memory" not in st.session_state:
    st.session_state.memory = initialize_chat_memory()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [] 

# Default greeting message (Jab koi naya aata hai)
if len(st.session_state.chat_history) == 0:
    st.session_state.chat_history.append(
        {"role": "assistant", "content": "Hi I am Shivam's Chatbot! Please upload a PDF file on the left side and add your Gemini API Key."}
    )

# --- 3. SIDEBAR (Left Panel) ---
with st.sidebar:
    st.subheader("⚙️ Settings")
    st.write("---")
    
    # User se API key maangna
    # Yaha par "password" type use kar rahe hain taaki dusro ko stars (***) dikhe
    google_api_key = st.text_input("Enter Google Gemini API Key", type="password")
    
    st.write("---")
    st.subheader("📄 Upload Your Document")
    
    # PDF file upload karne ka button
    uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

    # Process Button (Jo file ko database me bhejta hai)
    if st.button("Submit & Start"):
        if google_api_key == "":
            st.error("Dost, please API Key daalo pehle! 🔑")
        elif uploaded_file is None:
            st.error("Bhai, PDF file to upload karo! 📄")
        else:
            with st.spinner("Processing your PDF... Please wait... ⏳"):
                # Environment me API key set karna (taaki Gemini use kar sakein)
                os.environ["GOOGLE_API_KEY"] = google_api_key
                
                # File ko temporary (kuch der ke liye) save karenge "data/tmp/" folder me
                tmp_dir = "./data/tmp"
                os.makedirs(tmp_dir, exist_ok=True)
                file_path = os.path.join(tmp_dir, uploaded_file.name)
                
                with open(file_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                # Step 1: PDF se Data lo aur Database(Chroma Vectorstore) me bhejo
                vector_store = process_uploaded_pdf(file_path)
                
                # Step 2: Database se chatbot chain create karo (Connection banao)
                st.session_state.chain = get_gemini_chatbot_chain(vector_store, st.session_state.memory)
                
                st.success("✅ Badiya! PDF Analyze ho chuki hai. Ab aap apne questions pooch sakte hain!")


# --- 4. MAIN CHAT INTERFACE ---

# Jo bhi previous messages (chat history) save the, unhe screen par print karo
for message in st.session_state.chat_history:
    # "st.chat_message" function message baakson me text dikahta hai
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User ka input lene ke liye chat_input()
user_question = st.chat_input("Ask a question from your PDF...")

if user_question:
    # Sabse pehle user ka message screen par dikhao
    with st.chat_message("user"):
        st.markdown(user_question)
    
    # User message ko hamari session chat memory list me bhi store karo
    st.session_state.chat_history.append({"role": "user", "content": user_question})

    # Ab dekhte hain backend(chain) ready hai ya nahi
    if "chain" in st.session_state:
        with st.chat_message("assistant"):
            with st.spinner("Shivam's chatbot dimaag laga raha hai... 🤔"):
                # LLM (Gemini) se answer nikalte hain. invoke() function se.
                response = st.session_state.chain.invoke({"question": user_question})
                
                # AI ka final Answer
                answer = response["answer"]
                
                st.markdown(answer)
                
                # Answer ko history me store kar lo
                st.session_state.chat_history.append({"role": "assistant", "content": answer})
    else:
        st.error("Please upload the PDF and provide API key first from left side menu!")
