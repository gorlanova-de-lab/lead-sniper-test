from src.build_companies import build_companies

if __name__ == "__main__":
    df = build_companies()
    df.to_csv("data/companies.csv", index=False)
    print("Saved data/companies.csv:", len(df), "rows")
