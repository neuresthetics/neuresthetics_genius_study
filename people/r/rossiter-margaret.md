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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the AIP memorial and the Library of Congress. A UNKNOWN: no sentence of hers on God was read. B UNKNOWN: the listed work is history of science. Would not plot. Draft, not reviewed."}

identity:
  id: rossiter-margaret
  display_name: "Margaret Rossiter"
  roster:
    canonical_name: "Margaret Rossiter"
    rank: 1001
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-history
    field_bucket: history
  full_name: {value: "Margaret Walsh Rossiter", certainty: 0.7, cites: [{source: S1, locator: "Margaret Walsh Rossiter"}], how_known: "AIP. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1944-07-08", certainty: 0.7, cites: [{source: S1, locator: "July 8, 1944"}, {source: S2, locator: "1944"}], how_known: "AIP gives the day. The Library of Congress gives the year."}
    place: {value: "Malden, Massachusetts", modern_name: "Malden, Massachusetts, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Malden, Massachusetts"}], how_known: "AIP. One source."}
  death:
    date: {value: "2025-08-03", certainty: 0.5, cites: [{source: S1, locator: "August 3"}], how_known: "AIP, dated 24 October 2025, says she died on August 3. The death sentence does not repeat the year. Held at 0.5."}
    place: {value: UNKNOWN, how_known: "The AIP memorial does not name the place of death."}
  first_lasting_contribution_year: {value: 1975, certainty: 0.7, cites: [{source: S1, locator: "1975"}], how_known: "The Emergence of Agricultural Science, Yale, 1975. AIP. One source. The book was not opened."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1975"}], how_known: "1975 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Massachusetts"}], how_known: "Massachusetts is in the United States, North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Cornell"}], how_known: "The later chair is at Cornell. The United States is North America."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S1, locator: "she"}], how_known: "AIP uses she."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Women Scientists in America"}], how_known: "The books named are in English. Held at 0.5."}
  occupations: {value: ["historian of science"], certainty: 0.7, cites: [{source: S1, locator: "historian"}], how_known: "AIP."}

