# Track 3 Day 12 — Three AI-First Product Proofs

Date: 2026-12-30. Country cycle continues from day 11: Italy, Spain, Netherlands.

## Products

### 1. GRIDMIX — Italy electricity production mix dashboard
- Industry: Renewable Energy
- Country: Italy
- Pricing: EUR 149 per month (annual EUR 1,490)
- Dataset: IEA Monthly Electricity Statistics (Kaggle `ccanb23/iea-monthly-electricity-statistics`, file `data.csv`), filtered to COUNTRY == 'Italy', years 2010-2022. Source timestamp: dataset last updated 2023-03-22. Local file: `data/italy_electricity.csv.gz` (stratified sample, 333 rows from the 3,996-row IEA Italy extract).
- Key insight: Italy renewable share of net electricity production moved from 23.7% (2010) to 33.3% (2022); peak renewable year 2021.
- Code: `gridmix/analyze.py`. Tests: `tests/test_gridmix.py` (6 tests).

### 2. PRICEPULSE — Spain electricity market dashboard
- Industry: Utilities and Power
- Country: Spain
- Pricing: EUR 199 per month (annual EUR 1,990)
- Dataset: Spanish Electricity Market: Demand, Gen. & Price (Kaggle `manualrg/spanish-electricity-market-demand-gen-price`, file `spain_energy_market.csv`), 2014-2018 daily. Source timestamp: dataset last updated 2019-03-12. Local file: `data/spain_energy_market.csv.gz` (stratified sample, 1,321 rows from the 40,212-row Spanish market extract).
- Key insight: Average daily demand 28,150 MWh; peak demand 33,375 MWh; average spot price 47.13 EUR/MWh (January 2014-2018 sample).
- Code: `pricepulse/analyze.py`. Tests: `tests/test_pricepulse.py` (8 tests).

### 3. PORTFLOW — global container port throughput dashboard (Netherlands focus)
- Industry: Ports and Logistics
- Country: Netherlands
- Pricing: EUR 129 per month (annual EUR 1,290)
- Dataset: World's Largest Container Ports (Kaggle `dsfoxx/worlds-largest-container-ports`, file `ports.csv`), top 50 ports by TEU. Source timestamp: dataset last updated 2026-07-12. Local file: `data/ports.csv.gz` (50 rows).
- Key insight: Rotterdam ranks 11th globally with 14.2M TEU and 2.7% year-over-year growth; the top 10 ports hold 50.4% of top-50 throughput.
- Code: `portflow/analyze.py`. Tests: `tests/test_portflow.py` (8 tests).

## Run tests

```
python -m pytest -q
```

Expected: 22 passed.

## FDC creative asset references (visual specs, no live link)

- GRIDMIX: 16:9 hero, dark blue gradient background, layered area chart showing hydro/wind/solar/geothermal stacked over 2010-2022, white labels, no live link.
- PRICEPULSE: 16:9 hero, split layout, left line chart of daily spot price, right stacked bars of generation mix, amber and teal palette, no live link.
- PORTFLOW: 16:9 hero, world map with top 50 ports as sized dots, Rotterdam highlighted in orange, navy background, no live link.

## GTM

- GRIDMIX: buyer = Italian renewable asset manager; channel = LinkedIn + direct email; first outreach: "We built a free Italy electricity mix dashboard from IEA data (2010-2022). Happy to share the link and hear what metrics you track."
- PRICEPULSE: buyer = Spanish utility trading desk; channel = LinkedIn + direct email; first outreach: "We put Spain's daily demand, generation mix and spot price (2014-2018) into one dashboard. Want a copy?"
- PORTFLOW: buyer = Rotterdam port logistics planner; channel = LinkedIn + direct email; first outreach: "We ranked the world's top 50 container ports by TEU, with Rotterdam at #11. Want the table?"

Saved skill applied: ponytail (kept each product to one dashboard plus tests).
Thinking skills used (per product): First-principles, Systems, Data-driven, Constraint analysis, Trade-off prioritisation.
MCPs used: GitHub, Kaggle, Tavily, Notion, Google Sheets, Linear, Jira, Slack. Not used: Gmail, Google Drive, Canva, Gumroad, Whop, HubSpot, Firecrawl, Google Docs, Google Calendar, Google Tasks, Discord, Figma, Instagram, LinkedIn, Reddit, YouTube, Nasa, Neon, Roboflow, Sentry, Grafana, PostHog, Outlook, Hugging Face, Adafruit IO, Docker Hub, GitLab, Jira already used. (Reason: not needed for code/test delivery this day.)
