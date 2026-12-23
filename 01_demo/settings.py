
"""
Settings
========

Shared runtime objects. Keep model ids in one place.
"""

from pathlib import Path

from agno.models.google import Gemini
from agno.models.openai import OpenAIResponses
from agno.tools.file import FileGenerationTools


def default_model() -> OpenAIResponses:
    """Top-level agent model."""
    return OpenAIResponses(id="gpt-6-luna")


def sub_agent_model() -> OpenAIResponses:
    """Model for the context-provider sub-agents."""
    return OpenAIResponses(id="gpt-6-luna")


def judge_model() -> OpenAIResponses:
    """Model for the eval LLM judge."""
    return OpenAIResponses(id="gpt-6-luna")


def gemini_flash() -> Gemini:
    """Alternative model for heavier multimodal processing."""
    return Gemini(id="gemini-3.5-flash")


# Where generated HTML pages are saved.
# /Volumes/DockerSSD/Learn/AI/agno/advanced/01_demo/data/generated
_GENERATED_DIR = Path(__file__).parent / "data" / "generated"


def html_tools() -> FileGenerationTools:
    """HTML-only file generation, shared by the wiki agents."""
    return FileGenerationTools(
        enable_json_generation=False,
        enable_csv_generation=False,
        enable_pdf_generation=False,
        enable_docx_generation=False,
        enable_txt_generation=False,
        enable_html_generation=True,
        output_directory=str(_GENERATED_DIR),
    )