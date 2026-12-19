Renewables supplied 26.6% of the energy the European Union used in 2025, up from 9.6% in 2004. Half of the EU's electricity now comes from renewable sources (49.9%), but only about a tenth of the energy used in transport (10.4%). The EU's target for 2030 is 42.5%. This dataset gives Eurostat's share of energy from renewable sources, overall and in electricity, heating and cooling, and transport, for the EU and 37 European countries each year since 2004.

## What stands out

- **Sweden gets two-thirds of its energy from renewables** (67% in 2025), the most in the EU, followed by Finland (54%), Latvia (48%) and Denmark (47%); outside the EU, Norway reaches 80%.
- **Belgium is lowest in the EU at 15%**, followed by Slovakia, Ireland, Poland, Czechia and Malta, all under 19%.
- **Heating and cooling has moved slowly**: 28% renewable in 2025, against 12% in 2004.

## Data

- `data/renewable-share.csv`: one row per country and year, 2004 to 2025: the overall share of renewable energy in gross final energy consumption and the shares in electricity, heating and cooling, and transport, all in per cent; for the 27 EU members, the EU total and 10 other European countries.

These are the shares calculated under the EU Renewable Energy Directive, the measure used for national and EU targets. They are not simple shares of supply: biofuels and renewable electricity in transport, for example, can count more than once, and the overall share is of gross final energy consumption (energy delivered to end users, plus network losses). Some non-EU countries have no figure for the latest year. Eurostat revises past years.

## Source and licence

Eurostat, [Share of energy from renewable sources](https://ec.europa.eu/eurostat/databrowser/view/nrg_ind_ren/default/table) (nrg_ind_ren), from its [SDMX API](https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_ind_ren?format=SDMX-CSV). Eurostat data may be reused free of charge with acknowledgement of the source ([copyright notice](https://ec.europa.eu/eurostat/about-us/policies/copyright); Commission Decision 2011/833/EU), and are licensed under Creative Commons Attribution 4.0. Please credit Eurostat.

## Upkeep

Updated annually. Eurostat publishes a new year of data each winter and revises past years; a GitHub Actions job checks weekly, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. The figures quoted above are for 2025.
