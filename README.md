# 📚 RAG Book Assistant

A PDF-based RAG (Retrieval-Augmented Generation) application that allows users to upload books and ask questions based on their content.

## 🚀 Features

- Upload PDF books.
- Split documents into smaller chunks.
- Generate embeddings using HuggingFace.
- Store and retrieve vectors using ChromaDB.
- Retrieve relevant documents using MMR search.
- Generate context-based answers using Groq LLM.

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- HuggingFace Embeddings
- ChromaDB
- Groq LLM

## ⚙️ Installation

1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project folder:

   ```bash
   cd RAG-Projects
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file and add your Groq API key:

   ```text
   GROQ_API_KEY=your_groq_api_key
   ```

## ▶️ Run the Application

```bash
streamlit run rag_book_assistant.py
```

## 💡 How It Works

1. Upload a PDF book.
2. Create a vector database.
3. Enter a question about the book.
4. Retrieve relevant content.
5. Generate an answer using Groq.

## 👨‍💻 Author

Created as a Generative AI and RAG learning project.
