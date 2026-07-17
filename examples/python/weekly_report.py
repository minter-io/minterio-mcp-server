"""Generate a weekly social media performance report as Markdown.

Run it weekly (cron, or the ready-made GitHub Actions setup in
.github/workflows/weekly-report.yml) to get a report covering the last
7 days across every account you track on Minter.io.

Usage:
    export ANTHROPIC_API_KEY=sk-ant-...
    export MINTER_OAUTH_TOKEN=...          # see README "Authentication"
    python weekly_report.py > report.md
"""

import datetime as dt
import os

import anthropic  # pip install anthropic

MINTER_MCP = {
    "type": "url",
    "url": "https://minter.io/mcp",
    "name": "minterio",
    "authorization_token": os.environ["MINTER_OAUTH_TOKEN"],
}

today = dt.date.today()
week_ago = today - dt.timedelta(days=7)
prev_week = today - dt.timedelta(days=14)

PROMPT = f"""Create a weekly social media performance report in Markdown.

Period: {week_ago} to {today} (compare against {prev_week} to {week_ago}).

Steps:
1. Call accounts_discovery to list every report I track.
2. For each account, use field_discovery and data_query to pull follower
   growth, engagement and reach/views for both periods.
3. Write the report with these sections:
   - **TL;DR** — 3 bullet highlights
   - **Per-platform breakdown** — a table per account: metric, this week,
     last week, change %
   - **Top performing content** — best posts of the week, if post-level
     data is available
   - **Recommendations** — 2-3 concrete suggestions based on the data

Output only the Markdown report, nothing else."""


client = anthropic.Anthropic()
response = client.beta.messages.create(
    model="claude-sonnet-5",
    max_tokens=4000,
    mcp_servers=[MINTER_MCP],
    tools=[{"type": "mcp_toolset", "mcp_server_name": "minterio"}],
    betas=["mcp-client-2025-11-20"],
    messages=[{"role": "user", "content": PROMPT}],
)
print("\n".join(b.text for b in response.content if b.type == "text"))
