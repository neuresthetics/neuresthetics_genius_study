# people/

One file per person: `people/<shard>/<id>.md`.

- **id**: from `data/roster/person_ids.csv`. ASCII, lowercase, family name first (`newton-isaac`). Frozen once the file exists.
- **shard**: the first character of the id. Two reasons: the GitHub web view lists at most 1,000 entries per folder, and the roster has 1,380 people. The shard can always be worked out from the id.
- **format**: Markdown with YAML front matter, following `schema/person.schema.json`. Start from `templates/person.template.md`.

Files are added one person per run (`docs/RUNBOOK.md`). Not every roster person has a file yet. `reports/coverage.md` shows which do.

| file | status |
|---|---|
| [`a/aquinas-thomas.md`](a/aquinas-thomas.md) | draft, unreviewed |
| [`f/faraday-michael.md`](f/faraday-michael.md) | worked example, unreviewed |
| [`g/godel-kurt.md`](g/godel-kurt.md) | draft, unreviewed |
| [`i/ibn-sina.md`](i/ibn-sina.md) | draft, unreviewed |
| [`m/maxwell-james-clerk.md`](m/maxwell-james-clerk.md) | draft, unreviewed |
| [`n/newton-isaac.md`](n/newton-isaac.md) | draft, unreviewed |

Validate:

```bash
python scripts/validate_people.py              # all files
python scripts/validate_people.py people/f/faraday-michael.md
```

Rules that matter most:

- Every filled fact has a certainty, a citation with a locator, and a how_known note.
- `contribution.primary_domain` is the exception: a Lane A craft label from the allowlist in CODING_GUIDE §8. No certainty, no cites, and not an LIO score. A person file must use an allowlist value.
- `contribution.era_bucket` is the exception: a coarse band for when the main work landed, from the allowlist in CODING_GUIDE §8. No certainty, no cites, and not an LIO score. It is not `basics.era_bucket` (the P2 claim). A person file must use an allowlist value.
- Unresearched fields say `TODO`.
- The worldview is the *adult working* worldview. Heritage is context only.
- Lane B fields are a labeled belief model, not findings.
- No Wikipedia citations, and no invented facts.

`religion_conformity` (schema 1.4) is Lane A: a public affiliation, a documented dissent risk, and a documented gap. It is not an LIO score and it does not say what anyone inwardly believed. Rules and thresholds are in CODING_GUIDE §8. `unknown` is the honest value when the file is thin.
