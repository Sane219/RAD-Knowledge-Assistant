#!/usr/bin/env python3
"""
Startup script for RAG Knowledge Assistant
Runs the unified Streamlit application
"""

import subprocess
import sys
import os

def main():
    """Start the RAG Knowledge Assistant"""
    print("🤖 RAG Knowledge Assistant with OpenRouter")
    print("=" * 60)
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("⚠️  Warning: .env file not found.")
        print("📝 To use AI features:")
        print("1. Copy .env.example to .env")
        print("2. Add your OpenRouter API key")
        print("3. Get your key from https://openrouter.ai/")
        print()
    
    print("🚀 Starting RAG Knowledge Assistant...")
    print("🌐 Application will be available at: http://localhost:8501")
    print()
    
    try:
        # Start the unified Streamlit app
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            "streamlit_app.py",
            "--server.port", "8501"
        ])
    except KeyboardInterrupt:
        print("\n👋 Shutting down RAG Knowledge Assistant...")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        print("💡 Try running: streamlit run streamlit_app.py")
        sys.exit(1)

if __name__ == "__main__":
    main()