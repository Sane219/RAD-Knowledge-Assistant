# RAG Knowledge Assistant

A Python-based Retrieval-Augmented Generation (RAG) system that answers user queries using private document collections while minimizing hallucinations.

## Features

- **Document Upload & Indexing**: Support for PDF, DOCX, TXT files
- **Semantic Search**: Vector-based similarity search using FAISS
- **Grounded Answers**: LLM responses with source citations
- **Hallucination Mitigation**: Strict grounding in retrieved documents
- **Interactive UI**: Streamlit-based chat interface
- **Docker Ready**: Containerized deployment

## Quick Start

1. **Clone and Setup**
   ```bash
   git clone <repository-url>
   cd rag-knowledge-assistant
   pip install -r requirements.txt
   ```

2. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key:
   # OPENAI_API_KEY=your_api_key_here
   ```

3. **Run the Application**
   ```bash
   # Option 1: Use the startup script (recommended)
   python start.py

   # Option 2: Start services manually
   # Terminal 1 - Backend:
   python -m uvicorn app.main:app --reload --port 8000
   # Terminal 2 - Frontend:
   streamlit run frontend/app.py
   ```

4. **Access the Application**
   - Frontend: http://localhost:8501
   - Backend API: http://localhost:8000/docs (Swagger UI)

## Docker Deployment

```bash
docker build -t rag-assistant .
docker run -p 8501:8501 -p 8000:8000 --env-file .env rag-assistant
```

## Architecture

- **Frontend**: Streamlit for interactive UI
- **Backend**: FastAPI for document processing and retrieval
- **Embeddings**: SentenceTransformers for vector generation
- **Vector DB**: FAISS for local similarity search
- **LLM**: OpenAI GPT for answer generation

## Usage

1. Upload documents (PDF, DOCX, TXT) via the web interface
2. Ask questions in the chat interface
3. Receive grounded answers with source citations
4. View retrieved document chunks for transparency

## Configuration

Edit `config/settings.py` to customize:
- Chunk size and overlap
- Number of retrieved documents
- LLM model selection
- Vector database settings
## Te
sting the System

1. **Upload Sample Documents**
   - Use the provided sample documents in `sample_documents/`
   - Or upload your own PDF, DOCX, or TXT files

2. **Ask Questions**
   - "What is RAG and how does it work?"
   - "What are Python best practices for error handling?"
   - "How should I organize my Python code?"

3. **Verify Grounded Responses**
   - Check that answers include source citations
   - Review retrieved document chunks
   - Test with questions not covered in documents

## API Endpoints

- `POST /upload` - Upload and process documents
- `POST /query` - Query documents and get AI answers
- `GET /health` - Check system status
- `DELETE /documents` - Clear all documents

## Customization

### Modify Chunk Settings
Edit `config/settings.py`:
```python
CHUNK_SIZE = 500  # Tokens per chunk
CHUNK_OVERLAP = 50  # Overlap between chunks
```

### Change LLM Model
```python
LLM_MODEL = "gpt-4"  # or "gpt-3.5-turbo"
```

### Adjust Retrieval
```python
MAX_RETRIEVED_DOCS = 5  # Number of chunks to retrieve
```

## Troubleshooting

### Common Issues

1. **"Backend Offline" in UI**
   - Ensure FastAPI backend is running on port 8000
   - Check console for error messages

2. **OpenAI API Errors**
   - Verify your API key in `.env` file
   - Check API quota and billing

3. **Document Upload Fails**
   - Ensure file format is PDF, DOCX, or TXT
   - Check file size (large files may timeout)

4. **Poor Answer Quality**
   - Try uploading more relevant documents
   - Adjust chunk size for your document type
   - Increase number of retrieved documents

### Performance Tips

- Use smaller chunk sizes for technical documents
- Increase chunk overlap for better context
- Upload documents with clear structure and headings
- Test with different question phrasings

## Production Deployment

For production use:

1. **Security**
   - Use environment variables for all secrets
   - Implement authentication and authorization
   - Add rate limiting and input validation

2. **Scalability**
   - Consider using Pinecone or Weaviate for vector storage
   - Implement document caching
   - Use load balancing for multiple instances

3. **Monitoring**
   - Add logging and metrics
   - Monitor API response times
   - Track document processing success rates