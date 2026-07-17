"""Ask a question about your social media analytics from the command line.

Usage:
    export ANTHROPIC_API_KEY=sk-ant-...
    export MINTER_OAUTH_TOKEN=...          # see README "Authentication"
    python ask.py "Which of my posts got the most engagement this month?"
"""

import os
import sys

import anthropic  # pip install anthropic

MINTER_MCP = {
    "type": "url",
    "url": "https://minter.io/mcp",
    "name": "minterio",
    "authorization_token": os.environ["MINTER_OAUTH_TOKEN"],
}


def ask(question: str) -> str:
    client = anthropic.Anthropic()  # uses ANTHROPIC_API_KEY
    response = client.beta.messages.create(
        model="claude-sonnet-5",
        max_tokens=2000,
        mcp_servers=[MINTER_MCP],
        tools=[{"type": "mcp_toolset", "mcp_server_name": "minterio"}],
        betas=["mcp-client-2025-11-20"],
        system=(
            "You are a social media analyst. Use the Minter.io tools to answer. "
            "Always call accounts_discovery first to see which reports exist, "
            "then field_discovery, then data_query. Dates are yyyy-mm-dd."
        ),
        messages=[{"role": "user", "content": question}],
    )
    return "\n".join(
        block.text for block in response.content if block.type == "text"
    )


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "How did my follower growth compare to last month?"
    print(ask(question))
