# GroundMemo for LangChain & CrewAI

One default pre-trade check for prediction-market agents:
**odds → move → liquidity/slippage → size cap**, as a LangChain tool, a
CrewAI tool, or plain Python (requests for the client itself).

## Try it (free preview, no wallet, no API key)

```bash
python3 groundmemo_tools.py
# verdict: ...
# free preview ok; paid full workflow is US$0.015 via x402
```

## LangChain

```python
from groundmemo_tools import LANGCHAIN_TOOLS  # pip install langchain-core
agent = create_agent(model, tools=LANGCHAIN_TOOLS)  # your usual setup
```

## CrewAI

```python
from groundmemo_tools import CREWAI_TOOLS  # pip install crewai
agent = Agent(role="market checker", goal="...", tools=CREWAI_TOOLS)
```

## Paid depth (x402, US$0.015)

`prediction_workflow(..., paid=True)` calls
`GET /api/prediction/workflow/check/full`. Unpaid, it returns the HTTP 402
quote (nothing charged); settle it with your own x402 client and wallet
under your own per-call/daily caps. The bundled workflow (US$0.015) is
cheaper than the four separate paid steps (US$0.019). Failed calls are not
charged. Set `GROUNDMEMO_REF=<your Base wallet>` once and 30% of settled
paid calls your integration brings accrues to you (self-referral excluded).

Payment: USDC via x402 on six chains for the core prediction shops
(Base, Solana, Polygon, Arbitrum, World, Monad).

## Honest status

GroundMemo: 33 x402 shops / 38 MCP tools. As of 2026-12-30, external
settled paid use is still small: 20 calls, 0.072 USDC total, 10 external
payers. No custody, no signing for you, no order placement, no promised
returns. Odds are market prices, not investment advice.

Discovery: https://groundmemo-muse.lovekry19950411.workers.dev/llms.txt ·
MCP: https://groundmemo-muse.lovekry19950411.workers.dev/mcp
