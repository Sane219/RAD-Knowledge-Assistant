import streamlit as st
import requests
import json
from typing import List, Dict

# Configure Streamlit page
st.set_page_config(
    page_title="RAG Knowledge Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Backend API URL
API_BASE_URL = "http://localhost:8000"

def upload_document(file) -> Dict:
    """Upload document to backend"""
    files = {"file": (file.name, file, file.type)}
    response = requests.post(f"{API_BASE_URL}/upload", files=files)
    return response.json()

def query_documents(question: str, max_docs: int = 5) -> Dict:
    """Query documents via backend API"""
    payload = {"question": question, "max_docs": max_docs}
    response = requests.post(f"{API_BASE_URL}/query", json=payload)
    return response.json()

def get_health_status() -> Dict:
    """Get backend health status"""
    try:
        response = requests.get(f"{API_BASE_URL}/health")
        return response.json()
    except:
        return {"status": "offline", "documents": 0, "chunks": 0}

def clear_documents() -> Dict:
    """Clear all documents"""
    response = requests.delete(f"{API_BASE_URL}/documents")
    return response.json()

def main():
    st.title("🤖 RAG Knowledge Assistant")
    st.markdown("Upload documents and ask questions to get AI-powered answers with source citations.")
    
    # Sidebar for document management
    with st.sidebar:
        st.header("📁 Document Management")
        
        # Health status
        health = get_health_status()
        if health["status"] == "healthy":
            st.success(f"✅ System Online")
            st.info(f"📄 Documents: {health['documents']}")
            st.info(f"📝 Chunks: {health['chunks']}")
        else:
            st.error("❌ Backend Offline")
        
        st.divider()
        
        # File upload
        st.subheader("Upload Documents")
        uploaded_files = st.file_uploader(
            "Choose files",
            type=['pdf', 'docx', 'txt'],
            accept_multiple_files=True,
            help="Upload PDF, DOCX, or TXT files"
        )
        
        if uploaded_files:
            for uploaded_file in uploaded_files:
                if st.button(f"Process {uploaded_file.name}", key=f"upload_{uploaded_file.name}"):
                    with st.spinner(f"Processing {uploaded_file.name}..."):
                        try:
                            result = upload_document(uploaded_file)
                            st.success(f"✅ {result['message']}")
                            st.info(f"Created {result['chunks_created']} chunks")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Error: {str(e)}")
        
        st.divider()
        
        # Clear documents
        if st.button("🗑️ Clear All Documents", type="secondary"):
            if st.session_state.get("confirm_clear", False):
                try:
                    result = clear_documents()
                    st.success("✅ All documents cleared")
                    st.session_state.confirm_clear = False
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
            else:
                st.session_state.confirm_clear = True
                st.warning("Click again to confirm deletion")
    
    # Main chat interface
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("💬 Ask Questions")
        
        # Initialize chat history
        if "messages" not in st.session_state:
            st.session_state.messages = []
        
        # Display chat messages
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                if message["role"] == "assistant" and "sources" in message:
                    with st.expander("📚 Sources"):
                        for source in message["sources"]:
                            st.write(f"• **{source['filename']}** (Chunk {source['chunk_number']}) - Similarity: {source['similarity_score']:.3f}")
        
        # Chat input
        if prompt := st.chat_input("Ask a question about your documents..."):
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})
            
            # Display user message
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Get AI response
            with st.chat_message("assistant"):
                with st.spinner("Searching documents and generating answer..."):
                    try:
                        response = query_documents(prompt)
                        st.markdown(response["answer"])
                        
                        # Add assistant message to chat history
                        st.session_state.messages.append({
                            "role": "assistant", 
                            "content": response["answer"],
                            "sources": response["sources"]
                        })
                        
                        # Display sources
                        if response["sources"]:
                            with st.expander("📚 Sources"):
                                for source in response["sources"]:
                                    st.write(f"• **{source['filename']}** (Chunk {source['chunk_number']}) - Similarity: {source['similarity_score']:.3f}")
                    
                    except Exception as e:
                        error_msg = f"❌ Error: {str(e)}"
                        st.error(error_msg)
                        st.session_state.messages.append({"role": "assistant", "content": error_msg})
    
    with col2:
        st.header("🔍 Retrieved Context")
        
        # Show retrieved chunks for the last query
        if st.session_state.messages and len(st.session_state.messages) > 0:
            last_message = st.session_state.messages[-1]
            if last_message["role"] == "assistant" and "sources" in last_message:
                try:
                    # Get the last query to show retrieved chunks
                    if len(st.session_state.messages) >= 2:
                        last_query = st.session_state.messages[-2]["content"]
                        response = query_documents(last_query)
                        
                        for i, chunk in enumerate(response["retrieved_chunks"][:3], 1):
                            with st.expander(f"Chunk {i}: {chunk['filename']}"):
                                st.write(f"**Similarity:** {chunk['similarity_score']:.3f}")
                                st.write(f"**Content:**")
                                st.write(chunk["content"][:500] + "..." if len(chunk["content"]) > 500 else chunk["content"])
                except:
                    st.info("No context available")
        else:
            st.info("Ask a question to see retrieved document chunks here")

if __name__ == "__main__":
    main()