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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Encyclopaedia Iranica. A UNKNOWN: no prose sentence of his on God was opened, and the poems were not scored. B UNKNOWN: the listed work is poetry. Would not plot. Draft, not reviewed."}

identity:
  id: sanai
  display_name: "Sana'i"
  roster:
    canonical_name: "Sana'i"
    rank: 1216
    F: 1
    models: [Gemini]
    band: "single-source (1)"
    status: core
    field: poetry-sufism
    field_bucket: literature
  full_name: {value: "Majdud ibn Adam Sana'i of Ghazna", certainty: 0.7, cites: [{source: S1, locator: "Majdud b. Adam"}], how_known: "Iranica. One source."}
  native_name: {value: UNKNOWN, how_known: "The Persian printing was not opened."}
  aliases:
    - {name: "Sana'i", kind: "pen or art name", cites: [{source: S1, locator: "Sana'i"}]}

basics:
  birth:
    date: {value: "1087", certainty: 0.5, cites: [{source: S1, locator: "around 1087"}], how_known: "Iranica says around 1087, and rejects a 1045-46 date. Approximate.", approx: true}
    place: {value: "Ghazna", modern_name: "Ghazni, Afghanistan", polity_then: "Ghaznavid Ghazna", certainty: 0.7, cites: [{source: S1, locator: "Ghazna"}], how_known: "Iranica. One source."}
  death:
    date: {value: "1131-07-09", certainty: 0.5, cites: [{source: S1, locator: "9 July 1131"}], how_known: "Iranica says the most likely death date is 11 Sha'ban 525, 9 July 1131, from a notice attached to the Hadiqa. Other sources range from 1126 to 1193. Held at 0.5.", alternatives: [{value: "1130", cites: [{source: S1, locator: "1130"}], note: "Iranica also says the most likely year is 525/1130, citing Jami."}]}
    place: {value: "Ghazna", modern_name: "Ghazni, Afghanistan", certainty: 0.7, cites: [{source: S1, locator: "Ghazna"}], how_known: "Iranica. One source."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "P39: the Hadiqa is not given a composition year on the page used. Iranica says a version was prepared for Bahramshah before the poet's death."}
  era_bucket: {value: "500 to 1399", certainty: 0.5, cites: [{source: S1, locator: "1087"}], how_known: "Every candidate adult year falls in this bucket (P2, P39)."}
  region_of_birth: {value: "South Asia", certainty: 0.7, cites: [{source: S1, locator: "Ghazna"}], how_known: "Ghazni is in Afghanistan. Afghanistan stays South Asia in regions.csv."}
  region_of_work: {value: "South Asia", certainty: 0.5, cites: [{source: S1, locator: "Ghazna"}, {source: S1, locator: "Khorasan"}], how_known: "The first and last periods are at Ghazna. The middle period is in Khorasan. Held at 0.5."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Iranica uses he."}
  languages_of_work: {value: [Persian], certainty: 0.5, cites: [{source: S1, locator: "Persian poet"}], how_known: "Iranica. Held at 0.5."}
  occupations: {value: ["poet"], certainty: 0.7, cites: [{source: S1, locator: "Persian poet"}], how_known: "Iranica."}

contribution:
  primary_domain: literature
  era_bucket: medieval
  fields: {value: ["Persian poetry", "didactic mathnavi"], certainty: 0.7, cites: [{source: S1, locator: "Hadiqat"}], how_known: "The Hadiqa. The coarse band is medieval."}
  lasting_original_contributions:
    - {value: "Hadiqat al-Haqiqa", year: UNKNOWN, kind: work, lasting: "Iranica calls it the long didactic poem for which he is best known as a mathnavi writer.", certainty: 0.7, cites: [{source: S1, locator: "Hadiqat al-haqiqa"}], how_known: "Iranica. The poem was not opened. No composition year was used."}
  evidence_of_impact:
    - {value: "Iranica says he already had a great reputation as a religious poet in his lifetime.", kind: other, certainty: 0.7, cites: [{source: S1, locator: "great reputation"}], how_known: "Iranica."}
  major_works:
    - {value: "Hadiqat al-Haqiqa", year: UNKNOWN, kind: book, certainty: 0.7, cites: [{source: S1, locator: "Hadiqat"}], how_known: "Iranica."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Hadiqa is lasting original work in Persian poetry.", certainty: 0.7, cites: [{source: S1, locator: "influence"}], how_known: "Iranica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father Adam, a teacher, according to a prose introduction to the Hadiqa.", role: father, certainty: 0.5, cites: [{source: S1, locator: "Adam was a teacher"}], how_known: "Iranica, citing the prose introduction. Held at 0.5."}
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe the childhood household."}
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
  working_years: {value: UNKNOWN, how_known: "P39: the lasting poem is undated, so the span stays UNKNOWN."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a prose sentence of his on how poetry stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Iranica discusses whether he was a Shi'ite and says the Hanafi patrons make that unlikely. That is a scholar's argument. No prose confession of his was opened. The poems were not scored (P42)."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ISLAM, reason: "The scholar's discussion of Sunni patronage. His own confession was not opened. Not scored."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "No prose sentence of his on where God is was opened. The poems were not scored (P42)."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contribution is a poem. No prose sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No prose sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. The poems were not scored. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Of Ghazna.", certainty: 0.7, cites: [{source: S1, locator: "Ghaznavi"}], how_known: "Iranica. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "P39: undated lasting poem."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The first lasting year is unknown."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Sana'i"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No prose sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The listed work is poetry. No geometric form of nature was read.", certainty: 0.5, cites: [{source: S1, locator: "poet"}], how_known: "Iranica. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Sana'i"}], how_known: "The pages read. Lane B only."}
  circle_present: {value: "unclear", rationale: "No prose sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Sana'i"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A poet with A and B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The poems are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation in his own prose."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 1216"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The death year differs between 1130 and 9 July 1131 on the same Iranica page."
    - "The Hadiqa was not opened."
  open_questions:
    - "A prose sentence of his on God. That could score A."
    - "A composition year for the Hadiqa."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "J. T. P. de Bruijn, Encyclopaedia Iranica"
    citation: "de Bruijn, J. T. P. Sana'i. Encyclopaedia Iranica. Published 17 May 2012. Majdud b. Adam of Ghazna. Born around 1087. Died in Ghazna. Most likely death 9 July 1131, and also 1130. Hadiqat al-Haqiqa. Father Adam a teacher. https://www.iranicaonline.org/articles/sanai-poet/"
    url: "https://www.iranicaonline.org/articles/sanai-poet/"
    accessed: 2026-12-26
    reliability_note: "A signed scholarly encyclopedia entry. Used for the life and the poem. The poems were not scored."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage]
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

# Sana'i

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Sana'i was born at Ghazna about 1087 [S1]. Iranica gives 9 July 1131 as the most likely death date, and also 1130 [S1]. The Hadiqa is the lasting poem [S1]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Ghazna, Khorasan, and the return to Ghazna [S1].

## Contribution and impact

The lasting poem is undated on the page used.

## Childhood and education

The father was a teacher, on a later prose introduction [S1].

## Adult working worldview

No prose sentence of his on God was opened. The poems were not scored. A and B are unknown. He would not plot.

## Heritage (context only)

Of Ghazna [S1].

## Timing

The first lasting year and the age are unknown.

## Lane B notes (labeled belief model)

The listed work is poetry [S1]. No circle was scored. Belief, not a finding.

## Open questions

A prose sentence on God. A composition year for the Hadiqa.

## Research log

- 2026-12-26: Read Encyclopaedia Iranica on Sana'i.
