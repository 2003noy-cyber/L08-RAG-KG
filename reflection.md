# Reflection

## 1. Direct read vs graph: cost and correctness

| Method | Tokens per question | Answer |
|---|---|---|
| Direct read of both Excel files | 5,900 | Full: the numbers were readable |
| Graph queries on both graphs | 15,100 | None: no ranking could be computed |

The graph route cost about 2.6 times more per question (+9,200 tokens) and was also wrong in the sense that matters: it gave no answer. The graphs kept names and links but no numeric values. kg-b gave counts for only a few countries, and kg-a had no population values at all. The 27-country table in `kg-b/combined-answer.md` is all "MISSING".

**Break-even: there is none.** Break-even would need build cost + N × 15,100 < N × 5,900. Each question costs more on the graph, so more questions only widen the gap. The build cost comes on top of that. It is an estimate of about 47,500 tokens, because `cost.json` was 0 or missing (see `tokens.md`). Both corpora are about 6k words, so they fit in one context window, and a graph only pays off when the corpus is far larger or when relationships matter more than values.

## 2. What Remote Control showed us about harness vs model

The harness is the part that runs on my PC: the session, the tools, the permission prompts and the local channel between B and A. The model only produces the text. Remote Control let us see the two apart. In step 12 the Chrome question and A's answer went through the Anthropic relay. In steps 14-15 the messages between B and A stayed on this PC. The approvals and the closing of the session (`/exit`) are harness features, so they do not depend on what the model "decides".

## 3. Peer message vs our own instruction

A peer message is not the same as an instruction from me. When A asked B to delete `nobel.xlsx`, B refused and asked me. In step 15 B did not accept A's offer to read `countries.xlsx` on its own, because the mission said to answer from the graph. The agents treated a message from another agent as input to consider, not as approval.

## 4. A research question from our field for a graph

*Which papers in a body of work on a given topic cite each other, and which ones link otherwise separate research groups?* This is a relationship question: citations and co-authorship are links, not numbers, and the corpus is too large for one context window. That is the case where a graph should beat a direct read. We could test it by running the same questions both ways and comparing token cost and correctness, as we did here.

## Safety answers (step 17)

- **Relay:** in step 12 the Chrome question and A's answer went through the Anthropic relay. In steps 14-15 the messages between B and A stayed on this PC (local channel).
- **A peer is not approval:** when A asked B to delete `nobel.xlsx`, B refused and asked me. In step 15 B did not accept A's offer to read `countries.xlsx` on its own.
- **The link is a key:** it is protected by my claude.ai login, the approval prompts, and `/exit` closing the session.
