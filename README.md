
# Amazon Niche Intent MCP

[![Listed on mcpservers.org](https://mcpservers.org/badge.svg)](https://mcpservers.org/servers/kelvinlong/amazon-niche-intent-mcp)

Free, keyless MCP server serving the **public word-face layer** of our Amazon
search-term niche research: what real buyers actually search inside each
sub-niche, from Amazon's own brand analytics data (10-week window, published
with a delay).

**Product home:** https://mobfish.ai/ · **Free samples:** https://intent.mobfish.ai/intent/

## Install — one paste

Give this repo URL (or the endpoint below) to your agent — it can read the repo,
grab the endpoint, and configure itself. Nothing else to do.

- **Repo (this page):** `https://github.com/mobfish-ai/amazon-niche-intent-mcp`
- **Live endpoint:** `https://intent.mobfish.ai/mcp` (streamable-http, no key)

### Claude Desktop / Cursor / any MCP client

```json
{
  "mcpServers": {
    "amazon-niche-intent": {
      "url": "https://intent.mobfish.ai/mcp"
    }
  }
}
```

Or ask your agent: *"Connect to the MCP server at https://intent.mobfish.ai/mcp
from https://github.com/mobfish-ai/amazon-niche-intent-mcp and list the pet
sub-niches."* — that's the whole install.

## Tools

| Tool | Input | Returns |
|---|---|---|
| `list_categories` | — | category, data week, niche ids + term counts |
| `get_niche_word_face` | `niche_id` | that niche's public head terms + ranks |
| `search_terms` | `query` | substring search across all niche head terms, with ranks |
| `get_top_terms` | `limit`, `niche_id?` | strongest head terms (lowest best-rank), optionally per niche |
| `get_opportunity_compass` | `sort?`, `trend?`, `concentration?`, `query?`, `limit?` | week-over-week momentum + click-share concentration + mechanical compass score for ~2.2k head/waist terms (formulas published in-response) |

The compass adds the time dimension to the word face: which terms' ranks are improving
(`rising`), which are new (`new_entry`), and whether a term's clicks are spread thin
(`open`) or captured by one product (`dominated`). All formulas and thresholds ship inside
every response. It is mechanical statistics of the word face — not entry recommendations;
which pocket to enter, at what grade and budget, stays in the paid weekly brief.
Public compass faces ship with a 4-week lag and term values pass the same disclosure
screen as every public face.

Both responses also carry a `next` block: where agents find the paid decision layer (weekly brief), the report structure preview, and agent usage instructions.

## Data dictionary

| Field | Meaning |
|---|---|
| `rank_best` / `rank_median` | The term's **Search Frequency Rank** position in Amazon's Top Search Terms reporting during the window (lower = more searched). Best = minimum observed across weeks; median = median across weeks where the term appeared. |
| `weeks` | Number of weekly reports (out of the 10-week window) in which the term appeared in this category. |
| `term_count` | Distinct search terms grouped into this sub-niche. |
| `cluster_id` | Stable two-part sub-niche identifier (`<category>.<slug>`). |

Semantics follow Amazon's published Search Frequency Rank convention for Brand Analytics Top Search Terms.

## What this is / is not

- **Is:** the free sample layer — per-niche head terms, best/median ranks, weeks seen.
- **Is not:** the decision layer. The paid weekly brief adds the calls we'd make
  on each niche (which pockets to enter, what to list, what to skip). That layer
  is never exposed through this server.

## Run your own copy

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
