---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-26
  change_log:
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids article on the Tirukkural. A UNKNOWN: the couplets were not scored, and no prose sentence was opened. B UNKNOWN: the listed work is an ethical poem. Would not plot. Draft, not reviewed."}

identity:
  id: tiruvalluvar
  display_name: "Tiruvalluvar"
  roster:
    canonical_name: "Tiruvalluvar"
    rank: 1310
    F: 1
    models: [Gemini]
    band: "single-source (1)"
    status: core
    field: literature-ethics
    field_bucket: literature
  full_name: {value: "Tiruvalluvar", certainty: 0.5, cites: [{source: S1, locator: "Tiruvalluvar"}], how_known: "Britannica Kids attributes the Tirukkural to this poet. The attribution is the usual one, not a documented biography. Held at 0.5."}
  native_name: {value: UNKNOWN, how_known: "The Tamil printing was not opened."}
  aliases: []

basics:
  birth:
    date: {value: UNKNOWN, how_known: "Britannica Kids says he is thought to have lived in the 6th century, and that some scholars assign the 1st century BCE. No year was used."}
    place: {value: UNKNOWN, how_known: "The article does not name a birth place."}
  death:
    date: {value: UNKNOWN, how_known: "The article does not give a death year."}
    place: {value: UNKNOWN, how_known: "The article does not name a place of death."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "P39: the Tirukkural is not dated by the article."}
  era_bucket: {value: UNKNOWN, how_known: "The candidate dates span the 1st century BCE and the 6th century CE, which fall in different P2 buckets. The bucket stays UNKNOWN."}
  region_of_birth: {value: UNKNOWN, how_known: "The birth place was not named."}
  region_of_work: {value: "South Asia", certainty: 0.7, cites: [{source: S1, locator: "India"}], how_known: "The article places the poet in India. India is South Asia in regions.csv."}
  sex_as_recorded: {value: "male", certainty: 0.5, cites: [{source: S1, locator: "poet Tiruvalluvar"}], how_known: "The article uses the traditional name. The biography is otherwise unknown. Held at 0.5."}
  languages_of_work: {value: [Tamil], certainty: 0.7, cites: [{source: S1, locator: "Tamil literature"}], how_known: "Britannica Kids."}
  occupations: {value: ["poet"], certainty: 0.5, cites: [{source: S1, locator: "poet"}], how_known: "Britannica Kids. Held at 0.5 because the biography is otherwise unknown."}

contribution:
  primary_domain: literature
  era_bucket: ancient
  fields: {value: ["Tamil ethical poetry"], certainty: 0.7, cites: [{source: S1, locator: "Tirukkural"}], how_known: "The Tirukkural. The article's preferred date is the 6th century, so the coarse band is medieval. Some scholars assign the 1st century BCE."}
  lasting_original_contributions:
    - {value: "Tirukkural", year: UNKNOWN, kind: work, lasting: "Britannica Kids calls it the most celebrated of the Eighteen Ethical Works and says it has had an immense influence on Tamil culture.", certainty: 0.5, cites: [{source: S1, locator: "Tirukkural"}], how_known: "Britannica Kids. The attribution is the usual one (P42). The poem was not opened. No composition year was used."}
  evidence_of_impact:
    - {value: "The article says the work has had an immense influence on Tamil culture and life.", kind: other, certainty: 0.7, cites: [{source: S1, locator: "immense influence"}], how_known: "Britannica Kids."}
  major_works:
    - {value: "Tirukkural", year: UNKNOWN, kind: book, certainty: 0.5, cites: [{source: S1, locator: "Tirukkural"}], how_known: "Britannica Kids."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Tirukkural is lasting original work in Tamil literature, on the usual attribution.", certainty: 0.5, cites: [{source: S1, locator: "most celebrated"}], how_known: "Britannica Kids. The attribution is held at 0.5."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The article does not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The article gives no biography beyond the attribution."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "P39: the lasting work is undated, so the span stays UNKNOWN."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not quote a sentence of his."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his was opened. The couplets were not scored (P42). The article says the first section opens with praise of God. That is a description of the text, not a scored confession."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: HINDU, reason: "Not stated. The praise of God in the poem was not scored."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "No sentence of his on where God is was opened. The couplets were not scored (P42)."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contribution is an ethical poem. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was scored. The poem was not opened."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. The couplets were not scored. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The article does not settle a communal heritage."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "P39: undated lasting work."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The first lasting year is unknown."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.5, cites: [{source: S1, locator: "Tiruvalluvar"}], how_known: "The page read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The listed work is ethical poetry. No geometric form of nature was read.", certainty: 0.5, cites: [{source: S1, locator: "Tirukkural"}], how_known: "Britannica Kids. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Tiruvalluvar"}], how_known: "The page read. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Tiruvalluvar"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A poet with A and B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The poem is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The article does not state an adult affiliation in his own words."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 1310"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The dates are unsettled."
    - "The biography beyond the attribution is unknown."
  open_questions:
    - "Whether a scholarly consensus attributes the Tirukkural to this poet strongly enough for P42."
    - "A sentence that places God."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Britannica Kids. Tirukkural. Usually attributed to Tiruvalluvar, thought to have lived in India in the 6th century, with some scholars assigning the 1st century BCE. 1,330 couplets in three books. The first section opens with praise of God. https://kids.britannica.com/scholars/article/Tirukkural/100030"
    url: "https://kids.britannica.com/scholars/article/Tirukkural/100030"
    accessed: 2026-12-26
    reliability_note: "An unsigned Britannica Kids entry. Used for the attribution, the unsettled dates, and the shape of the work. The couplets were not scored."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution]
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
---

# Tiruvalluvar

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

The Tirukkural is usually attributed to Tiruvalluvar [S1]. Britannica Kids says he is thought to have lived in the 6th century, and that some scholars assign the 1st century BCE [S1]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

The article gives the attribution and the unsettled dates [S1].

## Contribution and impact

The lasting work is undated on the page used.

## Childhood and education

The childhood is not described [S1].

## Adult working worldview

No sentence of his on God was opened. The couplets were not scored. A and B are unknown. He would not plot.

## Heritage (context only)

The article does not settle a communal heritage.

## Timing

The first lasting year and the age are unknown.

## Lane B notes (labeled belief model)

The listed work is ethical poetry [S1]. No circle was scored. Belief, not a finding.

## Open questions

The attribution under P42. A sentence on God.

## Research log

- 2026-12-26: Read the Britannica Kids article on the Tirukkural.
