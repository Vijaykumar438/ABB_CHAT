from pathlib import Path
from typing import List, Dict
import re
from .config import config

class LogProcessor:
    def __init__(self):
        self.log_dir = Path(config["log_config"]["log_directory"])
        self.chunk_size = config["log_config"]["chunk_size"]
        self.overlap = config["log_config"]["overlap"]

    def read_logs(self, file_pattern: str = "*.log") -> List[str]:
        """Read all log files matching the pattern."""
        logs = []
        for log_file in self.log_dir.glob(file_pattern):
            with open(log_file, "r", encoding="utf-8") as f:
                logs.extend(f.readlines())
        return logs

    def chunk_logs(self, logs: List[str]) -> List[Dict]:
        """Split logs into overlapping chunks with metadata."""
        chunks = []
        current_chunk = ""
        chunk_metadata = {}
        
        for line in logs:
            current_chunk += line
            
            if len(current_chunk) >= self.chunk_size:
                chunks.append({
                    "text": current_chunk,
                    "metadata": {
                        "start_line": len(chunks) * (self.chunk_size - self.overlap),
                        "timestamp": self._extract_timestamp(current_chunk)
                    }
                })
                # Keep overlap for context
                current_chunk = current_chunk[-self.overlap:]
        
        # Add final chunk if not empty
        if current_chunk:
            chunks.append({
                "text": current_chunk,
                "metadata": {
                    "start_line": len(chunks) * (self.chunk_size - self.overlap),
                    "timestamp": self._extract_timestamp(current_chunk)
                }
            })
        
        return chunks

    def _extract_timestamp(self, text: str) -> str:
        """Extract timestamp from log entry if present."""
        # Adjust pattern based on your log format
        timestamp_pattern = r"\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2}"
        match = re.search(timestamp_pattern, text)
        return match.group(0) if match else ""