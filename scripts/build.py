"""Build the share of energy from renewable sources by European country, from Eurostat dataset nrg_ind_ren
(Share of energy from renewable sources, as defined by the EU Renewable Energy Directive).
Source: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_ind_ren?format=SDMX-CSV

Writes data/renewable-share.csv: one row per country and year, with the overall share and the shares in
electricity, heating and cooling, and transport. Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_ind_ren?format=SDMX-CSV"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
MEASURES = {"REN": "renewable_share_pct", "REN_ELC": "electricity_pct", "REN_HEAT_CL": "heating_cooling_pct", "REN_TRA": "transport_pct"}
NAMES = {"EU27_2020": "European Union (27)", "AL": "Albania", "AT": "Austria", "BA": "Bosnia and Herzegovina", "BE": "Belgium",
         "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "EE": "Estonia", "EL": "Greece",
         "ES": "Spain", "FI": "Finland", "FR": "France", "GE": "Georgia", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland",
         "IS": "Iceland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg", "LV": "Latvia", "MD": "Moldova", "ME": "Montenegro",
         "MK": "North Macedonia", "MT": "Malta", "NL": "Netherlands", "NO": "Norway", "PL": "Poland", "PT": "Portugal",
         "RO": "Romania", "RS": "Serbia", "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia", "XK": "Kosovo", "UA": "Ukraine", "UK": "United Kingdom", "TR": "Türkiye"}
EU27 = {"AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"}


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    rows = list(csv.DictReader(io.StringIO(urllib.request.urlopen(req, timeout=120).read().decode("utf-8-sig"))))
    out = {}
    for r in rows:
        col = MEASURES.get(r["nrg_bal"])
        if not col or r["freq"] != "A" or r["unit"] != "PC":
            continue
        geo = r["geo"]
        assert geo in NAMES, f"unknown geo code {geo}"
        out.setdefault((geo, r["TIME_PERIOD"]), {})[col] = r["OBS_VALUE"]
    assert len(out) > 700, len(out)
    lines = sorted(out.items(), key=lambda kv: (kv[0][0] != "EU27_2020", NAMES[kv[0][0]], kv[0][1]))
    with open(ROOT / "data" / "renewable-share.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["country", "code", "eu_member", "year", *MEASURES.values()])
        for (geo, y), v in lines:
            w.writerow([NAMES[geo], geo, "aggregate" if geo == "EU27_2020" else ("yes" if geo in EU27 else "no"), y, *(v.get(c, "") for c in MEASURES.values())])
    print(f"{len(lines)} rows, {min(k[1] for k in out)}-{max(k[1] for k in out)}, {len({k[0] for k in out})} areas")


if __name__ == "__main__":
    main()
