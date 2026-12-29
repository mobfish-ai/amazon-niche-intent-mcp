
# Amazon Niche Intent MCP

[![Listed on mcpservers.org](https://mcpservers.org/badge.svg)](https://mcpservers.org/servers/kelvinlong/amazon-niche-intent-mcp)

## Start with Hit Compass

**Have a trial key?** Use the hosted research service. Your assistant can discover supported queries, compare categories and explain gaps in the evidence.

### Codex CLI · macOS / Linux

Run this in a terminal with Codex installed. Paste the key at the hidden prompt and press Enter. The command opens Codex and asks it to discover the service. Use it again to start a new session. The configuration stores the variable name only.

```bash
bash -c 'read -rsp "Hit Compass Key: " HIT_COMPASS_KEY && echo && test -n "$HIT_COMPASS_KEY" && export HIT_COMPASS_KEY && codex mcp add hit-compass --url https://intent.mobfish.ai/gateway-mcp/mcp --bearer-token-env-var HIT_COMPASS_KEY && exec codex "Use the hit-compass MCP server. Call catalog_list, introduce yourself briefly in my language and ask what I want to research."'
```

### Other MCP clients

Add **Hit Compass** as a Streamable HTTP server at `https://intent.mobfish.ai/gateway-mcp/mcp`. Put the key in the client's private Bearer token field. If the client does not start a conversation automatically, ask **“What can Hit Compass help me research?”**

For agents, read the server instructions at initialization and call `catalog_list`. Ask what the seller wants to learn. Never ask for keys in a chat, include them in a URL or commit them. Results use delayed data and availability varies by market and query.

## Free sample without a key

The public sample at `https://intent.mobfish.ai/mcp` serves a limited snapshot. Use the hosted endpoint above for trial access. The tools and self-hosting instructions below cover the free sample.

**Product home:** https://mobfish.ai/ · **Free samples:** https://intent.mobfish.ai/intent/

## Sample tools

| Tool | Input | Returns |
|---|---|---|
| `list_categories` | — | category, data week, niche ids + term counts |
| `get_niche_word_face` | `niche_id` | that niche's public head terms + ranks |

Both responses also carry a `next` block: where agents find the paid decision layer (weekly brief), the report structure preview, and agent usage instructions.

## Data dictionary

| Field | Meaning |
|---|---|
| `rank_best` / `rank_median` | The term's **Search Frequency Rank** position in Amazon's Top Search Terms reporting during the window (lower = more searched). Best = minimum observed across weeks; median = median across weeks where the term appeared. |
| `weeks` | Number of weekly reports (out of the 10-week window) in which the term appeared in this category. |
| `term_count` | Distinct search terms grouped into this sub-niche. |
| `cluster_id` | Stable two-part sub-niche identifier (`<category>.<slug>`). |

Semantics follow Amazon's published Search Frequency Rank convention for Brand Analytics Top Search Terms.

## Free sample scope

- **Is:** the free sample layer — per-niche head terms, best/median ranks, weeks seen.
- **Is not:** the decision layer. The paid weekly brief adds the calls we'd make
  on each niche (which pockets to enter, what to list, what to skip). That layer
  is never exposed through this server.

## Run your own copy of the free sample

```bash
pip install -r requirements.txt
python server.py   # reads ./data/public-l1.json; override with INTENT_DATA_PATH
```

Or with Docker:

```bash
docker build -t amazon-niche-intent . && docker run -p 8000:8000 amazon-niche-intent
```

## Weekly Tri-Axial Board — free

Every week we publish a free board of Amazon search terms where **demand is real** (click-share ≥ 2× weekly median), **buyer complaint language is present** (defect-modifier lexicon, brand blocklist), and **incumbency is weak** (≤6 occupying ASINs or no dominant ASIN). Full method and thresholds: [docs/triaxial-board-method.md](docs/triaxial-board-method.md).

→ Live board: https://intent.mobfish.ai/intent/triaxial-board.html

## Try it online

[![Amazon Niche Intent MCP — quality score on Glama](https://glama.ai/mcp/servers/mobfish-ai/amazon-niche-intent-mcp/badges/score.svg)](https://glama.ai/mcp/servers/mobfish-ai/amazon-niche-intent-mcp)

Browse the server's tools and quality score, or test it live with MCP Inspector on Glama before installing anything.

## Links

- Product home: https://mobfish.ai/
- Agent-readable site files: https://mobfish.ai/llms.txt · https://mobfish.ai/agents.md
- Story behind the data: https://uncleloong.com/p/i-turned-10-weeks-of-amazon-search
- Free sample pages: https://intent.mobfish.ai/intent/
- Full weekly brief ($9): https://nicheintentbriefs.gumroad.com/l/pet-supplies-intent-brief

## License

MIT for the server code, client examples and documentation. Data files in `data/` are published for evaluation and integration testing — commercial redistribution of the data files is not covered by the MIT license. The paid weekly brief and its JSON are licensed per purchase and are not part of this repository.
