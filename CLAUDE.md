# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a Node.js web scraper template designed to run on [Morph](https://morph.io), a platform for hosting and scheduling scrapers. The scraper fetches live coconut price quotes from `calconut.com` and stores them in a local SQLite database.

## Running the Scraper

```bash
npm install
node scraper.js
```

There is no build step, no test suite, and no lint configuration. The scraper runs end-to-end with a single `node scraper.js` invocation.

## Architecture

The entire scraper lives in `scraper.js` and follows a straightforward sequential pattern:

1. **`initDatabase`** — opens (or creates) `data.sqlite` and ensures the `data` table exists.
2. **`run`** — passed as a callback to `initDatabase`; fetches the target page and drives the rest of the flow.
3. **`fetchPage`** — wraps `request` in a callback-style HTTP GET.
4. Inside the `run` callback, `cheerio` is used to parse the HTML and select `div.precios-body span.p-name` elements; each text value is written via `updateRow`.
5. **`readRows`** — reads back all stored rows and logs them; called after inserts complete.
6. The database is closed after all rows are read.

Dependencies: `cheerio` (HTML parsing), `request` (HTTP), `sqlite3` (persistence).

## Morph.io Integration

Morph persists `data.sqlite` between scraper runs (it is listed in `.gitignore` so it is never committed). When the scraper runs again, it inserts new rows into the existing table — there is no deduplication or upsert logic in the current template.
