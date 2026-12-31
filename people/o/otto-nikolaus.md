---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Deutsche Biographie entry. It lists Konfession evangelisch. That is a confession label, not a sentence of his on God. A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the engine is a device (P33). Would not plot. Draft, not reviewed."}

identity:
  id: otto-nikolaus
  display_name: "Nikolaus Otto"
  roster:
    canonical_name: "Nikolaus Otto"
    rank: 366
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: engineering
    field_bucket: invention / engineering
  full_name: {value: "Nikolaus August Otto", certainty: 0.7, cites: [{source: S1, locator: "Nikolaus August Otto"}], how_known: "The Britannica Kids article. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1832-06-10", certainty: 0.7, cites: [{source: S1, locator: "June 10, 1832"}], how_known: "The Britannica Kids article. One source."}
    place: {value: "Holzhausen, Nassau, Germany", modern_name: "Holzhausen, Germany", polity_then: "Duchy of Nassau", certainty: 0.7, cites: [{source: S1, locator: "Holzhausen, Nassau"}], how_known: "The article. One source."}
  death:
    date: {value: "1891-01-26", certainty: 0.7, cites: [{source: S1, locator: "January 26, 1891"}], how_known: "The article. One source."}
    place: {value: "Cologne", modern_name: "Cologne, Germany", certainty: 0.7, cites: [{source: S1, locator: "Cologne"}], how_known: "The article. One source."}
  first_lasting_contribution_year: {value: 1876, certainty: 0.7, cites: [{source: S1, locator: "1876"}], how_known: "The article says that in 1876 he built the four-stroke engine. The 1861 gasoline engine is named as earlier, and the four-stroke engine is the lasting contribution the article leads with."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1876"}], how_known: "1876 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Germany"}], how_known: "Germany is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Cologne"}], how_known: "Cologne. Germany is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [German], certainty: 0.5, cites: [{source: S1, locator: "Germany"}], how_known: "Inferred from the country. The article does not name the language of the patents."}
  occupations: {value: ["engineer", "inventor"], certainty: 0.7, cites: [{source: S1, locator: "engineer"}], how_known: "The article."}

contribution:
  primary_domain: engineering
  era_bucket: 19c
  fields: {value: ["internal-combustion engine", "four-stroke cycle"], certainty: 0.7, cites: [{source: S1, locator: "1876"}, {source: S1, locator: "1886"}], how_known: "From the 1876 engine to the patent revocation in 1886. The coarse band is 19c."}
  lasting_original_contributions:
    - {value: "The four-stroke internal-combustion engine, built 1876", year: 1876, kind: invention, lasting: "The article says the engine was an immediate success, and that more than 30,000 were built in the next 10 years.", certainty: 0.7, cites: [{source: S1, locator: "1876"}], how_known: "The article. An engine is a device (P33)."}
  evidence_of_impact:
    - {value: "The article says the cycle is commonly known as the Otto cycle, because he was the first to build an engine on that principle.", kind: "named after them", certainty: 0.7, cites: [{source: S1, locator: "Otto cycle"}], how_known: "The article."}
  major_works:
    - {value: "The 1876 four-stroke engine", year: 1876, kind: device, certainty: 0.7, cites: [{source: S1, locator: "1876"}], how_known: "The article."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The four-stroke engine is lasting original work. The article marks the success and the name of the cycle.", certainty: 0.7, cites: [{source: S1, locator: "immediate success"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The article does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Holzhausen is the birthplace. The household is not described."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1876-1886", certainty: 0.7, cites: [{source: S1, locator: "1876"}, {source: S1, locator: "1886"}], how_known: "From the four-stroke engine to the patent revocation. He died in 1891."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica Kids article. It does not give a sentence of his on God."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
    - {code: DEISM, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Britannica Kids article. It does not say where God is, or that there is no God. Deutsche Biographie lists Konfession evangelisch. A confession label is not a locus.", cites: [{source: S3, locator: "evangelisch"}]}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is an inventor under P33. The engine is a device. No statement on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A, B, and the code stay unknown. The engine is a device. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1876-1886", certainty: 0.7, cites: [{source: S1, locator: "1876"}, {source: S1, locator: "1886"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 44, certainty: 0.7, cites: [{source: S1, locator: "1832"}, {source: S1, locator: "1876"}], how_known: "1876 minus 1832, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work is an engine with a stated cycle of strokes.", certainty: 0.7, cites: [{source: S1, locator: "four-stroke"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1861"}], how_known: "The engine work is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. An engine with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The engine is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Britannica Kids article does not state an adult religious affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The article does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions: []
collaborators:
  - {value: "Eugen Langen, partner from 1864", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Eugen Langen"}], how_known: "The article. No roster id."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 366"}], how_known: "The study roster."}
  controversies:
    - {value: "The article says the 1876 patent was revoked in 1886 when Beau de Rochas's earlier patent was brought to light.", certainty: 0.7, cites: [{source: S1, locator: "1886"}], how_known: "The article."}
  data_quality_flags:
    - "Life facts rest on one Britannica article."
    - "The schooling was not on the page."
  open_questions:
    - "A sentence of his on God. That could score A."
    - "A sentence on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Nikolaus Otto.' Britannica Kids, Scholars. Born 10 June 1832, Holzhausen. Died 26 January 1891, Cologne. Four-stroke engine, 1876. Patent revoked 1886. https://kids.britannica.com/scholars/article/Nikolaus-Otto/57684"
    url: "https://kids.britannica.com/scholars/article/Nikolaus-Otto/57684"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. One source for the life facts, so those stay at 0.7. Used for the life and the work. Not used for a worldview score."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing, collaborators]
  - id: S2
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S3
    type: tertiary
    kind: encyclopedia
    author: "Deutsche Biographie"
    citation: "Deutsche Biographie. 'Otto, Nikolaus.' Konfession: evangelisch. https://www.deutsche-biographie.de/gnd118590855.html"
    url: "https://www.deutsche-biographie.de/gnd118590855.html"
    accessed: 2026-12-31
    reliability_note: "A national biography index. The confession label is not a sentence of his. Not used to score an axis."
    source_quality: "reference entry"
    used_for: [worldview]
---

# Nikolaus Otto

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Nikolaus Otto was born on 10 June 1832 in Holzhausen and died on 26 January 1891 in Cologne [S1]. The four-stroke engine is 1876 [S1]. No sentence of his on God was read. A is unknown. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Holzhausen, the partnership with Langen, and Cologne [S1].

## Contribution and impact

The span used is 1876 to 1886. The coarse band is 19c.

## Childhood and education

The household and the schooling were not described on the page used.

## Adult working worldview

No sentence of his on God was read. A is unknown. The engine is a device. B is unknown. He would not plot.

## Heritage (context only)

No heritage line was taken from the page used.

## Timing

He was 44 in 1876 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is an engine [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. A sentence on physical events.

## Research log

- 2026-12-26: Read the Britannica Kids scholars article. No sentence on God was on the page.
- 2026-12-31: Read Deutsche Biographie. Konfession evangelisch. A stays UNKNOWN.
