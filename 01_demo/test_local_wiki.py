import asyncio
import sys

from pathlib import Path

from dotenv import load_dotenv
from agno.media import Image, File

load_dotenv()


from agents.local_wiki import (
    local_wiki_agent,
)

async def test_01():
  await local_wiki_agent.aprint_response(
      "What is the annual leave policy of TechNova?",
      stream=True,
  )

async def test_02():
  await local_wiki_agent.aprint_response(
      "Update the annual leave policy of TechNova "
      "from 25 to 30 working days.",
      stream=True,
  )

async def test_03():
  await local_wiki_agent.aprint_response(
      "What is the annual leave policy of TechNova?",
      stream=True,
  )

async def test_04():
  await local_wiki_agent.aprint_response(
      """
      Ingest the following URL:
      https://docs.agno.com/examples/basics/overview

      Create a structured Markdown knowledge page
      at agno/overview.md.

      Include:
      - Main concepts
      - Key capabilities
      - Source URL
      """,
      stream=True,
  )   

async def test_05():
    # Test 05
  await local_wiki_agent.aprint_response(
    """
    Using only our local wiki, explain the difference
    between Agent with Memory, Agent with Storage,
    and Agent with State Management.

    Cite the local Markdown file.
    Do not search the internet.
    """,
    stream=True,
  )
      
async def test_06():
  image_path = (
    Path(__file__).parent
    / "evals"
    / "assets"
    / "sample-diagram.png"
  )

  await local_wiki_agent.aprint_response(
      input=(
          "Digest the attached diagram into a "
          "structured markdown page, "
          "then file it to the wiki under notes/."
      ),
      images=[
          Image(filepath=str(image_path))
      ],
      stream=True,
  )  

async def test_07():
  pdf_path = (
    Path(__file__).parent
    / "samples"
    / "company_policy.pdf"
  )

  await local_wiki_agent.aprint_response(
    input=(
        "Digest the attached PDF into a structured "
        "Markdown knowledge page. Preserve important "
        "facts, policies and numerical values. "
        "File it to the wiki under notes/."
    ),
    files=[
        File(filepath=str(pdf_path))
    ],
    stream=True,
  )

async def test_08():
    await local_wiki_agent.aprint_response(
        input=(
            "Generate a standalone HTML landing page for a coffee shop called "
            "'Bean There'. Produce the HTML file."
        ),
        stream=True,
    )

async def test_09():
    await local_wiki_agent.aprint_response(
        input=(
            "Retrieve the Agno Quickstart overview from our local wiki. "
            "Generate a professional standalone HTML report containing "
            "all 13 lessons, organized into a learning roadmap. "
            "Include a summary, a structured table, and the source URL. "
            "Use embedded CSS for styling. "
            "Do not modify the wiki or search the internet."
        ),
        stream=True,
    )
        
async def main(test):
  func = globals().get(f"test_{test}")
  if callable(func):
    await func()
  else:
    print(f"Test test_{test} not found.")  
  
if __name__ == "__main__":
  if len(sys.argv) > 1:
    asyncio.run(main(sys.argv[1]))
  else:
    print("Usage: uv run test_local_wiki.py <test number (e.g 07)>")