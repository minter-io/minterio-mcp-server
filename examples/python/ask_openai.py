"""Ask a question about your social media analytics — OpenAI (ChatGPT) version.

Same as ask.py, but using the OpenAI Responses API, which also supports
remote MCP servers.

Usage:
    export OPENAI_API_KEY=sk-...
    export MINTER_OAUTH_TOKEN=...          # see README "Authentication"
    python ask_openai.py "Which of my posts got the most engagement this month?"
"""

import os
import sys

from openai import OpenAI  # pip install openai

MINTER_MCP = {
    "type": "mcp",
    "server_label": "minterio",
    "server_description": "Minter.io social media analytics: Instagram, TikTok, X, Facebook, LinkedIn, Threads.",
    "server_url": "https://minter.io/mcp",
    "authorization": os.environ["MINTER_OAUTH_TOKEN"],
    "require_approval": "never",
}


def ask(question: str) -> str:
    client = OpenAI()  # uses OPENAI_API_KEY
    response = client.responses.create(
        model="gpt-5.6",
        tools=[MINTER_MCP],
        instructions=(
            "You are a social media analyst. Use the Minter.io tools to answer. "
            "Always call accounts_discovery first to see which reports exist, "
            "then field_discovery, then data_query. Dates are yyyy-mm-dd."
        ),
        input=question,
    )
    return response.output_text


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "How did my follower growth compare to last month?"
    print(ask(question))
