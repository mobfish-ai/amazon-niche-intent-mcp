#!/usr/bin/env python3
# prior-art: keyword gate 2026-12-13; standalone public repo, no internal tooling reuse.
"""Amazon Niche Intent - public L1 layer MCP server (delayed data, decision-free).

Tools: list categories/niches, get one niche's public word-face (head terms + ranks),
search terms, top terms, and the opportunity compass (week-over-week momentum +
click-share concentration + mechanical score — statistics only, no calls).
Free tier, no key. The decision layer (the calls, the numbers behind them) lives in
the paid weekly brief - this server never exposes it.
"""
import json
import os
from pathlib import Path
from pydantic import Field
from mcp.server.fastmcp import FastMCP

DATA = Path(os.environ.get("INTENT_DATA_PATH", "data/public-l1.json"))
COMPASS = Path(os.environ.get("INTENT_COMPASS_PATH", "data/opportunity-compass.json"))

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
    # 12-22 masked decision preview: 付费时刻可见（Greg 杠杆·字段形态展示·数值打码·不泄值）
    "masked_decision_preview": {
        "what_the_paid_brief_contains": "per-pocket ratings + calls, exactly the fields below with real values",
        "fields": [
            "demand_strength: 1-5 rating",
            "competition_accessibility: 1-5 rating",
            "entry_signal: one-line call",
            "next_validation_steps: 2-3 bullet actions",
            "staged_capital_guidance: staged amounts with stop-loss",
        ],
        "masked_example_row": {
            "niche": "pet.cat_litter_furniture",
            "demand_strength": "★★☆☆☆ (masked)",
            "competition_accessibility": "★★★★☆ (masked)",
            "entry_signal": "'Entry via [masked modifier] listings; avoid [masked]' (masked)",
            "staged_capital_guidance": "Stage 1: $[masked] validation, stop-loss at $[masked]",
        },
        "free_layer_boundary": "word-face terms/ranks here are and stay free; the ratings and calls above are the paid layer and are never included in this response",
    },
}

mcp = FastMCP("niche-intent-public", host="127.0.0.1", port=8765)


