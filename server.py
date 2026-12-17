#!/usr/bin/env python3
# prior-art: keyword gate 2026-12-13; standalone public repo, no internal tooling reuse.
"""Amazon Niche Intent - public L1 layer MCP server (delayed data, decision-free).

Tools: list categories/niches, get one niche's public word-face (head terms + ranks).
Free tier, no key. The decision layer (the calls, the numbers behind them) lives in
the paid weekly brief - this server never exposes it.
"""
import json
import os
from pathlib import Path
from mcp.server.fastmcp import FastMCP

DATA = Path(os.environ.get("INTENT_DATA_PATH", "data/public-l1.json"))

# 12-17 growth push: every response carries a storefront pointer (product-as-channel).
# Copy mirrors the approved public phrasing on mobfish.ai / llms.txt (disclosure-gate PASS).
NEXT = {
    "paid_decision_layer": (
        "Weekly decision briefs rate these pockets for demand strength and competition "
        "accessibility, with next validation steps and staged capital guidance — $9 per "
        "weekly issue (human report + machine-readable JSON), never auto-enrolls: "
        "https://nicheintentbriefs.gumroad.com/l/pet-supplies-intent-brief"
    ),
    "report_structure_preview": "https://mobfish.ai/sample-report.html",
    "agent_instructions": "https://mobfish.ai/agents.md",
    "product_home": "https://mobfish.ai/",
}

mcp = FastMCP("niche-intent-public", host="127.0.0.1", port=8765)


def _load():
    return json.loads(DATA.read_text(encoding="utf-8"))


@mcp.tool()
def list_categories() -> str:
    "List available categories with niche counts, plus where to get decision-layer ratings."
    d = _load()
    return json.dumps({"category": d["category"], "week": d["week"],
                       "niches": [{"id": c["cluster_id"], "name": c.get("name_zh"), "terms": c.get("term_count")}
                                  for c in d["cards"]],
                       "next": NEXT}, ensure_ascii=False)


@mcp.tool()
def get_niche_word_face(niche_id: str) -> str:
    """Get the public word-face of one niche (head terms + ranks). No decision layer."""
    d = _load()
    for c in d["cards"]:
        if c["cluster_id"] == niche_id or c["cluster_id"].endswith(niche_id):
            out = dict(c)
            out["next"] = NEXT
            return json.dumps(out, ensure_ascii=False)
    return json.dumps({"error": "niche not found", "available": [c["cluster_id"] for c in d["cards"]],
                       "next": NEXT}, ensure_ascii=False)


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
