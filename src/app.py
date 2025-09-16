import streamlit as st
from pathlib import Path
from .config import config
from .embeddings import EmbeddingGenerator
from .log_processor import LogProcessor
from .ollama_chat import OllamaChat

# Initialize components
embedder = EmbeddingGenerator()
log_processor = LogProcessor()
chat = OllamaChat()

# Set page config
st.set_page_config(
    page_title=config["ui_config"]["page_title"],
    layout="wide"
)

def main():
    st.title(config["ui_config"]["page_title"])

    # Initialize session state
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Sidebar for log file selection
    st.sidebar.header("Log Files")
    log_files = list(Path(config["log_config"]["log_directory"]).glob("*.log"))
    selected_file = st.sidebar.selectbox(
        "Select Log File",
        options=log_files,
        format_func=lambda x: x.name
    )

    # Process logs and generate embeddings if needed
    if selected_file:
        logs = log_processor.read_logs(selected_file.name)
        chunks = log_processor.chunk_logs(logs)
        
        # Check if embeddings exist, if not generate them
        embedding_name = selected_file.stem
        try:
            stored_data = embedder.load_embeddings(embedding_name)
            embeddings = stored_data["embeddings"]
            chunks = stored_data["metadata"]["chunks"]
        except FileNotFoundError:
            texts = [chunk["text"] for chunk in chunks]
            embeddings = embedder.generate_embeddings(texts)
            embedder.save_embeddings(embeddings, {"chunks": chunks}, embedding_name)

    # Chat interface
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask about the logs..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate response
        with st.chat_message("assistant"):
            if selected_file:
                # Find relevant context
                similar_chunks = embedder.find_similar_chunks(
                    prompt,
                    embeddings,
                    [chunk["text"] for chunk in chunks]
                )
                
                # Generate response using Ollama
                response = chat.generate_response(prompt, similar_chunks)
                st.session_state.messages.append({"role": "assistant", "content": response})
                st.markdown(response)
            else:
                st.warning("Please select a log file first.")

    # Clear chat button
    if st.sidebar.button("Clear Chat"):
        st.session_state.messages = []

if __name__ == "__main__":
    main()