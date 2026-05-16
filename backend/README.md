
# ADK RAG Bot

A Retrieval-Augmented Generation (RAG) chatbot using Google ADK, ChromaDB, and Sentence Transformers to answer questions from uploaded PDF documents.

---

## Project Structure

```
adk-rag-bot/
│
├── .venv/                  # Python virtual environment
├── uploads/                # Folder for PDF files to be processed
│     └── Manorma-sharma.pdf
│
├── rag/                    # RAG pipeline modules
│     ├── pdf_loader.py     # Loads and extracts text from PDFs
│     ├── chunker.py        # Splits text into overlapping chunks
│     ├── embedder.py       # Generates embeddings for text chunks
│     └── retriever.py      # (Placeholder for advanced retrieval logic)
│
├── vector_db/              # Vector database interface
│     └── chroma_store.py   # Handles ChromaDB storage and search
│
├── chroma_db/              # ChromaDB persistent storage
│     └── chroma.sqlite3
│
├── main.py                 # Main application entry point
├── .env                    # Environment variables (API keys, etc.)
└── requirements.txt        # Python dependencies
```

---

## Setup Instructions

### 1. Python Environment

- Requires **Python 3.11**
- Create a virtual environment:
	```
	py -3.11 -m venv .venv
	```


- Activate the environment:
	- Windows (PowerShell):
		```powershell
		Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
		.venv\Scripts\Activate.ps1
		```
	- Windows:
		```
		.venv\Scripts\activate
		```
	- macOS/Linux:
		```
		source .venv/bin/activate
		```

### 2. Install Dependencies

```sh
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
pip install sentence-transformers
pip install google-adk
pip install google-genai
pip install chromadb
pip install pypdf
pip install python-dotenv
```

Or, if requirements.txt is populated:
```sh
pip install -r requirements.txt
```

### 3. Environment Variables

Create a `.env` file in the root directory with your Google API key:
```
GOOGLE_GENAI_USE_VERTEXAI = 0
GOOGLE_API_KEY = "YOUR_GOOGLE_API_KEY"
```

---

## Usage

1. **Add PDFs**  
	 Place your PDF files in the `uploads/` directory.

2. **Run the Application**
	 ```sh
	 python main.py
	 ```

3. **Ask Questions**  
	 When prompted, enter your question. The bot will answer using only the content from your uploaded PDFs.

---

## Example Questions

- Compare my responsibilities across Brickwork, HackerEarth, and HUMBEE.
- What technologies appear consistently across all my experiences?
- Which uploaded document discusses frontend architecture?

---

## How It Works

- **PDF Loading:** Extracts text from all PDFs in `uploads/`.
- **Chunking:** Splits text into overlapping chunks for better retrieval.
- **Embedding:** Generates vector embeddings for each chunk using Sentence Transformers.
- **Vector Storage:** Stores embeddings in ChromaDB for efficient similarity search.
- **Retrieval:** On user question, finds the most relevant chunks and builds a context.
- **Answer Generation:** Uses Google ADK LLM to answer based only on retrieved context.

---

## Extending

- Add more advanced retrieval logic in `rag/retriever.py`.
- Integrate additional LLMs or vector stores as needed.

---

## License

This project is for educational and research purposes.

---