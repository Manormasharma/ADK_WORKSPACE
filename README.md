# ADK-Workspace

This repository contains a modular project for building Retrieval-Augmented Generation (RAG) bots, with backend, frontend, and agent-based components.

## Directory Overview

- **adk-rag-bot/**: Core RAG bot implementation, including agents, retrieval logic, and vector database integration.
	- `main.py`: Entry point for the RAG bot.
	- `agents/`: Agent logic (e.g., `rag_agent.py`).
	- `rag/`: Utilities for chunking, embedding, PDF loading, and retrieval.
	- `vector_db/`: ChromaDB integration for vector storage.
	- `uploads/`: Uploaded files.
	- `chroma_db/`: Local ChromaDB storage files.

- **backend/**: Backend API and services.
	- `api.py`: Main API server.
	- `rag/`, `vector_db/`, `uploads/`, `chroma_db/`: Backend utilities and storage.

- **frontend/**: Next.js/React-based frontend for user interaction.
	- `app/`: Main application code and pages.
	- `public/`: Static assets.
	- `package.json`: Frontend dependencies.

- **my_first_agent/**: Example or template agent implementation.
	- `agent.py`: Custom agent logic.

## Getting Started

1. **Backend**: Go to `backend/`, set up Python environment, and run the API server.
2. **Frontend**: Go to `frontend/`, run `npm install`, then `npm run dev`.
3. **RAG Bot**: Use `adk-rag-bot/` for core RAG logic and experimentation.

## Requirements
- Python (backend, RAG bot)
- Node.js & npm (frontend)

## Notes
- See subdirectory README.md files for more details.
- ChromaDB is used for vector storage.
- Modular structure for easy extension and experimentation.
