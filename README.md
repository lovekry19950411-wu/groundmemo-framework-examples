# GroundMemo for LangChain, CrewAI, OpenAI Agents & Microsoft Agent Framework

One default pre-trade check for prediction-market agents:
**odds → move → liquidity/slippage → size cap**, as a framework tool,
a remote MCP server, or plain Python. Free preview first; paid full
report **US$0.015 via x402** (vs US$0.019 for the four steps separately).

## Try it (free preview, no wallet, no API key)

```bash
python3 groundmemo_tools.py
# verdict: ...
# free preview ok; paid full workflow is US$0.015 via x402
```

## LangChain

```python
from groundmemo_tools import LANGCHAIN_TOOLS  # pip install langchain-core
agent = create_agent(model, tools=LANGCHAIN_TOOLS)
```

Or the whole GroundMemo MCP server via the current `langchain[mcp]`
namespace (`MCPAdapter`, langchain >= 1.4; the old standalone
`langchain-mcp-adapters` package is archived):

```python
from langchain.mcp import MCPAdapter  # pip install "langchain[mcp]"
adapter = MCPAdapter("https://groundmemo-muse.lovekry19950411.workers.dev/mcp")
tools = await adapter.list_tools()
```

## CrewAI

```python
from groundmemo_tools import CREWAI_TOOLS  # pip install crewai
agent = Agent(role="market checker", goal="...", tools=CREWAI_TOOLS)
```

## OpenAI Agents SDK

```python
from groundmemo_tools import OPENAI_AGENTS_TOOLS  # pip install openai-agents
agent = Agent(name="checker", tools=OPENAI_AGENTS_TOOLS)
```

Or remote MCP, no wrapper: `MCPServerStreamableHttp` pointed at
`https://groundmemo-muse.lovekry19950411.workers.dev/mcp`, or
`HostedMCPTool` with the same `server_url` (public HTTPS; OpenAI's
Responses API makes the calls).

## Microsoft Agent Framework (AutoGen's successor)

AutoGen is archived with no security fixes; new Microsoft agent code
targets Agent Framework. Same tool, native decorator:

```python
from groundmemo_tools import MAF_TOOLS  # pip install agent-framework
agent = Agent(client=..., tools=MAF_TOOLS)
```

Or `MCPStreamableHTTPTool(name="groundmemo", url=".../mcp")`.
Legacy AutoGen users can register `prediction_workflow` directly as a
plain function tool.

## Paid depth (x402, US$0.015)

`prediction_workflow(..., paid=True)` calls
`GET /api/prediction/workflow/check/full`. Unpaid, it returns the HTTP 402
quote (nothing charged); settle it with your own x402 client and wallet
under your own per-call/daily caps. Failed calls are not charged.
Set `GROUNDMEMO_REF=<your Base wallet>` once and 30% of settled paid
calls your integration brings accrues to you (self-referral excluded).

Payment: USDC via x402 on six chains for the core prediction shops
(Base, Solana, Polygon, Arbitrum, World, Monad).

## Honest status

GroundMemo: 33 x402 shops / 38 MCP tools. As of 2026-12-31, external
settled paid use is still small: 28 calls, 0.139 USDC total, 10 external
payers. No custody, no signing for you, no order placement, no promised
returns. Odds are market prices, not investment advice.

Discovery: https://groundmemo-muse.lovekry19950411.workers.dev/llms.txt ·
MCP: https://groundmemo-muse.lovekry19950411.workers.dev/mcp ·
Skill: `npx skills add lovekry19950411-wu/groundmemo-prediction-skill`
