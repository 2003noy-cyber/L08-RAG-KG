# Graph Report - kg-a  (2026-12-12)

## Corpus Check
- Corpus is ~6,053 words - fits in a single context window. You may not need a graph.

## Summary
- 78 nodes · 144 edges · 10 communities (7 shown, 3 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Asian Countries
- Oceania, S. America & Sheets
- European Countries
- African Countries
- Cleaning Helpers
- North America
- Data Loaders & Main
- Table Fetching
- Name Alignment

## God Nodes (most connected - your core abstractions)
1. `Population sheet` - 44 edges
2. `Asia` - 16 edges
3. `Europe` - 10 edges
4. `Africa` - 9 edges
5. `get_tables()` - 8 edges
6. `clean()` - 7 edges
7. `main()` - 7 edges
8. `Info sheet (Continent, Capital)` - 7 edges
9. `load_area()` - 6 edges
10. `load_continents()` - 6 edges

## Surprising Connections (you probably didn't know these)
- `load_capitals()` --indirect_call--> `clean()`  [INFERRED]
  build_countries.py → build_countries.py  _Bridges community 5 → community 7_
- `get_tables()` --calls--> `pandas`  [EXTRACTED]
  build_countries.py →   _Bridges community 8 → community 7_
- `load_area()` --calls--> `get_tables()`  [EXTRACTED]
  build_countries.py → build_countries.py  _Bridges community 8 → community 5_
- `main()` --calls--> `align()`  [EXTRACTED]
  build_countries.py → build_countries.py  _Bridges community 9 → community 7_
- `countries.xlsx (converted)` --references--> `Population sheet`  [EXTRACTED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 1 → community 0_

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Most populous countries** — graphify_out_converted_countries_22812207_country_india, graphify_out_converted_countries_22812207_country_china, graphify_out_converted_countries_22812207_country_united_states [EXTRACTED 1.00]

## Communities (10 total, 3 thin omitted)

### Community 0 - "Asian Countries"
Cohesion: 0.22
Nodes (17): Asia, Bangladesh, China, India, Indonesia, Iran, Japan, Kazakhstan (+9 more)

### Community 1 - "Oceania, S. America & Sheets"
Cohesion: 0.14
Nodes (14): Oceania, South America, countries.xlsx (converted), Argentina, Australia, Brazil, Colombia, Nauru (+6 more)

### Community 2 - "European Countries"
Cohesion: 0.20
Nodes (10): Europe, France, Germany, Italy, Monaco, Poland, Spain, Ukraine (+2 more)

### Community 3 - "African Countries"
Cohesion: 0.22
Nodes (9): Africa, Algeria, Democratic Republic of the Congo, Egypt, Ethiopia, Kenya, Nigeria, South Africa (+1 more)

### Community 5 - "Cleaning Helpers"
Cohesion: 0.47
Nodes (4): clean(), load_area(), load_continents(), num()

### Community 6 - "North America"
Cohesion: 0.40
Nodes (5): North America, Canada, Greenland, Mexico, United States

### Community 7 - "Data Loaders & Main"
Cohesion: 0.83
Nodes (3): load_capitals(), load_population(), main()

## Knowledge Gaps
- **2 isolated node(s):** `Area sheet`, `Wikipedia data sources`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 11 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Population sheet` connect `Asian Countries` to `Oceania, S. America & Sheets`, `European Countries`, `African Countries`, `North America`?**
  _High betweenness centrality (0.398) - this node is a cross-community bridge._
- **What connects `Area sheet`, `Wikipedia data sources` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Oceania, S. America & Sheets` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `countries.xlsx (converted)` connect `Oceania, S. America & Sheets` to `Asian Countries`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Why does `Asia` connect `Asian Countries` to `Oceania, S. America & Sheets`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._