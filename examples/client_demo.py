#!/usr/bin/env python3
"""Five-step MCP client session against the live public endpoint (verified 2026-12-13)."""
import asyncio
import json
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

URL = "https://intent.mobfish.ai/mcp"


async def main():
    async with streamablehttp_client(URL) as (read, write, _):
        async with ClientSession(read, write) as session:
            init = await session.initialize()
            print("[1] connected:", init.serverInfo.name, "| protocol:", init.protocolVersion)

            tools = await session.list_tools()
            print("[2] tools:", [t.name for t in tools.tools])

            cats = await session.call_tool("list_categories", {})
            cats_data = json.loads(cats.content[0].text)
            print(f"[3] category={cats_data['category']} week={cats_data['week']} niches={len(cats_data['niches'])}")

            niche = await session.call_tool("get_niche_word_face", {"niche_id": "pet.cat_litter_furniture"})
            rec = json.loads(niche.content[0].text)
            print(f"[4] niche: {rec['cluster_id']} | {rec.get('name_zh')}")
            for h in rec.get("head_terms_top3", []):
                print(f"      head term: {h.get('term')} | best rank {h.get('rank_best')} | median {h.get('rank_median')}")


asyncio.run(main())
