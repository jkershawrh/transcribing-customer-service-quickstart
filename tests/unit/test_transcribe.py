"""Unit tests for transcription proxy."""
import importlib.util
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / "src" / "app.py"
spec = importlib.util.spec_from_file_location("app", SRC)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

def test_handler_exists():
    assert hasattr(mod, "Handler")

def test_inference_endpoint_env():
    assert "INFERENCE_ENDPOINT" in open(SRC).read()

def test_transcribe_headers():
    src_text = SRC.read_text()
    assert "X-Transcribe" in src_text
    assert "X-Classification" in src_text
