

import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Past Simple English Tutor")

@mcp.tool()
def explain_past_simple():
    """Explain Past Simple grammar in English and Urdu."""
    return {
        "structure": "Subject + Verb 2 + Object",
        "urdu": "ماضی میں مکمل ہونے والے کام کے لیے استعمال ہوتا ہے۔",
        "example": "I played cricket yesterday."
    }

@mcp.tool()
def make_sentence(subject: str, verb: str):
    """Create a Past Simple sentence."""
    return f"{subject} {verb}."

@mcp.tool()
def practice_question():
    """Give a Past Simple practice question."""
    return "Fill in the blank: She ____ to school yesterday. (go)"

if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "10000"))
    )
