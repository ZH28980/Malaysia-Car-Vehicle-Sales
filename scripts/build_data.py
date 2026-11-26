"""Download JPJ car registration files from data.gov.my and aggregate to docs/data.json."""
import io, json, sys, datetime, requests, pandas as pd
BASE = "https://storage.data.gov.my/transportation/cars_{y}.parquet"
FIRST = 2007

def fuel(x):
    x = str(x).lower()
    return "Hybrid" if "hybrid" in x else "BEV" if x == "electric" else "Diesel" if "diesel" in x else "Petrol"

def agg(df, year):
    df = df.rename(columns=str.lower)
    dcol = "date_reg" if "date_reg" in df.columns else "date"
    d = pd.to_datetime(df[dcol])
    out = pd.DataFrame({"y": d.dt.year, "m": d.dt.month,
                        "b": df["maker"].astype(str).str.upper().str.strip(),
                        "f": df["fuel"].map(fuel)})
    out = out[out.y == year]
    g = out.groupby(["y", "m", "b", "f"]).size().reset_index(name="n")
    return g.values.tolist()

def main():
    rows, today = [], datetime.date.today()
    for y in range(FIRST, today.year + 1):
        r = requests.get(BASE.format(y=y), timeout=300)
        if r.status_code != 200:
            print(f"skip {y}: HTTP {r.status_code}"); continue
        df = pd.read_parquet(io.BytesIO(r.content))
        rows += agg(df, y); print(y, len(df))
    if not rows: sys.exit("no data downloaded")
    rows = [[int(a), int(b), c, d, int(e)] for a, b, c, d, e in rows]
    last = max(rows, key=lambda r: (r[0], r[1]))
    json.dump({"updated": today.isoformat(), "maxY": last[0], "maxM": last[1], "rows": rows},
              open("docs/data.json", "w"), separators=(",", ":"))
    print("rows", len(rows))

if __name__ == "__main__": main()
