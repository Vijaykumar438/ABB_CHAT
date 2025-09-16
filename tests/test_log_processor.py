from pathlib import Path
import pytest
from src.log_processor import LogProcessor
from src.config import config

@pytest.fixture
def log_processor():
    return LogProcessor()

@pytest.fixture
def sample_logs():
    return [
        "2023-09-16 10:00:00 INFO: System started\n",
        "2023-09-16 10:00:01 DEBUG: Initializing components\n",
        "2023-09-16 10:00:02 INFO: All components initialized\n"
    ]

def test_chunk_logs(log_processor, sample_logs):
    chunks = log_processor.chunk_logs(sample_logs)
    assert len(chunks) > 0
    assert "text" in chunks[0]
    assert "metadata" in chunks[0]
    assert "timestamp" in chunks[0]["metadata"]

def test_extract_timestamp(log_processor):
    log_line = "2023-09-16 10:00:00 INFO: System started"
    timestamp = log_processor._extract_timestamp(log_line)
    assert timestamp == "2023-09-16 10:00:00"