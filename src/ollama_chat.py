import requests
from typing import Dict, List
from .config import config

class OllamaChat:
    def __init__(self):
        self.base_url = config["model_config"]["ollama_url"]
        self.model = config["model_config"]["ollama_model"]

    def generate_response(self, query: str, context: List[str]) -> str:
        """Generate a response using Ollama with relevant context."""
        # Prepare context and query
        prompt = f"""Context from logs:
{' '.join(context)}

User question: {query}

Please provide a relevant answer based on the log context above. Only include information that is directly supported by the provided context."""

        # Call Ollama API
        response = requests.post(
            f"{self.base_url}/api/generate",
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False
            }
        )
        
        if response.status_code == 200:
            return response.json()["response"]
        else:
            return f"Error: Unable to generate response. Status code: {response.status_code}"

    def validate_connection(self) -> bool:
        """Check if Ollama is running and the model is available."""
        try:
            response = requests.get(f"{self.base_url}/api/tags")
            if response.status_code == 200:
                models = response.json()
                return self.model in [model["name"] for model in models["models"]]
            return False
        except requests.exceptions.RequestException:
            return False