# Where the numbers come from

Search volume, difficulty, intent and "who ranks today" must come from a keyword tool. Look for the tools in this sequence, and use the first tool that works. In one line, tell the student which tool you use. In the brief, put the tool, country and month with every number.

## 1. Ahrefs

Look for Ahrefs tools in the session. They have names such as `keywords-explorer-overview`, `keywords-explorer-matching-terms`, `keywords-explorer-search-suggestions`, `serp-overview` and `site-explorer-organic-keywords`. Read its `doc` tool before the first call. Ahrefs is part of the subscription of the student, so lookups have no extra cost. The plan has a limit on rows for each request. Thus ask for the top 50–100 rows, not all rows.

The most useful calls:

- **Keyword overview** for a list of candidates: volume, difficulty, intent and clicks, for one country at a time.
- **Matching terms** with a question filter (`how`, `what`, `why`, `can`, `is`, `does`): the questions that people search.
- **Search suggestions**: autocomplete around the primary term.
- **SERP overview** for a question: who ranks today, and if an AI Overview shows.
- **Organic keywords** of the domain of a competitor: the terms that the competitor already ranks for.
- If Google Search Console is connected to Ahrefs, the `gsc-*` tools give the queries of the live page.

## 2. DataForSEO

Look for DataForSEO tools (`api_request`, `docs_search`, `docs_index`). The student pays for each call, about one cent or less for each lookup. A full run of this step costs a few dollars at most. Before you call an endpoint, use its docs tool to make sure that the endpoint is correct.

The most useful endpoints:

- `/v3/dataforseo_labs/google/keyword_suggestions/live` and `/v3/dataforseo_labs/google/related_keywords/live`: candidates with volume, difficulty, intent and a 12-month trend. Set `limit` to 20–50. `order_by: ["keyword_info.search_volume,desc"]` works on `keyword_suggestions` only. `related_keywords` does not accept it.
- `/v3/dataforseo_labs/google/bulk_keyword_difficulty/live` and `/v3/keywords_data/google_ads/search_volume/live`: numbers for a list of candidates that you already have. These two endpoints do not give intent. For intent on a known list, use `/v3/dataforseo_labs/google/search_intent/live`.
- `/v3/serp/google/organic/live/advanced`: who ranks for a question, People Also Ask, and if an AI Overview shows.
- `/v3/dataforseo_labs/google/ranked_keywords/live` for the domain of a competitor: the terms that the competitor ranks for.
- `location_code` 2840 is the United States. Look up the market of the student in the docs. `language_code` "en".

DataForSEO sometimes gives the same volume for variants that are almost identical. Its language detection is not reliable. Treat the numbers as estimates, and tell the student this.

The People Also Ask entries in SERP responses often come back without their answer text. In this case, read the shape of the answer from the organic result next to them.

A `40101` error is temporary. Try again one time. The retry does not count against the budget.

The MCP response does not show the cost of each call. If the student asks what a run cost, give the published rate ("about a cent per lookup"). Then point them to their DataForSEO dashboard for the exact value.

## 3. Another tool

All other connected keyword sources count: Semrush, Similarweb, Google Search Console, Google Ads keyword planner, or a CSV export that the student put in `landing/research/data/`. Use the data that the tool gives, and write which columns it cannot fill.

For a live page, Search Console is the best source, because it shows the queries that already give the page impressions. Ask for it when the stage is live or launched. A CSV export of the last 3 months is sufficient.

## 4. Nothing connected

Tell the student this, in a few lines:

> No keyword tool is connected, so I cannot see search volumes or who ranks today. You have two options:
> - **DataForSEO**: you pay for each lookup, about one cent each. Put the $50 minimum into an account at app.dataforseo.com (the money does not expire). Then add their MCP server to this agent. A full run of this step costs a few dollars.
> - **Ahrefs**: $129/month or more, and their MCP server is included. This is a good choice if you will continue to do SEO work.
>
> Or we can continue without numbers. Then I will make the list from the words of your customers, from autocomplete and from the questions in the search results. I will mark the volumes as unknown. Which option do you want?

If the student continues without a tool:

- Use a web search for autocomplete and People Also Ask.
- Write "no data" in every number column.
- Write "not checked" in the AI Overview column.
- Put "No keyword tool: volumes unknown" under **Based on**.
- If a question shows only in usual web results, mark it **asked**, not **searched**. A question is **searched** only if a question list, People Also Ask or autocomplete shows it.
- Do not guess volumes.

## Rules for every tool

- Use one country at a time. Use the country where the page brief or `product.md` says that the customers are. Use the United States only if no file gives a country, and tell the student that you did this.
- Write the month of the data. Volumes are 12-month averages and they change. The brief tells when to refresh them.
- For each product, use 10–25 calls in total for keywords and questions. Look up lists, not one keyword at a time. One call can contain 20–50 keywords.
- Do not paste raw API output into the brief. Copy the numbers into the tables.
