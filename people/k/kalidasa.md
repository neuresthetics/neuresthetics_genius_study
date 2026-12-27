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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article by Edwin Gerow. A UNKNOWN: no sentence of his on God was opened, and the poems were not scored. B UNKNOWN: the listed work is drama and poetry. Would not plot. Draft, not reviewed."}

identity:
  id: kalidasa
  display_name: "Kalidasa"
  roster:
    canonical_name: "Kalidasa"
    rank: 932
    F: 1
    models: [Gemini]
    band: "single-source (1)"
    status: core
    field: literature-drama
    field_bucket: literature
  full_name: {value: "Kalidasa", certainty: 0.7, cites: [{source: S1, locator: "Kalidasa"}], how_known: "Britannica Kids. One source."}
  native_name: {value: UNKNOWN, how_known: "The Sanskrit printing was not opened."}
  aliases: []

basics:
  birth:
    date: {value: UNKNOWN, how_known: "Britannica Kids says he flourished in the 5th century CE and that the dates are not settled. No birth year was used."}
    place: {value: UNKNOWN, how_known: "The article does not name a birth place."}
  death:
    date: {value: UNKNOWN, how_known: "The article reports a Sinhalese tradition of death in Sri Lanka and does not adopt a year."}
    place: {value: UNKNOWN, how_known: "The article does not settle the place of death."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "P39: the six genuine works are not dated by the article."}
  era_bucket: {value: "-500 to 499", certainty: 0.5, cites: [{source: S1, locator: "5th century ce"}], how_known: "If the floruit is the 5th century, the adult years fall in this bucket (P2, P39). The floruit itself is disputed, so 0.5."}
  region_of_birth: {value: UNKNOWN, how_known: "The birth place was not named. The article places the work in India."}
  region_of_work: {value: "South Asia", certainty: 0.7, cites: [{source: S1, locator: "India"}], how_known: "India is South Asia in regions.csv."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [Sanskrit], certainty: 0.7, cites: [{source: S1, locator: "Sanskrit poet"}], how_known: "Britannica Kids."}
  occupations: {value: ["poet", "dramatist"], certainty: 0.7, cites: [{source: S1, locator: "poet and dramatist"}], how_known: "Britannica Kids."}

contribution:
  primary_domain: literature
  era_bucket: ancient
  fields: {value: ["Sanskrit drama", "Sanskrit poetry"], certainty: 0.7, cites: [{source: S1, locator: "Abhijnanashakuntala"}], how_known: "The six genuine works. The coarse band is ancient. No dated window was available."}
  lasting_original_contributions:
    - {value: "Abhijnanashakuntala", year: UNKNOWN, kind: work, lasting: "The article calls it the most famous of the dramas and usually the best Indian literary effort of any period.", certainty: 0.7, cites: [{source: S1, locator: "Abhijnanashakuntala"}], how_known: "Britannica Kids. The play was not opened. No composition year was used."}
  evidence_of_impact:
    - {value: "The article says the Aihole inscription of 634 CE lauds Kalidasa, and that he is apparently imitated in the Mandasor inscription of 473.", kind: other, certainty: 0.7, cites: [{source: S1, locator: "Aihole"}], how_known: "Britannica Kids."}
  major_works:
    - {value: "Abhijnanashakuntala", year: UNKNOWN, kind: book, certainty: 0.7, cites: [{source: S1, locator: "Abhijnanashakuntala"}], how_known: "Britannica Kids."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Abhijnanashakuntala is lasting original work in literature.", certainty: 0.7, cites: [{source: S1, locator: "greatest Indian writer"}], how_known: "Britannica Kids."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The article says the poems suggest a Brahman and a Shaiva, and that they nowhere declare it. That is not a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The article says little is known about his person."}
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
  working_years: {value: UNKNOWN, how_known: "P39: the lasting works are undated, so the span stays UNKNOWN."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not quote a sentence of his on how poetry stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "The article says the poems suggest a Shaiva commitment and nowhere declare it. That is a scholar's reading of the poems. The poems were not scored (P42)."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: HINDU, reason: "The scholar's reading of the poems and the name. His own confession was not opened. Not scored."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "No prose sentence of his on where God is was opened. The plays and poems were not scored (P42)."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contribution is a drama. No prose sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No prose sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. The poems were not scored. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The article does not settle a communal heritage."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "P39: undated lasting works."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The first lasting year is unknown."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Kalidasa"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The listed work is drama and poetry. No geometric form of nature was read.", certainty: 0.5, cites: [{source: S1, locator: "dramatist"}], how_known: "Britannica Kids. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Kalidasa"}], how_known: "The pages read. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Kalidasa"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A poet with A and B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The plays are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The article says the poems suggest a Shaiva commitment and nowhere declare it."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 932"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The dates are unsettled."
    - "The plays were not opened."
  open_questions:
    - "A prose sentence of his on God. That could score A."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Edwin Gerow, Encyclopaedia Britannica"
    citation: "Gerow, Edwin. Kalidasa. Britannica Kids scholars article. Flourished 5th century CE, India. Six genuine works, including Abhijnanashakuntala. Dates unsettled between Agnimitra and the Aihole inscription of 634. https://kids.britannica.com/scholars/article/Kalidasa/44399"
    url: "https://kids.britannica.com/scholars/article/Kalidasa/44399"
    accessed: 2026-12-26
    reliability_note: "A signed Britannica article. Used for the works and the unsettled dates. The poems were not scored."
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

# Kalidasa

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Kalidasa flourished in the 5th century CE, on the Britannica article, and the dates are not settled [S1]. Abhijnanashakuntala is the lasting drama [S1]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Little is known of the person [S1].

## Contribution and impact

The lasting works are undated on the page used.

## Childhood and education

The childhood is not described [S1].

## Adult working worldview

No sentence of his on God was opened. The poems were not scored. A and B are unknown. He would not plot.

## Heritage (context only)

The article does not settle a communal heritage.

## Timing

The first lasting year and the age are unknown.

## Lane B notes (labeled belief model)

The listed work is drama [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence on God. The dates.

## Research log

- 2026-12-26: Read the Britannica Kids scholars article by Edwin Gerow.
