# Parked / evaluated-not-added sources

Sources evaluated for this catalog that are **not** included, with the reason each
can't currently work as a schema-v3 source. Recorded here so they aren't
re-evaluated from scratch.

## Not added — no schema-deliverable download path
Search/aggregator or reader-only sites with no way for a schema source to fetch an
actual book file or full chapter text.

| Source | Reason |
|---|---|
| vk | Search-only; no download path |
| zlibrary | No usable direct download path |
| annasarchive | Search aggregator; links out, no direct download |
| libgen | No schema-deliverable download |
| oceanofpdf | No clean direct download path |
| ebook3000 | No download path |
| pdfdrive | No download path |
| epubpub | Book is served exploded (no single `.epub` file) and the asset host sits behind Cloudflare |

## Parked — would need engine features the schema doesn't have yet
| Source | Blocker |
|---|---|
| novel80 | Search is a Laravel `POST` needing an `X-XSRF-TOKEN` header derived from a cookie — the schema has no header/cookie mechanism |
| freenovelread | Site search endpoint (`/sch`) returns HTTP 500; a book's text is only reachable by following "Next >" one page at a time with no page index, so it needs next-link chaining support |
