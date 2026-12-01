"""Stáhne kurzy ČNB za aktuální rok (v lednu i za minulý) a uloží je do kurzy.json.

Spouští ho GitHub Actions každý pracovní den (.github/workflows/kurzy.yml).
Formát kurzy.json: {"RRRR-MM-DD": {"EUR": 24.36, "CHF": ..., "GBP": ..., "PLN": ..., "USD": ..., "HUF100": ...}}
"""
import datetime
import json
import os
import urllib.request

URL = "https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/rok.txt?rok={}"
COLS = {"1 EUR": "EUR", "1 CHF": "CHF", "1 GBP": "GBP", "1 PLN": "PLN", "1 USD": "USD", "100 HUF": "HUF100"}
PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kurzy.json")


def load():
    try:
        with open(PATH, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def fetch_year(year):
    req = urllib.request.Request(URL.format(year), headers={"User-Agent": "diety-ridicu-kurzy"})
    text = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", errors="replace")
    out, cols = {}, None
    for line in text.splitlines():
        parts = [p.strip() for p in line.split("|")]
        if not parts or not parts[0]:
            continue
        if parts[0] == "Datum":  # hlavička se v roce může změnit, proto ji čteme pokaždé
            cols = parts
            continue
        if not cols:
            continue
        try:
            d, m, y = parts[0].split(".")
            key = f"{int(y):04d}-{int(m):02d}-{int(d):02d}"
        except ValueError:
            continue
        rates = {}
        for i, name in enumerate(cols):
            if name in COLS and i < len(parts) and parts[i]:
                rates[COLS[name]] = round(float(parts[i].replace(",", ".")), 4)
        if "EUR" in rates:
            out[key] = rates
    return out


def main():
    data = load()
    today = datetime.date.today()
    years = [today.year] + ([today.year - 1] if today.month == 1 else [])
    for y in years:
        data.update(fetch_year(y))
    cut = f"{today.year - 2}-01-01"
    keys = sorted(k for k in data if k >= cut)
    body = ",\n".join(f'"{k}":{json.dumps(data[k], sort_keys=True)}' for k in keys)
    with open(PATH, "w", encoding="utf-8") as f:
        f.write("{\n" + body + "\n}\n")
    print(f"kurzy.json: {len(keys)} dnů, poslední {keys[-1] if keys else '-'}")


if __name__ == "__main__":
    main()