def _load():
    return json.loads(DATA.read_text(encoding="utf-8"))


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False})
def list_categories() -> str:
    """List all available categories and their sub-niches (niche ids + term counts).

    Call this FIRST to discover what data exists, then use get_niche_word_face
    with one of the returned niche ids.

    Returns:
        JSON string with:
        - category: the product category covered (e.g. "pet")
        - week: the data week stamp (e.g. "2026-W48"; rolling 10-week window,
          delayed publication by Amazon's own cycle)
        - niches: list of {id, name, terms} — one per sub-niche
          - id: stable niche identifier, pass it to get_niche_word_face
          - name: human-readable sub-niche name (Chinese)
          - terms: number of distinct search terms in the sub-niche
        - next: where to find the paid decision layer and agent docs (no decision data here)

    Example:
        -> {"category": "pet", "week": "2026-W48",
            "niches": [{"id": "pet.cat_litter_furniture", "name": "猫砂猫家具", "terms": 5443}, ...],
            "next": {...}}
    """
    d = _load()
    return json.dumps({"category": d["category"], "week": d["week"],
                       "niches": [{"id": c["cluster_id"], "name": c.get("name_zh"), "terms": c.get("term_count")}
                                  for c in d["cards"]],
                       "next": NEXT}, ensure_ascii=False)


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False})
def get_niche_word_face(
    niche_id: str = Field(
        description="Niche identifier from list_categories, e.g. 'pet.cat_litter_furniture'. "
        "A trailing suffix also matches (e.g. 'cat_litter_furniture'). "
        "If not found, the error lists all available ids."
    )
) -> str:
    """Get the public word-face of one sub-niche: what buyers actually search, with ranks.

    The word face is the head of the real search-term distribution for this sub-niche,
    derived from Amazon Brand Analytics Top Search Terms (rolling 10-week window,
    delayed and aggregated by design). This is demand vocabulary only — NOT a judgment
    about whether to enter the niche.

    Args:
        niche_id: niche identifier from list_categories (see parameter description).

    Returns:
        JSON string with:
        - cluster_id: the canonical niche id (e.g. "pet.cat_litter_furniture")
        - name: sub-niche name (Chinese)
        - term_count: distinct search terms in the sub-niche
        - head_terms: top search terms, each with
          - term: the actual buyer search phrase
          - rank_best: best Search Frequency Rank observed in the window (lower = more searched)
          - rank_median: median rank across weeks it appeared
          - weeks: in how many of the 10 weekly reports the term appeared (persistence)
        - next: paid decision layer pointer + agent docs (no decision data here)

    Example:
        get_niche_word_face("pet.cat_litter_furniture")
        -> {"cluster_id": "pet.cat_litter_furniture",
            "head_terms": [{"term": "cat litter", "rank_best": 52, "rank_median": 58, "weeks": 9}, ...],
            "next": {...}}

    Error:
        {"error": "niche not found", "available": [...all valid ids...], "next": {...}}
    """
    d = _load()
    for c in d["cards"]:
        if c["cluster_id"] == niche_id or c["cluster_id"].endswith(niche_id):
            out = dict(c)
            out["next"] = NEXT
            return json.dumps(out, ensure_ascii=False)
    return json.dumps({"error": "niche not found", "available": [c["cluster_id"] for c in d["cards"]],
                       "next": NEXT}, ensure_ascii=False)


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False})
def search_terms(query: str) -> str:
    """Search all niche head terms for a pattern (case-insensitive substring).

    Useful for sellers and agents checking whether a phrase is a real Amazon
    search term in this dataset, and in which sub-niches it appears.

    Args:
        query: substring to match against head terms (case-insensitive).

    Returns:
        JSON: {"query": ..., "matches": [{"term", "niche_id", "niche_name",
        "rank_best", "rank_median", "weeks"}], "total_niches": N,
        "next": {...}}

    Example:
        query="odor" -> matches across pet niches with ranks.
    """
    d = _load()
    q = query.strip().lower()
    matches = []
    for c in d["cards"]:
        for t in c.get("head_terms_top3", []):
            if q in t.get("term", "").lower():
                matches.append({
                    "term": t["term"],
                    "niche_id": c["cluster_id"],
                    "niche_name": c.get("name_zh", ""),
                    "rank_best": t.get("rank_best"),
                    "rank_median": t.get("rank_median"),
                    "weeks": t.get("weeks"),
                })
    matches.sort(key=lambda m: (m["rank_best"] or 10**9))
    out = {"query": query, "matches": matches[:20], "total_matches": len(matches),
           "total_niches": len(d["cards"]), "next": NEXT}
    return json.dumps(out, ensure_ascii=False)


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False})
def get_opportunity_compass(
    sort: str = Field(default="compass_score", description="Sort key: compass_score (default) | rank_now | momentum_score | openness_score"),
    trend: str | None = Field(default=None, description="Optional filter: rising | falling | steady | new_entry"),
    concentration: str | None = Field(default=None, description="Optional filter: open | contested | dominated"),
    query: str | None = Field(default=None, description="Optional case-insensitive substring filter on the term"),
    limit: int = Field(default=20, description="Max terms to return (default 20, cap 50)"),
) -> str:
    """Get the opportunity compass: which search-term faces are moving (momentum) and how concentrated the clicks are (structure).

    One dimension up from the static word face: every head/waist term (top ~100k by Search
    Frequency Rank) carries week-over-week rank momentum, click-share concentration, and a
    mechanical compass score. All formulas are published in the response — this is statistics
    of the word face, NOT an entry recommendation. Which pocket to enter, at what grade and
    budget, stays in the paid weekly brief.

    Args:
        sort: "compass_score" | "rank_now" | "momentum_score" | "openness_score".
        trend: optional "rising" | "falling" | "steady" | "new_entry".
        concentration: optional "open" | "contested" | "dominated".
        query: optional substring match on the term.
        limit: 1-50 (default 20).

    Returns:
        JSON string with:
        - week_current / week_previous: the two weeks the momentum is computed across
        - weeks_available: all weeks in the rolling window
        - method: the published formulas and mechanical label thresholds
        - counts: terms by trend label over the whole compass set
        - terms: each with term, rank_now, rank_prev, rank_median, weeks, trend,
          top1_click_share, concentration, demand_score, momentum_score,
          openness_score, compass_score
        - next: paid decision layer pointer (ratings/calls/budget never included here)

    Example:
        get_opportunity_compass(trend="rising", concentration="open", limit=10)
        -> rising AND open faces, best compass scores first.

    Error:
        {"error": "compass data not available"} if the compass file is missing.
    """
    if not COMPASS.exists():
        return json.dumps({"error": "compass data not available", "next": NEXT}, ensure_ascii=False)
    d = json.loads(COMPASS.read_text(encoding="utf-8"))
    valid_sorts = {"compass_score", "rank_now", "momentum_score", "openness_score"}
    sort_key = sort if sort in valid_sorts else "compass_score"
    terms = d["terms"]
    if trend:
        terms = [t for t in terms if t["trend"] == trend]
    if concentration:
        terms = [t for t in terms if t["concentration"] == concentration]
    if query:
        q = query.strip().lower()
        terms = [t for t in terms if q in t["term"].lower()]
    counts = {}
    for t in d["terms"]:
        counts[t["trend"]] = counts.get(t["trend"], 0) + 1
    key = (lambda t: t["rank_now"]) if sort_key == "rank_now" else (lambda t: -t[sort_key])
    terms = sorted(terms, key=key)[: max(1, min(limit, 50))]
    return json.dumps({
        "week_current": d["week_current"], "week_previous": d["week_previous"],
        "weeks_available": d["weeks_available"],
        "method": d["method"], "counts": counts,
        "filter": {"sort": sort_key, "trend": trend, "concentration": concentration, "query": query},
        "matched": len(terms), "terms": terms,
        "next": NEXT,
    }, ensure_ascii=False)


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True, "openWorldHint": False})
def get_top_terms(limit: int = 10, niche_id: str | None = None) -> str:
    """Return the strongest head terms (lowest best-rank) across niches or within one niche.

    Args:
        limit: max terms to return (default 10, cap 25).
        niche_id: optional cluster_id to restrict to a single sub-niche.

    Returns:
        JSON: {"terms": [{"term", "niche_id", "rank_best", "rank_median",
        "weeks"}], "next": {...}}

    Example:
        limit=10 -> top 10 head terms by best rank.
    """
    d = _load()
    cards = d["cards"]
    if niche_id:
        cards = [c for c in cards if c["cluster_id"] == niche_id or c["cluster_id"].endswith(niche_id)]
    rows = []
    for c in cards:
        for t in c.get("head_terms_top3", []):
            rows.append({
                "term": t["term"], "niche_id": c["cluster_id"],
                "rank_best": t.get("rank_best"), "rank_median": t.get("rank_median"),
                "weeks": t.get("weeks"),
            })
    rows = [r for r in rows if isinstance(r.get("rank_best"), (int, float))]
    rows.sort(key=lambda r: r["rank_best"])
    out = {"terms": rows[:max(1, min(limit, 25))], "total": len(rows), "next": NEXT}
    return json.dumps(out, ensure_ascii=False)


def main() -> None:
    mcp.run(transport="streamable-http")


if __name__ == "__main__":
    main()
