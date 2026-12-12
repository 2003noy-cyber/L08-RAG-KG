# Graph Report - kg-b  (2026-12-12)

## Corpus Check
- Corpus is ~6,338 words - fits in a single context window. You may not need a graph.

## Summary
- 45 nodes · 68 edges · 5 communities (4 shown, 1 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.8)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Workbook Structure & Sources
- Build Script & Dependencies
- Categories & Notable Laureates
- Wikipedia Parsing Functions
- Country Counts & ByCountry Sheet

## God Nodes (most connected - your core abstractions)
1. `Sheet: ByCountry` - 10 edges
2. `Sheet: ByCategory` - 9 edges
3. `main()` - 8 edges
4. `Sheet: Laureates` - 8 edges
5. `parse_by_country()` - 7 edges
6. `norm_country()` - 4 edges
7. `Nobel laureates workbook (nobel.xlsx dump)` - 4 edges
8. `Wikipedia: List of Nobel laureates by country` - 4 edges
9. `United Kingdom (143 laureates)` - 4 edges
10. `Multi-country affiliation rows (laureate repeated per country)` - 4 edges

## Surprising Connections (you probably didn't know these)
- `Sheet: ByCountry` --conceptually_related_to--> `Sheet: Laureates`  [INFERRED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 4 → community 0_
- `main()` --calls--> `fetch()`  [EXTRACTED]
  build_nobel.py → build_nobel.py  _Bridges community 1 → community 3_
- `Sheet: ByCountry` --references--> `United Kingdom (143 laureates)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 4 → community 2_
- `Sheet: Laureates` --references--> `Multi-country affiliation rows (laureate repeated per country)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 0 → community 2_

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Nobel science categories by count** — graphify_out_converted_nobel_622da880_cat_physics, graphify_out_converted_nobel_622da880_cat_chemistry, graphify_out_converted_nobel_622da880_cat_medicine [INFERRED 0.85]
- **Top Nobel laureate countries** — graphify_out_converted_nobel_622da880_united_states, graphify_out_converted_nobel_622da880_united_kingdom, graphify_out_converted_nobel_622da880_germany, graphify_out_converted_nobel_622da880_france [EXTRACTED 1.00]
- **Nobel workbook sheets** — graphify_out_converted_nobel_622da880_sheet_bycountry, graphify_out_converted_nobel_622da880_sheet_laureates, graphify_out_converted_nobel_622da880_sheet_bycategory, graphify_out_converted_nobel_622da880_sheet_sources [EXTRACTED 1.00]

## Communities (5 total, 1 thin omitted)

### Community 0 - "Workbook Structure & Sources"
Cohesion: 0.25
Nodes (11): Economic Sciences (73), Literature (33), Peace (32), Nobel laureates workbook (nobel.xlsx dump), Organization laureates (OPCW, Memorial, Nihon Hidankyo), Sheet: ByCategory, Sheet: Laureates, Sheet: Sources (+3 more)

### Community 2 - "Categories & Notable Laureates"
Cohesion: 0.22
Nodes (10): Chemistry (90), Physiology or Medicine (79), Physics (93), Demis Hassabis and John Jumper (Chemistry 2024), Geoffrey Hinton (Physics 2024), Michael Levitt (South Africa, Israel, UK, US; Chemistry 2013), Multi-country affiliation rows (laureate repeated per country), Sydney Brenner (South Africa, UK, US; Medicine 2002) (+2 more)

### Community 3 - "Wikipedia Parsing Functions"
Cohesion: 0.43
Nodes (4): known_countries(), main(), norm_country(), parse_by_country()

### Community 4 - "Country Counts & ByCountry Sheet"
Cohesion: 0.33
Nodes (6): France (78 laureates), Germany (116 laureates), Japan (34 laureates), Long tail of countries with 1-3 laureates, Sheet: ByCountry, Sweden (34 laureates)

## Knowledge Gaps
- **10 isolated node(s):** `Germany (116 laureates)`, `France (78 laureates)`, `Japan (34 laureates)`, `Sweden (34 laureates)`, `Long tail of countries with 1-3 laureates` (+5 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 18 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Sheet: ByCountry` connect `Country Counts & ByCountry Sheet` to `Workbook Structure & Sources`, `Categories & Notable Laureates`?**
  _High betweenness centrality (0.148) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Sheet: Laureates` (e.g. with `Sheet: ByCategory` and `Sheet: ByCountry`) actually correct?**
  _`Sheet: Laureates` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Germany (116 laureates)`, `France (78 laureates)`, `Japan (34 laureates)` to the rest of the system?**
  _10 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Sheet: ByCategory` connect `Workbook Structure & Sources` to `Categories & Notable Laureates`?**
  _High betweenness centrality (0.137) - this node is a cross-community bridge._
- **Why does `Sheet: Laureates` connect `Workbook Structure & Sources` to `Categories & Notable Laureates`, `Country Counts & ByCountry Sheet`?**
  _High betweenness centrality (0.112) - this node is a cross-community bridge._