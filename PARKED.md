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

## Not added — poor fit for the app
| Source | Reason |
|---|---|
| wuxiaworld | Search is type-ahead only (you must pick a title from the live dropdown as you type), results have no covers, and free users get only 2 chapters per 23h — too poor an experience to include |

## Removed — site dead or unreachable
Previously in the catalog; dropped after live re-vetting. Recoverable from git if they become reachable again.

| Source | Reason |
|---|---|
| readlightnovel | Origin down — HTTP 522 (Cloudflare can't reach origin) on every endpoint |
| novelbin | Unreachable — persistent empty HTTP 503 (may also be IP-blocking datacenters) |
| boxnovel | Unreachable — origin TLS certificate verification fails |

## Evaluated from nothenrii/extensions (2026-12-20)

Harvested the highest-material sources from `github.com/nothenrii/extensions` (same
schema-v3 format, drop-in). 12 added, 1 dropped.

**Dropped:**

| Source | Reason |
|---|---|
| gravitytales | Dead domain — plain `403 Forbidden` origin refusal (not a Cloudflare challenge) on both homepage and search; the site was folded into Webnovel years ago |

**Added — parse-verified live from here** (search endpoint returns 200 and the configured
selector/JSON path matches real results): `standardebooks` (books), `syosetu` `kakuyomu`
`qimao` `zongheng` (lightnovel).

**Added — reachable but rate-limited from this datacenter** (HTTP 429, not broken; expected
to work from the app's residential IP): `ao3` (fanfiction), `wikisource` (books).

**Added — Cloudflare/JS-blocked from this datacenter, untested** (403 challenge; included on
the rule that a CF block is more likely to work than not in-app, same as our kept
novelfull/royalroad/novelhall): `ffn` `fimfiction` `spacebattles` `sufficientvelocity`
(fanfiction), `novelupdates` (lightnovel).

> **novelupdates caveat:** besides the CF block, its config declares `auth: need: required`
> (login-gated) and the site is a release *aggregator* that links out to other hosts rather
> than hosting chapter text itself. Included per the include-CF rule, but worth testing
> first — if it behaves like wuxiaworld did (poor in-app experience) it's a candidate to drop.
