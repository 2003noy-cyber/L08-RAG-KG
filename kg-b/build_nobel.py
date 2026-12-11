"""Build nobel.xlsx from Wikipedia.

Run: uv run --with pandas --with lxml --with openpyxl --with requests python -X utf8 build_nobel.py
Country names are normalised to the names in ..\\kg-a\\countries.xlsx (Info sheet).
"""
import datetime as dt
import io
import re
from pathlib import Path

import pandas as pd
import requests
from lxml import html
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

HERE = Path(__file__).parent
OUT = HERE / "nobel.xlsx"
COUNTRIES = HERE.parent / "kg-a" / "countries.xlsx"
HEADERS = {"User-Agent": "nobel-xlsx-builder/1.0 (educational script)"}
BASE = "https://en.wikipedia.org/wiki/"
URL_COUNTRY = BASE + "List_of_Nobel_laureates_by_country"
URL_LIST = BASE + "List_of_Nobel_laureates"
FIRST_YEAR, LAST_YEAR = 2000, dt.date.today().year
CATEGORIES = ["Physics", "Chemistry", "Physiology or Medicine", "Literature", "Peace", "Economic Sciences"]

# Wikipedia name -> name in countries.xlsx
ALIASES = {
    "Russia/ USSR": "Russia", "Russia and Soviet Union": "Russia", "Myanmar (Burma)": "Myanmar", "Russia": "Russia", "Czechia": "Czech Republic",
    "East Timor": "Timor-Leste", "China, People's Republic of": "China",
    "China, Republic of": "Taiwan", "Congo, Democratic Republic": "Democratic Republic of the Congo",
}


def fetch(url):
    r = requests.get(url, headers=HEADERS, timeout=60)
    r.raise_for_status()
    return r.text


def known_countries():
    wb = load_workbook(COUNTRIES, read_only=True)
    return {r[0] for r in wb["Info"].iter_rows(min_row=2, values_only=True) if r[0]}


def norm_country(name, known, dropped):
    name = re.sub(r"\[[^\]]*\]", "", name).replace("\xa0", " ").strip()
    name = ALIASES.get(name, name)
    if name in known:
        return name
    dropped.add(name)
    return None


def parse_by_country(page, known, dropped):
    """Summary table counts + per-country laureate lists (Name, Category, Year)."""
    tables = pd.read_html(io.StringIO(page))
    summ = next(t for t in tables if t.columns[0] == "Country" and len(t) > 50)
    counts, unclear = {}, set()
    for c, v in zip(summ.iloc[:, 0], summ.iloc[:, 1]):
        if not isinstance(c, str) or not isinstance(v, str):
            continue
        cn = norm_country(c, known, dropped)
        if cn is None:
            continue
        v = re.sub(r"\[[^\]]*\]", "", v).strip()
        if re.fullmatch(r"\d+", v) or re.fullmatch(r"\d+ \(\d+\)", v):
            counts[cn] = counts.get(cn, 0) + int(v.split()[0])
        else:
            unclear.add((cn, v))   # e.g. Taiwan "1–6": not a single number, left blank

    doc = html.fromstring(page.encode("utf-8"))
    rows, cur = [], None
    for el in doc.xpath('//div[@id="mw-content-text"]//*[self::h3 or self::ol]'):
        if el.tag == "h3":
            cur = el.text_content().replace("[edit]", "").strip()
        elif cur:
            for li in el.xpath("./li"):
                txt = re.sub(r"\[[^\]]*\]", "", li.text_content()).replace("*", "").strip()
                m = re.match(r"(.+?),\s*([A-Za-z ]+?),\s*(\d{4})\b", txt)
                if m:
                    rows.append((m.group(1).strip(), int(m.group(3)), m.group(2).strip(), cur))
            cur = None
    return counts, unclear, rows


def main():
    known = known_countries()
    dropped = set()
    page_c = fetch(URL_COUNTRY)
    counts, unclear, raw = parse_by_country(page_c, known, dropped)
    retrieved = dt.datetime.now().strftime("%Y-%m-%d %H:%M")

    by_country = pd.DataFrame(sorted(counts.items(), key=lambda x: (-x[1], x[0])), columns=["Country", "Laureates"])

    # Laureates: from per-country lists, years FIRST_YEAR..today
    seen, lau = set(), []
    for name, year, cat, c in raw:
        cn = norm_country(c, known, dropped)
        if cn is None or not (FIRST_YEAR <= year <= LAST_YEAR):
            continue
        if cat == "Economics":
            cat = "Economic Sciences"
        if (name, year, cat, cn) not in seen:
            seen.add((name, year, cat, cn))
            lau.append((name, year, cat, cn))
    laureates = pd.DataFrame(lau, columns=["Name", "Year", "Category", "Country"]).sort_values(
        ["Year", "Category", "Name", "Country"], ignore_index=True)

    # Cross-check against List_of_Nobel_laureates (year x category grid)
    grid = pd.read_html(io.StringIO(fetch(URL_LIST)))[0]
    grid.columns = [re.sub(r"\s*\[.*", "", str(c)) for c in grid.columns]
    grid = grid[grid["Year"].astype(str).str.fullmatch(r"\d{4}")]
    grid["Year"] = grid["Year"].astype(int)
    missing = []
    for _, r in grid[grid["Year"].between(FIRST_YEAR, LAST_YEAR)].iterrows():
        for cat in CATEGORIES:
            for n in re.split(r";", str(r.get(cat, ""))):
                n = re.sub(r"\[[^\]]*\]|\(\d+\)", "", n).strip()
                if n and n != "—" and not ((laureates.Name.str.contains(re.escape(n.split()[-1]), regex=True)) & (laureates.Year == r["Year"])).any():
                    missing.append((r["Year"], cat, n))

    by_cat = (laureates.drop_duplicates(["Name", "Year", "Category"]).groupby("Category").size()
              .reindex(CATEGORIES).dropna().astype(int).reset_index())
    by_cat.columns = ["Category", "Count"]

    sources = pd.DataFrame([
        ["ByCountry", URL_COUNTRY, retrieved],
        ["Laureates", URL_COUNTRY, retrieved],
        ["Laureates", URL_LIST, retrieved],
        ["ByCategory", URL_COUNTRY, retrieved],
    ], columns=["Sheet", "URL", "Retrieved"])

    sheets = {"ByCountry": (by_country, "tblByCountry"), "Laureates": (laureates, "tblLaureates"),
              "ByCategory": (by_cat, "tblByCategory"), "Sources": (sources, "tblSources")}
    with pd.ExcelWriter(OUT, engine="openpyxl") as xw:
        for s, (df, _) in sheets.items():
            df.to_excel(xw, sheet_name=s, index=False)
    wb = load_workbook(OUT)
    for s, (df, tn) in sheets.items():
        ws = wb[s]
        t = Table(displayName=tn, ref=f"A1:{get_column_letter(df.shape[1])}{len(df) + 1}")
        t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(t)
        for i, col in enumerate(df.columns, 1):
            w = max([len(str(col))] + [len(str(v)) for v in df[col]]) + 2
            ws.column_dimensions[get_column_letter(i)].width = min(w, 70)
        ws.freeze_panes = "A2"
    wb.save(OUT)

    for s, (df, _) in sheets.items():
        print(f"{s}: {len(df)} rows")
    print("Not in countries.xlsx (excluded):", sorted(dropped))
    print("Non-numeric counts (left out of ByCountry):", sorted(unclear))
    print("Grid names (2000+) not found in country lists:", len(missing), missing[:40])


if __name__ == "__main__":
    main()
