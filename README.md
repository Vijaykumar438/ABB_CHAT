# Log Analysis Chatbot

A chatbot that analyzes log files using embeddings and Ollama, with a Streamlit interface.

## Features

- Log file analysis using embeddings
- Context-aware responses using Ollama
- Interactive Streamlit web interface
- Efficient log processing and storage

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure the application in `config/config.yaml`

3. Run the Streamlit interface:
```bash
streamlit run src/app.py
```

## Project Structure

- `src/` - Source code
  - `app.py` - Streamlit application
  - `embeddings.py` - Embedding generation
  - `log_processor.py` - Log file processing
  - `ollama_chat.py` - Ollama integration
- `data/` - Log files and generated embeddings
- `config/` - Configuration files
- `tests/` - Unit tests