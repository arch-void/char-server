from enum import Enum


class ModelFamily(Enum):
    """Supported model families."""
    GEMMA = "gemma"
    LLAMA = "llama"
    MISTRAL = "mistral"
    PHI = "phi"
    QWEN = "qwen"
    GPT = "gpt"
