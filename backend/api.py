import os

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from rag.pdf_loader import load_pdf
from rag.chunker import chunk_text
from rag.embedder import create_embedding

from vector_db.chroma_store import collection

from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

from google.genai.types import Content, Part


load_dotenv()

# -----------------------------
# CREATE FASTAPI APP
# -----------------------------

app = FastAPI()

# -----------------------------
# ENABLE CORS
# -----------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# CREATE UPLOAD FOLDER
# -----------------------------

os.makedirs("uploads", exist_ok=True)

# -----------------------------
# CREATE ADK AGENT
# -----------------------------

agent = LlmAgent(
    name="RAGBot",
    model="gemini-flash-latest",
    instruction="""
    You are a resume analysis assistant.

    Carefully analyze ALL provided context before answering.

    If information exists across multiple chunks,
    combine the information intelligently.

    Do not give partial company names.

    Answer clearly and completely.

    If information is missing, say:
    'Information not found.'
    """
)

# -----------------------------
# SESSION SERVICE
# -----------------------------

session_service = InMemorySessionService()

runner = Runner(
    agent=agent,
    app_name="rag_app",
    session_service=session_service
)

# -----------------------------
# ROOT API
# -----------------------------

@app.get("/")

async def home():

    return {
        "message": "RAG Chatbot Backend Running"
    }

# -----------------------------
# UPLOAD PDF API
# -----------------------------

@app.post("/upload")

async def upload_pdf(
    file: UploadFile = File(...)
):

    # -----------------------------
    # SAVE FILE
    # -----------------------------

    file_path = os.path.join(
        "uploads",
        file.filename
    )

    with open(file_path, "wb") as f:

        content = await file.read()

        f.write(content)

    # -----------------------------
    # LOAD PDF
    # -----------------------------

    text = load_pdf(file_path)

    # -----------------------------
    # CREATE CHUNKS
    # -----------------------------

    chunks = chunk_text(text)

    # -----------------------------
    # STORE EMBEDDINGS
    # -----------------------------

    current_count = collection.count()

    for index, chunk in enumerate(chunks):

        embedding = create_embedding(chunk)

        collection.add(
            ids=[str(current_count + index)],
            documents=[chunk],
            embeddings=[embedding],
            metadatas=[
                {
                    "source": file.filename
                }
            ]
        )

    return {
        "message": f"{file.filename} uploaded successfully",
        "chunks_created": len(chunks)
    }
# -----------------------------
# ASK QUESTION API
# -----------------------------

class QuestionRequest(BaseModel):

    question: str


@app.post("/ask")

async def ask_question(data: QuestionRequest):

    question = data.question

    # -----------------------------
    # CREATE QUERY EMBEDDING
    # -----------------------------

    query_embedding = create_embedding(question)

    # -----------------------------
    # SEARCH CHROMADB
    # -----------------------------

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=15
    )

    retrieved_docs = results["documents"][0]

    retrieved_metadata = results["metadatas"][0]

    # -----------------------------
    # BUILD CONTEXT
    # -----------------------------

    context = ""

    for i in range(len(retrieved_docs)):

        source = "Unknown Source"

        if retrieved_metadata[i] is not None:

            source = retrieved_metadata[i].get(
                "source",
                "Unknown Source"
            )

        context += f"Source: {source}\n"

        context += retrieved_docs[i]

        context += "\n\n"

    # -----------------------------
    # FINAL PROMPT
    # -----------------------------
    print(context)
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
    # CREATE SESSION
    # -----------------------------

    session = await session_service.create_session(
        app_name="rag_app",
        user_id="manorma"
    )

    # -----------------------------
    # CREATE MESSAGE
    # -----------------------------

    message = Content(
        role="user",
        parts=[Part(text=prompt)]
    )

    # -----------------------------
    # RUN AGENT
    # -----------------------------

    events = runner.run_async(
        user_id="manorma",
        session_id=session.id,
        new_message=message
    )

    final_answer = ""

    async for event in events:

        if event.content and event.content.parts:

            for part in event.content.parts:

                if hasattr(part, "text") and part.text:

                    final_answer += part.text

    # -----------------------------
    # RETURN RESPONSE
    # -----------------------------

    return {
        "question": question,
        "answer": final_answer
    }