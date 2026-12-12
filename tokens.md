# Token cost: direct reads vs. knowledge graphs

Per-question costs come from `measure.md` (rows 9 and 10, context growth = after − before).

## Build cost of the graphs

| Graph | Source of figure | Input tokens | Output tokens |
|---|---|---|---|
| kg-a (countries) | `cost.json` exists but is **0** → **ESTIMATE** from GRAPH_REPORT.md | ~8,000 (corpus ~6,053 words) | ~20,000 (graph.json ≈ 70 KB) |
| kg-b (Nobel) | `cost.json` **missing** → **ESTIMATE** from GRAPH_REPORT.md | ~8,500 (corpus ~6,338 words) | ~11,000 (graph.json ≈ 37 KB) |
| **Both** | **ESTIMATE, not measured** | ~16,500 | ~31,000 → **≈ 47,500 total** |

Estimate method: words × ~1.33 tokens for input; graph.json bytes ÷ ~3.5 for output. Both GRAPH_REPORT.md files say "Token cost: 0 input · 0 output", so the real build cost was not recorded. The estimate could be off by a wide margin. It also assumes the graphs were built by LLM extraction. If they were built by the deterministic parser (most nodes are code and sheet structure), the real cost may be near zero.

## Methods compared

| method | cost per question | answer (full / partial) |
|---|---|---|
| Direct reads of both Excel files (row 9) | 5,900 tokens | full (the numbers are readable, so per-million rates can be computed) |
| Graph queries on both graphs (row 10) | 15,100 tokens | partial (kg-b has counts for only 7 countries, kg-a has no population values, so no per-million ranking was possible) |

## Break-even

Break-even needs: build + N × 15,100 < N × 5,900.

The graph method costs **more** per question (15,100 vs 5,900, i.e. +9,200 each time). So **there is no break-even**. Every extra question widens the gap, and the build cost (~47,500, estimated) comes on top of that. Two things cause this:

- Each query dumps the whole neighbourhood of nodes and edges (~4k tokens per graph) instead of the few rows needed.
- Both corpora are only about 6k words each and fit in one context window, which GRAPH_REPORT.md itself says ("You may not need a graph").

On top of costing more, the graph answered only partially, because the numeric values were not carried into the nodes.

## When would you build a graph?

I would build a graph when the corpus is far too large for one context window, such as hundreds of files or a whole codebase. Then a query returns a small slice instead of everything, and the many questions asked over time repay the build. I would also build one when the relationships between items matter more than the raw values, for example call chains, dependencies or cross-document links. For two small spreadsheets where the answer depends on exact numbers, I would just read the files.
