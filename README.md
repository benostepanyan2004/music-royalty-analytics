# Music Royalty Analytics

Analysis of 33 monthly royalty statements (Jan 2024 – Sep 2026) from a music distribution company: 22 singles, 10 artists, YouTube Content ID plus 32 streaming and social platforms (DSPs).

Python cleans and checks the raw statements; a Power BI dashboard shows where the revenue comes from.

**Tools:** Python (pandas), Jupyter, Power BI (DAX).

## About Dataset

### Data Confidentiality & Modifications

To protect confidentiality, the original dataset was modified as follows:

- **ISRC and UPC codes** were removed.
- **The number of artists and releases** was reduced.
- **Revenue values** were adjusted using a scaling factor.

## Data preparation

1. **Parsing.** Python parsers combine 33 YouTube and 33 DSP monthly statements into one dataset per source. DSP statements come in two formats (the format changed in July 2026), and both are parsed. Each parser checks that row counts and revenue totals match the original files.
2. **Data quality checks.** Two notebooks review the combined data: column types, missing values, negative and zero revenue, duplicate rows, artists and tracks vs the catalog reference, platforms, country codes, rows and revenue per month.
3. **Cleaning.** A cleaning script fills missing track IDs from the catalog reference, unifies artist names using the catalog reference, maps 46 platform names from the reports to 32 partners, labels missing countries as Unknown and removes zero-revenue rows. The script checks that total revenue stays the same after cleaning.

## Key findings

1. **Dependence on a single channel is growing.** Content ID's share of net revenue rose from 79.7% (2024) to 90.5% (2025) and 96.1% (2026 YTD). Almost the whole business relies on YouTube: any change in its policy or a lost Content ID claim hits all of the revenue.
2. **High concentration: the catalog is effectively 7 tracks.** "Belly Dancer" brings 58.9% of all revenue, and the top 7 tracks bring 95.8%. The other 15 tracks together bring about 4%.
3. **No new releases: revenue relies on an aging catalog.** The frontline share fell from 96% (2024) to 46% (2025) and about 0% (2026 YTD). Only one track was released after August 2024. A likely cause of the 2025 decline: the hits are getting older, and nothing replaces them.
4. **The 2025 decline comes from ads, not subscriptions.** Ad-supported Content ID revenue fell from about $9.6K (2024) to $5.7K (2025) and $3.3K (2026 YTD), while YouTube Premium stayed stable: about $3.3K, $2.5K and $2.9K. That is why the Premium share grew to 47%: ad revenue fell, subscription revenue did not. A likely cause is fewer views of the videos.

Jun–Sep 2026 is a wind-down period: the contract ended and the catalog moved to a new distributor. These months are highlighted on the charts and are not compared directly with earlier ones.

## Dashboard

The dashboard has three pages. Every page has the same header:

- **Period** — 2024, 2025 or 2026 YTD; nothing selected = all time.
- **Artist** — one artist or all.
- **Page navigator** — switches between the pages.

The Period and Artist slicers are synced: a selection on one page applies to all pages.

### Data model

![Data model](images/data_model.png)

### Overview

![Overview](images/overview.png)

**Key metrics** (all time):

- **Net revenue:** $31.77K, with the period and the number of statements.
- **Avg per month:** $962.81. When a year is selected, the card compares it with the previous year.
- **Content ID share:** 86.1%.
- **Top track share:** 58.9%, with the track name.

**Visualizations:**

- **Monthly net revenue by stream** — revenue per statement month, split into Content ID, audio streaming, social & video and other; the line is the 3-month moving average of the total.
- **Revenue mix** — each stream's share of net revenue for the selected period. Below it, Content ID revenue split into ad-supported views and YouTube Premium (subscription).
- **Frontline vs catalog** — monthly revenue from releases in their first 18 months (frontline) vs older releases (catalog). A track moves from frontline to catalog 18 months after its release date.
- **Releases by revenue** — the top 8 releases for the selected period, with each one's share of total revenue.

### Artists & Tracks

![Artists & Tracks](images/artists_tracks.png)

**Visualizations:**

- **Artist statement** — a table with one row per artist: earning tracks, net revenue, share of total, Content ID and DSP revenue, change vs the previous year (green ▲ / red ▼) and a monthly trend sparkline.
- **Track ranking & concentration** — all 22 tracks ranked by revenue, with release date, share of total and cumulative share.

### Stores & Territories

DSP revenue only: YouTube Content ID reports have no store or country.

![Stores & Territories](images/stores_territories.png)

**Key metrics** (all time):

- **DSP net revenue:** $4,405, 13.9% of net revenue.
- **Stores:** 32 DSP partners with revenue in the period.
- **Territories:** 237 countries with DSP revenue in the period.

**Visualizations:**

- **Top DSP stores** — the top 10 stores by DSP revenue, with each one's share of all DSP revenue; the color shows the store type (audio streaming or social & video).
- **Top territories** — the top 10 countries by DSP revenue, with each one's share of all DSP revenue.

## Project files

- **Parsing:** [`src/parse_youtube.py`](src/parse_youtube.py), [`src/parse_dsp.py`](src/parse_dsp.py)
- **Notebooks:** [`notebooks/01_youtube_data_quality.ipynb`](notebooks/01_youtube_data_quality.ipynb), [`notebooks/02_dsp_data_quality.ipynb`](notebooks/02_dsp_data_quality.ipynb)
- **Cleaning:** [`src/clean_data.py`](src/clean_data.py)

Raw statements, processed data and the `.pbix` file are not included in the repository.
