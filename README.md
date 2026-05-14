# LA County Prospects CRM

A lightweight Flask + SQLite CRM I built to manage cold outreach for my web design business. It pulls public Fictitious Business Name (FBN) filings from LA County's open data portal, filters them down to qualified leads, and tracks my outreach with a timestamped call log.

## Why I built it

I run a web design service and needed a steady stream of fresh, qualified leads to cold call. LA County publishes every new business filing publicly, but the dataset is 238,000+ rows and unusable as-is. This tool turns it into a focused call list.

## What it does

- Ingests the LA County FBN dataset (CSV, 238,384 rows)
- Filters down to recent, individually-owned businesses in LA County zip codes (currently ~11,000 prospects)
- Stores them in a local SQLite database
- Serves a Flask dashboard for tracking outreach:
  - Append-only call log with auto-timestamps
  - Mark leads as "dead" — they fade to the bottom of the list, highlighted in red, but data is preserved
  - Sort, view, and manage 11k+ prospects in one place

## Tech stack

- **Python 3** — data processing and backend
- **Flask** — web framework, organized with Blueprints
- **SQLite** — embedded database, no server needed
- **Jinja2** — HTML templating
- **Vanilla HTML/CSS** — no frontend frameworks

## Project structure