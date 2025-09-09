# ML Task — Backend API

## Overview
This FastAPI backend supports:
- Document ingestion (.pdf and .txt)
- Chunking (fixed-size or paragraph-based)
- Embedding + semantic search via Qdrant
- Conversational RAG with Redis chat memory
- Interview booking with SQLite storage

## Setup Instructions
1. Clone the repository:
    ```bash
    git clone <repo-url>

2. Navigate to the project folder:
    cd ml_project

3. Create and activate virtual environment:
    python -m venv venv
    venv\Scripts\activate 

4. Install dependencies:
   pip install -r requirements.txt

5. Run FastAPI server:
   uvicorn app.main:app --reload

6. Test APIs at:
   http://127.0.0.1:8000/docs


## API Endpoints
/ingestion/upload/
- Upload .pdf or .txt file
- Select chunking strategy: "fixed" or "paragraph"
- Stores embeddings in Qdrant and metadata in SQLite

/rag/chat/
- Accepts user_id and message
- Retrieves relevant chunks using semantic search
- Returns context-aware response
- Stores multi-turn chat history in Redis

/rag/book/
- Accepts name, email, date, and time
- Stores booking info in SQLite

/health
- Returns backend status and version info
- Useful for monitoring or CI/CD health checks


