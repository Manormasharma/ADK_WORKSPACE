import os
import asyncio
from dotenv import load_dotenv
from rag.pdf_loader import load_pdf
from rag.chunker import chunk_text
from rag.embedder import create_embedding
from vector_db.chroma_store import collection
from agents.rag_agent import RagAgent

# -----------------------------
# LOAD ENV VARIABLES
# -----------------------------

load_dotenv()

# -----------------------------
# LOAD ALL PDFs
# -----------------------------

all_chunks = []

upload_folder = "uploads"

for file_name in os.listdir(upload_folder):

    if file_name.endswith(".pdf"):

        file_path = os.path.join(
            upload_folder,
            file_name
        )

        print(f"Loading PDF: {file_name}")

        # Skip empty files
        if os.path.getsize(file_path) == 0:

            print(f"Skipping empty PDF: {file_name}")

            continue

        try:

            text = load_pdf(file_path)

        except Exception as e:

            print(f"Error loading {file_name}: {e}")

            continue

        chunks = chunk_text(text)

        for chunk in chunks:

            all_chunks.append({
                "text": chunk,
                "source": file_name
            })
            
print(f"Total Chunks Created: {len(all_chunks)}")

# -----------------------------
# CREATE EMBEDDINGS ONLY ONCE
# -----------------------------

if collection.count() == 0:

    print("Creating embeddings...")

    for index, chunk_data in enumerate(all_chunks):

        embedding = create_embedding(
            chunk_data["text"]
        )

        collection.add(
            ids=[str(index)],
            documents=[chunk_data["text"]],
            embeddings=[embedding],
            metadatas=[
                {
                    "source": chunk_data["source"]
                }
            ]
        )

    print("Embeddings Stored Successfully")

else:

    print("Using Existing ChromaDB")

# -----------------------------
# USER QUESTION
# -----------------------------

question = input("\nEnter your question: ")

# -----------------------------
# CREATE QUERY EMBEDDING
# -----------------------------

query_embedding = create_embedding(question)

# -----------------------------
# SEARCH CHROMADB
# -----------------------------

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=8
)

retrieved_docs = results["documents"][0]
retrieved_metadata = results["metadatas"][0]

# -----------------------------
# BUILD CONTEXT
# -----------------------------

context = ""

for i in range(len(retrieved_docs)):

    context += f"Source: {retrieved_metadata[i]['source']}\n"
    context += retrieved_docs[i]
    context += "\n\n"

# -----------------------------
# FINAL PROMPT
# -----------------------------

prompt = f"""
Answer ONLY from the provided context.

If answer is not available, say:
'Information not found.'

Context:
{context}

Question:
{question}
"""

# -----------------------------
# RUN AGENT (using agents/rag_agent.py)
# -----------------------------

async def run_agent():
    rag_agent = RagAgent()
    await rag_agent.answer(prompt)

# -----------------------------
# START APPLICATION
# -----------------------------

asyncio.run(run_agent())