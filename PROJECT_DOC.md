# NextStep Bot - Project Overview

## Introduction

NextStep Bot is a Python-based Retrieval-Augmented Generation (RAG) chatbot that delivers accurate, context-aware responses by combining a vector store of domain knowledge with a powerful language model.

## Key Components

- **Flask App** (`web/app.py`): Web server exposing chat and utility endpoints.
- **RAG Logic** (`web/rag_system.py`): Initializes and queries the Chroma vector database.
- **Vector Store** (`web/vectordb/`): Stores document embeddings for fast similarity search.
- **Setup Script** (`setup.py`): Automates environment creation, dependency installation, and Gemini API key configuration.
- **Data Scripts** (`process_data.py`, `create_training_dataset.py`): Data preprocessing and training dataset generation.

## Features

- Interactive browser-based chat UI
- Contextual retrieval from large knowledge base
- Easy API key management with `.env` file and Google Gemini
- Pluggable data sources for knowledge expansion
- Test suite for validating RAG workflows

## Quickstart

1. **Clone & install**
   ```bash
   git clone https://github.com/SaiDhinakar/nextstep-bot.git
   cd nextstep-bot
   python setup.py   # creates .venv, installs deps, prompts for Gemini API key
   ```
2. **Run the server**
   ```bash
   cd web
   uv run python app.py
   ```
3. **Chat**
   Open `http://localhost:5000` in a browser and start a conversation.
