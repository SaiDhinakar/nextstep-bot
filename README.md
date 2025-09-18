# NextStep Bot

NextStep Bot is a conversational Retrieval-Augmented Generation (RAG) system designed to deliver accurate, context-aware responses by combining a vector store of domain knowledge with a powerful language model. Built with Python, Flask, and Chroma, this bot helps users explore information in a seamless chat interface.

## Features

- Interactive chat UI powered by Flask
- Contextual answers using Chroma vector database
- Supports dynamic knowledge base updates
- Secure API key management via `.env` and Google Gemini API
- Easy deployment and configuration

## Directory Structure

```
├── app.py                     # Main entrypoint for setup and training utilities
├── web/                       # Flask application
│   ├── app.py                 # Flask server and endpoints
│   ├── rag_system.py          # RAG initialization and logic
│   ├── static/                # CSS and JS assets
│   ├── templates/             # HTML templates
│   └── vectordb/              # Chroma vector database files
├── bot-data/                  # Raw data and scripts for knowledge base
├── create_training_dataset.py # Script to build training dataset
├── process_data.py            # Data preprocessing utilities
├── test_rag.py                # Automated tests for RAG functionality
├── setup.py                   # Automated setup script for environment and keys
└── README.md                  # Project documentation
```

## Prerequisites

- Python 3.10 or higher
- `uv` package manager (`pip install uv`)
- Google account for Gemini API key

## Installation & Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/SaiDhinakar/nextstep-bot.git
   cd nextstep-bot
   ```
2. Run the setup script to create a virtual environment, install dependencies, and configure your Gemini API key:

   ```bash
   python setup.py
   ```

   This script will prompt you to visit:
   https://ai.google.dev/gemini-api/docs/api-key
   Generate a free API key, then paste it when prompted. The key is stored in `web/.env`.

## Running the Bot

1. Change into the web folder and start the Flask server:
   ```bash
   cd web
   uv run python app.py
   ```
2. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```
3. Chat with NextStep Bot and explore the knowledge base interactively.

## Contributing

Contributions are welcome! Please open issues or pull requests on GitHub.

---

*Created by SaiDhinakar*
