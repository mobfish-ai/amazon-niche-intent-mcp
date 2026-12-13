# Amazon Niche Intent MCP

Free, keyless MCP server serving the **public word-face layer** of our Amazon
search-term niche research: what real buyers actually search inside each
sub-niche, from Amazon's own brand analytics data (10-week window, published
with a delay).

**Remote endpoint (live, no key):** `https://intent.mobfish.ai/mcp`
(transport: streamable-http)

## What this is / is not

- **Is:** the free sample layer — per-niche head terms, best/median ranks, weeks seen.
- **Is not:** the decision layer. The paid weekly brief adds the calls we'd make
  on each niche (which pockets to enter, what to list, what to skip). That layer
  is never exposed through this server.

## Tools

| Tool | Input | Returns |
|---|---|---|
| `list_categories` | — | category, data week, niche ids + term counts |
| `get_niche_word_face` | `niche_id` | that niche's public head terms + ranks |

## Quick start (remote)

```python
import asyncio, json
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async def main():
    async with streamablehttp_client("https://intent.mobfish.ai/mcp") as (r, w, _):
        async with ClientSession(r, w) as s:
            await s.initialize()
            cats = await s.call_tool("list_categories", {})
            print(json.loads(cats.content[0].text))

asyncio.run(main())
```

See `examples/client_demo.py` for a full five-step session.

## Run your own copy

```bash
pip install -r requirements.txt
python server.py   # reads ./data/public-l1.json; override with INTENT_DATA_PATH
```

## Links

- Story behind the data: https://uncleloong.com/p/i-turned-10-weeks-of-amazon-search
- Free sample pages: https://intent.mobfish.ai/intent/
- Full weekly brief ($9): https://nicheintentbriefs.gumroad.com/l/pet-supplies-intent-brief

## License

MIT
