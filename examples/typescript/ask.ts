/**
 * Ask a question about your social media analytics.
 *
 * Usage:
 *   npm install @anthropic-ai/sdk
 *   export ANTHROPIC_API_KEY=sk-ant-...
 *   export MINTER_OAUTH_TOKEN=...        // see README "Authentication"
 *   npx tsx ask.ts "What's the best time for me to post on Instagram?"
 */

import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic(); // uses ANTHROPIC_API_KEY

const token = process.env.MINTER_OAUTH_TOKEN;
if (!token) throw new Error('Set MINTER_OAUTH_TOKEN — see README "Authentication"');

async function ask(question: string): Promise<string> {
  const response = await client.beta.messages.create({
    model: "claude-sonnet-5",
    max_tokens: 2000,
    betas: ["mcp-client-2025-11-20"],
    mcp_servers: [
      {
        type: "url",
        url: "https://minter.io/mcp",
        name: "minterio",
        authorization_token: token,
      },
    ],
    tools: [{ type: "mcp_toolset", mcp_server_name: "minterio" }],
    system:
      "You are a social media analyst. Use the Minter.io tools to answer. " +
      "Always call accounts_discovery first to see which reports exist, " +
      "then field_discovery, then data_query. Dates are yyyy-mm-dd.",
    messages: [{ role: "user", content: question }],
  });

  return response.content
    .filter((b): b is Anthropic.Beta.BetaTextBlock => b.type === "text")
    .map((b) => b.text)
    .join("\n");
}

const question =
  process.argv.slice(2).join(" ") ||
  "How did my follower growth compare to last month?";

ask(question).then(console.log).catch(console.error);
