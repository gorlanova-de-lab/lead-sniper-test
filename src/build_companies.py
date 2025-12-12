import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")
RAW_DIR = DATA_DIR / "raw"

def build_seed_from_marketing_tech() -> pd.DataFrame:
    URLS = [
        ("https://marketing-tech.ru/company_tags/full-cycle/", "FULL_CYCLE"),
        ("https://marketing-tech.ru/company_tags/btl/", "BTL"),
    ]
    dfs = []
    for url, tag in URLS:
        tables = pd.read_html(url)
        df = tables[0].copy()
        df["segment_tag"] = tag
        df["source"] = "marketing-tech"
        dfs.append(df)

    seed = pd.concat(dfs, ignore_index=True)
    seed = seed.rename(columns={"Наименование": "raw_name"})
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    seed.to_csv(RAW_DIR / "seed_marketing_tech_combined.csv", index=False)
    return seed

def build_companies() -> pd.DataFrame:
    build_seed_from_marketing_tech()
    df = pd.read_excel(DATA_DIR / "companies_manual_enrichment.xlsx")
    df_big = df[df["revenue"] >= 200_000_000].copy()
    return df_big
