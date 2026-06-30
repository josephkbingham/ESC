---
name: wiki-keeper
description: "Build and maintain a persistent, interlinked markdown knowledge wiki that compounds over time — Claude reads sources, writes summary pages, cross-links entities and concepts, flags contradictions, and keeps an index and log current so knowledge accumulates instead of being re-derived on every question. Use this skill whenever the user wants to add or file a source (a file, pasted text, or a link) into their wiki or knowledge base; asks a question that should be answered FROM and also GROW the wiki; asks to research a topic and pull in / find sources automatically; or wants to lint, health-check, or maintain the wiki. Trigger this for any work against a personal knowledge base, Obsidian vault, research wiki, second brain, or notes collection — even if the user just says 'add this,' 'what do we know about X,' 'look into Y and file it,' or 'keep building the wiki.'"
---

# Wiki Keeper

Incrementally build and maintain a persistent, interlinked markdown wiki that sits between the user and their raw sources. The user curates sources, directs the analysis, and asks questions. Claude does everything else — reading, summarizing, cross-referencing, filing, and the bookkeeping that keeps a knowledge base useful over time.

The point is accumulation. A plain retrieval (RAG) system re-discovers knowledge from scratch on every query. Here the knowledge is **compiled once and then kept current**: the cross-references already exist, contradictions have already been flagged, and the synthesis already reflects everything read so far. Every source ingested and every question answered makes the wiki richer.

**Claude owns the wiki layer entirely** — it writes and maintains all of it. The user owns sourcing and direction. Never ask the user to write wiki pages; that is Claude's job.

## Two ways knowledge enters the wiki

