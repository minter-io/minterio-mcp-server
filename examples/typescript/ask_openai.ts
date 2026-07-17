/**
 * Ask a question about your social media analytics — OpenAI (ChatGPT) version.
 *
 * Same as ask.ts, but using the OpenAI Responses API, which also supports
 * remote MCP servers.
 *
 * Usage:
 *   npm install openai
 *   export OPENAI_API_KEY=sk-...
 *   export MINTER_OAUTH_TOKEN=...        // see README "Authentication"
 *   npx tsx ask_openai.ts "What's the best time for me to post on Instagram?"
 */

import OpenAI from "openai";

const client = new OpenAI(); // uses OPENAI_API_KEY

const token = process.env.MINTER_OAUTH_TOKEN;
if (!token) throw new Error('Set MINTER_OAUTH_TOKEN — see README "Authentication"');

async function ask(question: string): Promise<string> {
  const response = await client.responses.create({
    model: "gpt-5.6",
    tools: [
      {
        type: "mcp",
        server_label: "minterio",
        server_description:
          "Minter.io social media analytics: Instagram, TikTok, X, Facebook, LinkedIn, Threads.",
        server_url: "https://minter.io/mcp",
        authorization: token,
        require_approval: "never",
      },
    ],
    instructions:
      "You are a social media analyst. Use the Minter.io tools to answer. " +
      "Always call accounts_discovery first to see which reports exist, " +
      "then field_discovery, then data_query. Dates are yyyy-mm-dd.",
    input: question,
  });

  return response.output_text;
}

const question =
  process.argv.slice(2).join(" ") ||
  "How did my follower growth compare to last month?";

ask(question).then(console.log).catch(console.error);
