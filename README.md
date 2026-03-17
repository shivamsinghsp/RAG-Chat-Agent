# RAG chatbot powered by 🔗 Langchain, OpenAI, Google Generative AI and Hugging Face 🤗

<div align="center">
  <img src="https://github.com/AlaGrine/RAG_chatabot_with_Langchain/blob/main/data/docs/RAG_architecture.png" >
  <figcaption>RAG architecture with Langchain components.</figcaption>
</div>

## Project Overview <a name="overview"></a>

Although Large Language Models (LLMs) are powerful and capable of generating creative content, they can produce outdated or incorrect information as they are trained on static data. To overcome this limitation, Retrieval Augmented Generation (RAG) systems can be used to connect the LLM to external data and obtain more reliable answers.

The aim of this project is to build a RAG chatbot in Langchain powered by [OpenAI](https://platform.openai.com/overview), [Google Generative AI](https://ai.google.dev/?hl=en) and [Hugging Face](https://huggingface.co/) **APIs**. You can upload documents in txt, pdf, CSV, or docx formats and chat with your data. Relevant documents will be retrieved and sent to the LLM along with your follow-up questions for accurate answers.

## Project Structure

```
RAG_chatabot_with_Langchain/
├── app.py                 # Entry point — run with: streamlit run app.py
├── config.py              # Constants, paths, configuration
├── document_loader.py     # Document loading & text splitting
├── embeddings.py          # Embeddings model selection
├── retriever.py           # Retriever creation (base, compression, Cohere)
├── chain.py               # Memory & ConversationalRetrievalChain
├── ui.py                  # Streamlit UI (sidebar, tabs, chat)
├── requirements.txt       # Python dependencies
├── .env.example           # Template for API keys
├── .gitignore
├── README.md
├── RAG_notebook.ipynb     # Jupyter notebook walkthrough
└── data/
    ├── docs/              # Sample docs & architecture image
    ├── tmp/               # Temp uploaded files (auto-created)
    └── vector_stores/     # Persisted Chroma vector databases
```

## Installation <a name="installation"></a>

This project requires **Python 3.10+** and the following core libraries:

`langchain`, `langchain-openai`, `langchain-google-genai`, `chromadb`, `streamlit`, `cohere`

The full list of requirements can be found in `requirements.txt`.

## Instructions <a name="instructions"></a>

To run the app locally:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/AlaGrine/RAG_chatabot_with_Langchain.git
   cd RAG_chatabot_with_Langchain
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - Windows: `.\venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **(Optional) Set up API keys via `.env`:**
   ```bash
   cp .env.example .env
   # Edit .env and add your API keys
   ```

6. **Start the app:**
   ```bash
   streamlit run app.py
   ```

7. In the sidebar, select the LLM provider (OpenAI, Google Generative AI, or HuggingFace), choose an LLM, adjust its parameters, and insert your API keys.

8. Create or load a Chroma vectorstore.

9. Chat with your documents: ask questions and get 🤖 AI answers.

## Blog post <a name="blog_post"></a>

I wrote a blog post about this project. You can find it [here](https://medium.com/@alaeddine.grine/rag-chatbot-powered-by-langchain-openai-google-generative-ai-and-hugging-face-apis-6a9b9d7d59db)