# MugenPage Sources

Source lists for the MugenPage reading app, split by media type. Add one of the
links below in the app — each link loads **only** the sources for that media
type. Use **All sources** if you just want everything in one list.

**All sources:**
https://raw.githubusercontent.com/silverwolf2r/extensions/main/index.min.json

## Books
https://raw.githubusercontent.com/silverwolf2r/extensions/main/books.min.json

## Light Novels
https://raw.githubusercontent.com/silverwolf2r/extensions/main/lightnovel.min.json

## Fan Fiction
https://raw.githubusercontent.com/silverwolf2r/extensions/main/fanfiction.min.json

_(No Fan Fiction sources yet — this list is a placeholder so the link is ready
when sources are added.)_

---

### Adding a source

Drop a schema-v3 source file in `sources/<id>.json` with a `"mediaType"` of
`books`, `lightnovel`, or `fanfiction`, then run `python3 build.py` to
regenerate the index files above. The section links never change — a source
just lands in the list matching its `mediaType`.