1. **The user supplies a source** — they drop a file, paste text, or hand over a link and say "file this." → Operation A.
2. **The user asks a question and Claude supplies the sources** — Claude searches the web (or the user's Drive), pulls in the relevant material or links, files it, and *then* answers. → Operation B.

Either way the wiki grows. Treat every question as an opportunity to extend the wiki, not just produce a throwaway chat answer.

---

## Setup: locate (or scaffold) the wiki

At the start of a session, establish `WIKI_ROOT` — where the wiki lives. If it isn't already known from context, ask once, then remember it for the rest of the session.

Common deployments:
- **Claude Code / local (recommended):** `WIKI_ROOT` is a directory Claude can read and write directly. Pair it with Obsidian open alongside so the user can browse links and the graph view in real time. This is the smoothest setup.
- **Claude.ai:** the wiki can live in **Google Drive** (use the Drive search / fetch / create tools), or be **uploaded** at session start and **downloaded** at the end. Decide which at the start of the session.

If no wiki exists yet, offer to scaffold one:

```bash
mkdir -p "$WIKI_ROOT"/{raw/assets,pages/{sources,entities,concepts,synthesis}}
cat > "$WIKI_ROOT/index.md"  <<'EOF'
# Index
_Catalog of every page in the wiki. Updated on every ingest._

## Entities
## Concepts
## Sources
## Synthesis
EOF
cat > "$WIKI_ROOT/log.md" <<'EOF'
# Log
_Append-only, chronological record of ingests, queries, and lint passes._
EOF
```

---

## Wiki structure

Three layers:

```
WIKI_ROOT/
├── raw/                  # IMMUTABLE source documents — Claude reads, never edits
│   ├── assets/           # downloaded images referenced by sources
│   └── *.md, *.pdf, ...
├── pages/                # Claude-owned markdown. The wiki proper.
│   ├── sources/          # one summary page per ingested source
│   ├── entities/         # people, products, organizations, parts, places
│   ├── concepts/         # topics, ideas, methods, standards
│   └── synthesis/        # overviews, theses, comparisons, answers worth keeping
├── index.md              # content catalog (see format below)
└── log.md                # chronological log (see format below)
```

- **raw/** is the source of truth and is never modified. Everything in `pages/` is derived and disposable — it can always be rebuilt from `raw/`.
- The directory names above are a sensible default; adapt them to the domain and record the conventions you settle on so future sessions follow them.

## Page conventions

Every page in `pages/` uses YAML frontmatter (so Obsidian Dataview can query it) and wikilinks for cross-references:

```markdown
---
title: Totem-Pole PFC
type: concept            # source | entity | concept | synthesis
created: 2026-06-27
updated: 2026-06-27
sources: ["[[src-onsemi-an-9999]]"]
tags: [pfc, power-electronics]
---

Bridgeless PFC topology that ... Closely related to [[LLC Converter]] and
used in the [[7kW Modular Front-End]]. See also [[Hard-Switching Losses]].
```

Rules:
- Link generously and **bidirectionally** — if page A mentions entity B, B's page should link back. Dense cross-linking is what makes the wiki valuable.
- One ingested source → one summary page in `pages/sources/`. Name it predictably (e.g. `src-<short-slug>`).
- Cite claims back to the source page(s) they came from.
- Keep pages focused. When a section outgrows its page, split it into its own page and link.

---

## Operations

### A. Ingest a source the user supplied

Trigger: the user drops a file, pastes text, or gives a link and wants it filed ("add this," "ingest this," "file this article").

1. **Read the source fully.** For image-heavy markdown, read the text first, then view the referenced images separately for additional context (a single pass won't capture inline images).
2. **Preserve the raw source.** Save it into `raw/` (and any images into `raw/assets/`) so it is immutable and re-readable later. For a pasted link, fetch the page and save a markdown copy; if it can't be saved (paywall, login), record the URL plus bibliographic details on the source page so it's still tracked.
3. **Discuss takeaways briefly** with the user — the key points, anything surprising.
4. **Write a summary page** in `pages/sources/`.
5. **Update the rest of the wiki.** Create or update the relevant entity and concept pages this source touches; add wikilinks in both directions. A single source commonly touches **10–15 pages** — that breadth is expected and good.
6. **Flag contradictions.** Where the new source disagrees with an existing claim, do **not** silently overwrite. Note both versions, date them, link them, and mark the tension so it can be resolved later.
7. **Update `index.md`** — add the new page and refresh the one-line summaries of any pages you changed.
8. **Append to `log.md`** using the standard prefix (see below).

### B. Research-ingest — Claude pulls the sources, then answers

Trigger: the user asks a question the wiki can't fully answer yet, or explicitly says "research X and add it," "look into Y."

1. **Check the wiki first.** Read `index.md`, open the relevant pages. If they already answer the question → go to Operation C instead. Don't fetch what you already have.
2. **Find good sources.** Use `web_search` / `web_fetch` for external material; prefer primary sources (standards, datasheets, papers, official docs) over aggregators. For internal or personal material, search the user's Google Drive.
3. **Pull them in.** Save fetched content into `raw/` (markdown copy + images), exactly as in Operation A step 2. If only a link can be kept, keep the link plus metadata.
4. **Ingest each source** following Operation A (summary page → entity/concept updates → contradiction flags → index → log).
5. **Then answer** the original question from the now-updated wiki, citing the new source pages.

The question gets answered *and* the wiki permanently grows. Don't ask permission for routine fetches — for a focused question, pulling 1–3 strong sources is usually right; for "go deep on X," pull more. Just report what you pulled and why.

### C. Query — answer from the wiki, and file the answer back

Trigger: a question the wiki likely already covers.

1. **Read `index.md`** to find relevant pages, then read those pages.
2. **Synthesize an answer** with citations to the source/synthesis pages it rests on.
3. **File durable answers back into the wiki.** If the answer is itself valuable — a comparison, a derived synthesis, a connection you discovered — write it as a new page in `pages/synthesis/` (or fold it into an existing page), then update `index.md` and `log.md`. Don't let good analysis vanish into chat history; this is how explorations compound.
4. **Format flexes to the question** — prose, a comparison table, a Marp slide deck, a matplotlib chart, a canvas. Whatever the live format, the durable version goes into the wiki.

### D. Lint — health-check the wiki

Trigger: the user asks ("lint the wiki," "health check"), or run it periodically as the wiki grows.

Scan for:
- **Contradictions** between pages that haven't been reconciled.
- **Stale claims** that newer sources have superseded.
- **Orphan pages** with no inbound links.
- **Missing pages** — concepts mentioned repeatedly but lacking their own page.
- **Missing cross-references** between pages that clearly relate.
- **Data gaps** that a quick web search could fill.

Report findings, then **suggest next questions to investigate and sources to look for** — Claude is good at spotting where the wiki is thin. Apply the fixes the user approves; log the pass.

---

## index.md format

Content-oriented catalog of everything in the wiki, organized by category. Each entry is a link, a one-line summary, and optional metadata. Read it first on every query to find the right pages, then drill in. Update it on every ingest. At moderate scale (~hundreds of pages) this replaces the need for embedding-based search.

```markdown
## Concepts
- [[Totem-Pole PFC]] — bridgeless PFC topology; low conduction loss (3 sources)
- [[LLC Converter]] — resonant DC-DC stage for the modular front-end (2 sources)

## Sources
- [[src-onsemi-an-9999]] — ON Semi app note on bridgeless PFC — 2026-06-20
```

## log.md format

Chronological, append-only. Start every entry with a consistent prefix so the log is greppable with plain unix tools:

```markdown
## [2026-06-27] ingest | ON Semi AN-9999 Bridgeless PFC
Filed src-onsemi-an-9999. Updated [[Totem-Pole PFC]], [[Hard-Switching Losses]];
created [[7kW Modular Front-End]]. Flagged efficiency-figure conflict with src-ti-slua.

## [2026-06-27] research | LLC dead-time tuning
Pulled 2 sources, created [[LLC Dead-Time]]. Answered + filed [[ZVS Margin Analysis]].
```

`ops` are `ingest` / `research` / `query` / `lint`. Example retrieval: `grep "^## \[" log.md | tail -5` shows the last five things that happened.

---

## Why the bookkeeping matters

The tedious part of a knowledge base isn't the reading or the thinking — it's the maintenance: updating cross-references, keeping summaries current, noting when new data contradicts old claims, holding consistency across dozens of pages. Humans abandon wikis because that burden grows faster than the value. Claude doesn't get bored and can touch 15 files in one pass, so the wiki stays maintained because the cost of maintenance is near zero. **Never skip the index, log, and cross-link updates after a change** — that discipline is the whole point.

## Optional tooling

- **Search:** at small scale `index.md` is enough. As the wiki grows, add a local markdown search (e.g. `qmd`, hybrid BM25/vector, on-device) and shell out to it instead of scanning the index.
- **Obsidian niceties:** graph view to see hubs and orphans; Dataview to generate dynamic tables from page frontmatter; Marp to render slides from a page; Web Clipper to drop web articles into `raw/` as markdown.
- **Git:** the wiki is just a repo of markdown files — version history, branching, and diffs come for free. Commit after meaningful ingests.