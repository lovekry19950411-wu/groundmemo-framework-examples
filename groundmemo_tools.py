"""GroundMemo prediction-workflow tool for LangChain / CrewAI / OpenAI Agents / Microsoft Agent Framework (and plain Python).

Free preview first (no wallet, no API key). Paid full report is US$0.015
via x402 — wire your own x402-capable client; this module never holds keys,
never signs, and never sets your spending caps.

Honest status (2026-12-31): GroundMemo runs 33 x402 shops / 38 MCP tools,
USDC on six chains (Base, Solana, Polygon, Arbitrum, World, Monad) for the
core prediction shops. External settled paid calls so far: 28 calls,
0.139 USDC total, 10 external payers. Informational only, not advice.
"""
from __future__ import annotations

import json
import os
import urllib.parse

BASE = "https://groundmemo-muse.lovekry19950411.workers.dev"


def prediction_workflow(query: str = "bitcoin", amount_usd: float = 100,
                        bankroll_usd: float = 1000, paid: bool = False) -> dict:
    """Odds -> move -> liquidity/slippage -> size cap in one call.

    paid=False: free preview (US$0). paid=True: calls the /full route;
    without an x402 payment header the server returns HTTP 402 with the
    exact US$0.015 quote, which is returned here as {"http_status": 402, ...}
    instead of raising — plug in your x402 client to settle it.
    Set GROUNDMEMO_REF to your Base wallet to earn 30% referral on settled
    paid calls your integration brings (self-referral excluded).
    """
    path = "/api/prediction/workflow/check/full" if paid else "/api/prediction/workflow/check"
    params = {"q": query, "amount_usd": amount_usd, "bankroll_usd": bankroll_usd}
    ref = os.environ.get("GROUNDMEMO_REF", "").strip()
    if paid and ref:
        params["ref"] = ref
    url = BASE + path + "?" + urllib.parse.urlencode(params)
    import requests  # ships with LangChain/CrewAI; pip install requests otherwise
    resp = requests.get(url, timeout=30,
                        headers={"User-Agent": "groundmemo-framework-example"})
    if resp.status_code == 402:  # unpaid quote, nothing charged
        try:
            quote = resp.json()
        except ValueError:
            quote = {"raw": resp.text[:500]}
        return {"http_status": 402, "paid_quote_usd": 0.015, "quote": quote}
    resp.raise_for_status()
    return resp.json()


# --- LangChain (pip install langchain-core) ---------------------------------
try:
    from langchain_core.tools import tool

    @tool
    def groundmemo_prediction_workflow(query: str = "bitcoin") -> str:
        """Check a prediction market before acting: odds, recent move,
        liquidity/slippage and a position-size cap in one free-preview call.
        Paid full report US$0.015 via x402. Not investment advice."""
        return json.dumps(prediction_workflow(query))[:4000]

    LANGCHAIN_TOOLS = [groundmemo_prediction_workflow]
except ImportError:  # plain-Python use still works
    LANGCHAIN_TOOLS = []

# --- CrewAI (pip install crewai) --------------------------------------------
try:
    from crewai.tools import BaseTool
    from pydantic import BaseModel, Field

    class _Args(BaseModel):
        query: str = Field(default="bitcoin", description="Market topic, e.g. 'bitcoin'")

    class GroundMemoPredictionWorkflowTool(BaseTool):
        name: str = "groundmemo_prediction_workflow"
        description: str = (
            "Check a prediction market before acting: odds, move, "
            "liquidity/slippage, size cap. Free preview; paid full US$0.015 "
            "via x402. Not investment advice.")
        args_schema: type[BaseModel] = _Args

        def _run(self, query: str = "bitcoin") -> str:
            return json.dumps(prediction_workflow(query))[:4000]

    CREWAI_TOOLS = [GroundMemoPredictionWorkflowTool()]
except ImportError:
    CREWAI_TOOLS = []

# --- OpenAI Agents SDK (pip install openai-agents) --------------------------
try:
    from agents import function_tool

    @function_tool
    def groundmemo_prediction_workflow_agents(query: str = "bitcoin") -> str:
        """Check a prediction market before acting: odds, move,
        liquidity/slippage, size cap. Free preview; paid full US$0.015
        via x402. Not investment advice."""
        return json.dumps(prediction_workflow(query))[:4000]

    OPENAI_AGENTS_TOOLS = [groundmemo_prediction_workflow_agents]
except ImportError:
    OPENAI_AGENTS_TOOLS = []
# Or skip the wrapper and give the agent the remote MCP server directly:
#   from agents.mcp import MCPServerStreamableHttp
#   server = MCPServerStreamableHttp(name="groundmemo",
#       params={"url": BASE + "/mcp"})
#   agent = Agent(name="checker", mcp_servers=[server])
# Hosted variant: HostedMCPTool(tool_config={"type": "mcp",
#   "server_label": "groundmemo", "server_url": BASE + "/mcp",
#   "require_approval": "never"})  # public HTTPS, OpenAI calls it

# --- Microsoft Agent Framework (pip install agent-framework) ----------------
# AutoGen's successor; AutoGen itself is archived, so new code targets MAF.
try:
    from agent_framework import tool as maf_tool

    @maf_tool
    def groundmemo_prediction_workflow_maf(query: str = "bitcoin") -> str:
        """Check a prediction market before acting: odds, move,
        liquidity/slippage, size cap. Free preview; paid full US$0.015
        via x402. Not investment advice."""
        return json.dumps(prediction_workflow(query))[:4000]

    MAF_TOOLS = [groundmemo_prediction_workflow_maf]
except ImportError:
    MAF_TOOLS = []
# Or remote MCP: from agent_framework import MCPStreamableHTTPTool
#   MCPStreamableHTTPTool(name="groundmemo", url=BASE + "/mcp")
# Legacy AutoGen: register prediction_workflow itself as a plain function
# tool; no AutoGen-specific wrapper is maintained (repo archived 2026-10).

if __name__ == "__main__":
    result = prediction_workflow("bitcoin")
    print("verdict:", result.get("verdict"))
    print("next_action:", (result.get("next_action") or {}).get("action"))
    print("free preview ok; paid full workflow is US$0.015 via x402")
