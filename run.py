#!/usr/bin/env python3
"""
AI Chatbot Runner Script
Simple script to start the AI chatbot application
"""

import os
import sys
import uvicorn
from pathlib import Path

def main():
    """Main function to run the AI chatbot"""
    
    # Check if we're in the right directory
    if not Path("backend/main.py").exists():
        print("❌ Error: backend/main.py not found!")
        print("Please run this script from the project root directory.")
        sys.exit(1)
    
    # Check if .env file exists
    if not Path(".env").exists():
        print("⚠️  Warning: .env file not found!")
        print("Please create a .env file with your OpenAI API key:")
        print("OPENAI_API_KEY=your-actual-openai-api-key")
        print("\nYou can copy from config.env as a template.")
    
    print("🚀 Starting AI Chatbot...")
    print("📱 Open your browser and go to: http://localhost:8000")
    print("🛑 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Run the FastAPI application
        uvicorn.run(
            "backend.main:app",
            host="0.0.0.0",
            port=8000,
            reload=True,
            log_level="info"
        )
    except KeyboardInterrupt:
        print("\n👋 Goodbye! Chatbot stopped.")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 