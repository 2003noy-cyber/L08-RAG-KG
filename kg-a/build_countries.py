"""Rebuild countries.xlsx from Wikipedia.

Run:  uv run --with pandas --with lxml --with openpyxl --with requests python -X utf8 build_countries.py [output.xlsx]
Default output: countries.xlsx next to this script.
"""
import datetime as dt
import io
import re
import sys
from pathlib import Path

import pandas as pd
import requests
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

HEADERS = {"User-Agent": "countries-xlsx-builder/1.0 (educational script)"}
BASE = "https://en.wikipedia.org/wiki/"
PAGES = {
    "pop": "List_of_countries_and_dependencies_by_population",
    "area": "List_of_countries_and_dependencies_by_area",
    "cont": "List_of_sovereign_states_and_dependent_territories_by_continent",
    "cap": "List_of_national_capitals",
}
CONTINENTS = ["Africa", "Asia", "Europe", "North America", "Oceania", "South America"]
SKIP = {"World", "Earth", "Antarctica"}
# Names used by the continent / area / capitals pages -> name used on the population page
ALIASES = {
    "The Gambia": "Gambia", "Gambia, The": "Gambia", "Bahamas, The": "Bahamas",
    "Congo, Democratic Republic of the": "Democratic Republic of the Congo",
    "Congo, Republic of the": "Republic of the Congo", "Congo": "Republic of the Congo",
    "Korea, North": "North Korea", "Korea, South": "South Korea",
    "East Timor": "Timor-Leste", "United States Virgin Islands": "U.S. Virgin Islands",
    "Falklands": "Falkland Islands", "Guernsey, Bailiwick of": "Guernsey",
    "Åland Islands": "Åland", "Sahrawi Arab Democratic Republic": "Western Sahara",
}
TABLE_NAMES = {"Population": "tblPopulation", "Area": "tblArea", "Info": "tblInfo", "Sources": "tblSources"}


def get_tables(key):
    r = requests.get(BASE + PAGES[key], headers=HEADERS, timeout=60)
    r.raise_for_status()
    return pd.read_html(io.StringIO(r.text))


def clean(s):
    """Strip footnotes and a trailing '(Sovereign)' suffix; None if empty."""
    if not isinstance(s, str):
        return None
    s = re.sub(r"\[[^\]]*\]", "", s).replace("\xa0", " ")
    s = re.sub(r"\s*\((?!Keeling)[^)]*\)\s*$", "", s)
    return s.strip() or None


def num(s):
    if not isinstance(s, str):
        return None
    m = re.match(r"\s*([\d,]+(?:\.\d+)?)", s)
    return float(m.group(1).replace(",", "")) if m else None


def load_population():
    p = get_tables("pop")[0]
    df = pd.DataFrame({
        "Country": p["Location"].map(clean),
        "Population": pd.to_numeric(p["Population"], errors="coerce"),
        "Date": p["Date"].map(lambda x: str(x) if pd.notna(x) else None),
    })
    return df[df.Country.notna() & ~df.Country.isin(SKIP)].drop_duplicates("Country")


def load_area():
    a = get_tables("area")[1]
    raw = a["Country / dependency"]
    df = pd.DataFrame({"Country": raw.map(clean), "Area_km2": a["Total in km2 (mi2)"].map(num)})
    excluded = raw.fillna("").str.contains(
        "Antarctic|Queen Maud|Marie Byrd|Peter I|Ross Dependency|Adélie|Kingdom of")
    return df[~excluded & df.Country.notna() & ~df.Country.isin(SKIP)].drop_duplicates("Country")


def load_continents():
    tables = get_tables("cont")
    rows = []
    for t, continent in zip(tables[1:7], CONTINENTS):
        for v in t.iloc[:, 0]:
            if not isinstance(v, str) or v.startswith("↓") or "See " in v:
                continue
            name = clean(re.split(r"\s[–-]\s", v.replace("\xa0", " "), maxsplit=1)[0])
            if name:
                rows.append((name, continent))
    return pd.DataFrame(rows, columns=["Country", "Continent"]).drop_duplicates("Country")


def load_capitals():
    c = get_tables("cap")[1]
    df = pd.DataFrame({"Country": c["Country/Territory"].map(clean), "Capital": c["City/Town"].map(clean)})
    return df[df.Country.notna()].groupby("Country", as_index=False).first()


def align(df, canon):
    """Rename to canonical names, keep only canonical countries, one row each, in canonical order."""
    df = df[~df.Country.str.contains("→|↑", na=False)].copy()
    df["Country"] = df.Country.replace(ALIASES)
    return df[df.Country.isin(canon)].drop_duplicates("Country").set_index("Country").reindex(canon)


def main(out):
    pop = load_population()
    canon = list(pop.Country)
    p = pop.set_index("Country").reindex(canon)
    a = align(load_area(), canon)
    c = align(load_continents(), canon)
    k = align(load_capitals(), canon)

    today = dt.date.today().isoformat()
    sheets = {
        "Population": pd.DataFrame({"Country": canon, "Population": p.Population.values, "Date": p.Date.values}),
        "Area": pd.DataFrame({"Country": canon, "Area_km2": a.Area_km2.values}),
        "Info": pd.DataFrame({"Country": canon, "Continent": c.Continent.values, "Capital": k.Capital.values}),
        "Sources": pd.DataFrame([
            ("Population", BASE + PAGES["pop"], today),
            ("Area", BASE + PAGES["area"], today),
            ("Info (Continent)", BASE + PAGES["cont"], today),
            ("Info (Capital)", BASE + PAGES["cap"], today),
        ], columns=["Sheet", "URL", "Retrieved"]),
    }

    with pd.ExcelWriter(out, engine="openpyxl") as w:
        for name, df in sheets.items():
            df.to_excel(w, sheet_name=name, index=False)

    wb = load_workbook(out)
    for ws in wb.worksheets:
        ref = f"A1:{get_column_letter(ws.max_column)}{ws.max_row}"
        t = Table(displayName=TABLE_NAMES[ws.title], ref=ref)
        t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(t)
        for i, col in enumerate(ws.columns, 1):
            ws.column_dimensions[get_column_letter(i)].width = min(
                70, max(len(str(x.value or "")) for x in col) + 3)
        ws.freeze_panes = "A2"
    for sheet in ("Population", "Area"):
        for row in wb[sheet].iter_rows(min_row=2, min_col=2, max_col=2):
            row[0].number_format = "#,##0"
    wb.save(out)

    for name, df in sheets.items():
        print(f"{name}: {len(df)} rows")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("countries.xlsx"))
