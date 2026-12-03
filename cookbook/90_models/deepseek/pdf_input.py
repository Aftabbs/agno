"""
DeepSeek PDF Input
==================

Send a PDF to DeepSeek. DeepSeek only reads documents through its Files API, so the
`DeepSeek` model uploads the PDF (purpose "text_recognition") and references it by
`file_id`. The DeepSeek file id is written back to the `File`, so the second run below
reuses it instead of uploading the PDF again.

Set `file_parsing_purpose="rich_layout_recognition"` on the model to keep figures as well
as text.
"""

import asyncio

from agno.agent import Agent
from agno.media import File
from agno.models.deepseek import DeepSeek

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------

agent = Agent(model=DeepSeek(id="deepseek-v4-flash"), markdown=True)

pdf = File(url="https://agno-public.s3.amazonaws.com/recipes/ThaiRecipes.pdf")

# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # --- Sync ---
    agent.print_response("Suggest me a recipe from the attached file.", files=[pdf])

    # --- Async + Streaming (same File, so it is not uploaded again) ---
    asyncio.run(
        agent.aprint_response(
            "List three ingredients used in the recipes of the attached file.",
            files=[pdf],
            stream=True,
        )
    )