contribution:
  primary_domain: history
  era_bucket: 20c_late
  fields: {value: ["history of science", "women in science"], certainty: 0.7, cites: [{source: S1, locator: "1975"}, {source: S1, locator: "1982"}], how_known: "From The Emergence of Agricultural Science to Women Scientists in America. The dated window 1975-2012 sits across 20c_late and living_or_recent. Most years are before 2000."}
  lasting_original_contributions:
    - {value: "The Emergence of Agricultural Science: Justus Liebig and the Americans, 1840-1880", year: 1975, kind: work, lasting: "AIP says Yale published the dissertation in 1975.", certainty: 0.7, cites: [{source: S1, locator: "1975"}], how_known: "AIP. The book was not opened."}
    - {value: "Women Scientists in America: Struggles and Strategies to 1940", year: 1982, kind: work, lasting: "AIP calls the series foundational.", certainty: 0.7, cites: [{source: S1, locator: "1982"}], how_known: "AIP. The book was not opened."}
  evidence_of_impact:
    - {value: "MacArthur Fellowship, 1989. Sarton Medal, 2022. The History of Science Society prize for work on women in science was renamed for her in 2004.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1989"}, {source: S1, locator: "2022"}], how_known: "AIP."}
  major_works:
    - {value: "Women Scientists in America", year: 1982, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1982"}], how_known: "AIP."}
  honours:
    - {value: "Sarton Medal, 2022.", year: 2022, certainty: 0.7, cites: [{source: S1, locator: "Sarton Medal"}], how_known: "AIP."}
  definition_fit: {value: "clearly meets", rationale: "Women Scientists in America is lasting original work in the history of science.", certainty: 0.7, cites: [{source: S1, locator: "field-defining"}], how_known: "AIP."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Mother Mary Julia Rossiter, maiden name Madden. Father Charles Aston Rossiter, a U.S. Army officer, later a high-school history teacher.", certainty: 0.7, cites: [{source: S1, locator: "Mary Julia Rossiter"}], how_known: "AIP."}
    - {value: "Twin brother Charles Aston Rossiter Jr.", role: other, certainty: 0.7, cites: [{source: S1, locator: "twin brother"}], how_known: "AIP."}
  household_circumstances: {value: "During the father's service the family lived in housing for married officers. After the war they lived in Malden. In 1951 they moved to Melrose.", certainty: 0.7, cites: [{source: S1, locator: "Melrose"}], how_known: "AIP."}
  schooling:
    - {value: "Radcliffe College, entered 1962.", stage: university, years: "from 1962", certainty: 0.7, cites: [{source: S1, locator: "1962"}], how_known: "AIP."}
    - {value: "Yale University, Ph.D. in the history of science, 1971, supervisor Frederic Lawrence Holmes.", stage: university, years: "to 1971", certainty: 0.7, cites: [{source: S1, locator: "1971"}], how_known: "AIP."}
  early_mathematics: {value: other, certainty: 0.7, cites: [{source: S1, locator: "mathematics"}], how_known: "She entered Radcliffe expecting to major in mathematics, then switched. The syllabus is not described."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "She switched from mathematics to chemistry, then to the history of science.", certainty: 0.7, cites: [{source: S1, locator: "chemistry"}], how_known: "AIP."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1975-2012", certainty: 0.7, cites: [{source: S1, locator: "1975"}, {source: S1, locator: "2012"}], how_known: "From The Emergence of Agricultural Science to the third Women Scientists volume."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of hers on how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of hers that places or denies God was opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of hers that says where God is, or that there is no God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of history of science. No sentence of hers on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "She would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. She would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not name a communal heritage."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1975-2012", certainty: 0.7, cites: [{source: S1, locator: "1975"}, {source: S1, locator: "2012"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 31, certainty: 0.7, cites: [{source: S1, locator: "1944"}, {source: S1, locator: "1975"}], how_known: "1975 minus 1944."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Rossiter"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of hers on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history of science.", certainty: 0.7, cites: [{source: S1, locator: "history of science"}], how_known: "AIP. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Yale"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of hers was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Rossiter"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The memorial is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Radcliffe College", role: "student", kind: university, years: "from 1962", certainty: 0.7, cites: [{source: S1, locator: "Radcliffe"}], how_known: "AIP."}
  - {value: "Yale University", role: "student", kind: university, years: "to 1971", certainty: 0.7, cites: [{source: S1, locator: "Yale"}], how_known: "AIP."}
  - {value: "Cornell University", role: "professor, later emerita", kind: university, years: "to 2023", certainty: 0.7, cites: [{source: S1, locator: "Cornell"}], how_known: "AIP."}
collaborators:
  - {value: "Frederic Lawrence Holmes, doctoral supervisor", relation: "mentor or employer", certainty: 0.7, cites: [{source: S1, locator: "Frederic Lawrence Holmes"}], how_known: "AIP."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 1001"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The AIP death sentence gives August 3 and does not repeat the year. The memorial is dated October 2025."
    - "The Cornell department page refused a fetch."
  open_questions:
    - "A sentence of hers that places or denies God. That could score A."
    - "The death year in a second source."

sources:
  - id: S1
    type: secondary
    kind: other
    author: "Donald L. Opitz, American Institute of Physics"
    citation: "Opitz, Donald L. 'In memoriam: Margaret Walsh Rossiter.' AIP, 24 October 2025. Born July 8, 1944, Malden, Massachusetts. Died August 3. Yale Ph.D. 1971. The Emergence of Agricultural Science, 1975. Women Scientists in America, 1982, 1995, 2012. Cornell. Sarton Medal 2022. https://www.aip.org/history/in-memoriam-margaret-rossiter"
    url: "https://www.aip.org/history/in-memoriam-margaret-rossiter"
    accessed: 2026-12-26
    reliability_note: "A signed memorial. Used for the life, the books, and the honours. The death year is inferred from the memorial date."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: secondary
    kind: database
    author: "Library of Congress"
    citation: "Library of Congress Name Authority. Rossiter, Margaret W. n81138769. Birth date 1944. https://id.loc.gov/authorities/names/n81138769"
    url: "https://id.loc.gov/authorities/names/n81138769"
    accessed: 2026-12-26
    reliability_note: "A library authority record, read as JSON. Used for the birth year."
    source_quality: "other"
    used_for: [basics]
  - id: S3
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

# Margaret Rossiter

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Margaret Rossiter was born on 8 July 1944 in Malden [S1]. The Emergence of Agricultural Science appeared in 1975 [S1]. A and B are unknown. She would not plot. The chart image was not redrawn.

## Life and work

Radcliffe, Yale, and Cornell [S1].

## Contribution and impact

The span used is 1975-2012. The coarse band is 20c_late, because most years of the window are before 2000.

## Childhood and education

Malden, then Melrose [S1]. Radcliffe and Yale [S1].

## Adult working worldview

No sentence of hers on God was opened. A and B are unknown. She would not plot.

## Heritage (context only)

The pages used do not name a communal heritage.

## Timing

The age at the first lasting work is 31. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history of science [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. The death year in a second source.

## Research log

- 2026-12-26: Read the AIP memorial and the Library of Congress authority.
