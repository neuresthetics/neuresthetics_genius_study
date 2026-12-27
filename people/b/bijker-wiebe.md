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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Maastricht University and his curriculum vitae. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the listed work is sociology of technology. Would not plot. Draft, not reviewed."}

identity:
  id: bijker-wiebe
  display_name: "Wiebe Bijker"
  roster:
    canonical_name: "Wiebe Bijker"
    rank: 1347
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-sociology
    field_bucket: history
  full_name: {value: "Wiebe E. Bijker", certainty: 1.0, cites: [{source: S1, locator: "Wiebe E. Bijker"}, {source: S2, locator: "Wiebe E. Bijker"}], how_known: "Maastricht and the curriculum vitae agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1951-03-19", certainty: 0.7, cites: [{source: S2, locator: "19 March 1951"}], how_known: "The curriculum vitae. One source. Maastricht gives the year 1951."}
    place: {value: "Delft, The Netherlands", modern_name: "Delft, Netherlands", polity_then: "Netherlands", certainty: 0.7, cites: [{source: S2, locator: "Delft"}], how_known: "The curriculum vitae. One source."}
  death:
    date: {value: UNKNOWN, how_known: "Maastricht lists him as professor emeritus. Living as of 2026-12-26."}
    place: {value: UNKNOWN, how_known: "Not applicable while living, on the pages used."}
  first_lasting_contribution_year: {value: 1984, certainty: 0.7, cites: [{source: S2, locator: "1984"}], how_known: "The Social Construction of Facts and Artefacts, with Trevor Pinch, 1984. The curriculum vitae. One source. The paper was not opened."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1984"}], how_known: "1984 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S2, locator: "The Netherlands"}], how_known: "The Netherlands is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Maastricht"}], how_known: "The long post is at Maastricht. The Netherlands is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He was trained"}], how_known: "Maastricht uses he."}
  languages_of_work: {value: [English, Dutch], certainty: 0.7, cites: [{source: S2, locator: "Dutch (native)"}, {source: S2, locator: "English (fluent)"}], how_known: "The curriculum vitae."}
  occupations: {value: ["sociologist of technology"], certainty: 0.7, cites: [{source: S1, locator: "Technology & Society"}], how_known: "Maastricht."}

contribution:
  primary_domain: sociology
  era_bucket: 20c_late
  fields: {value: ["sociology of technology", "science and technology studies"], certainty: 0.7, cites: [{source: S2, locator: "1984"}, {source: S1, locator: "1987"}], how_known: "From the 1984 paper to the 1987 volume. The dated window sits in 20c_late."}
  lasting_original_contributions:
    - {value: "The Social Construction of Facts and Artefacts, with Trevor J. Pinch", year: 1984, kind: work, lasting: "The curriculum vitae calls it the most cited article of Social Studies of Science until 2004.", certainty: 0.7, cites: [{source: S2, locator: "1984"}], how_known: "The curriculum vitae. The paper was not opened."}
    - {value: "The Social Construction of Technological Systems, edited with Thomas P. Hughes and Trevor J. Pinch", year: 1987, kind: work, lasting: "Maastricht says the volume came to be considered the beginning of the new sociology of technology.", certainty: 1.0, cites: [{source: S1, locator: "1987"}, {source: S2, locator: "1987"}], how_known: "Maastricht and the curriculum vitae. The book was not opened."}
  evidence_of_impact:
    - {value: "Bernal Prize, 2006. Leonardo da Vinci Medal, 2012.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "2006"}, {source: S1, locator: "2012"}], how_known: "Maastricht."}
  major_works:
    - {value: "The Social Construction of Technological Systems", year: 1987, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1987"}, {source: S2, locator: "1987"}], how_known: "Maastricht and the curriculum vitae."}
  honours:
    - {value: "Leonardo da Vinci Medal, 2012.", year: 2012, certainty: 0.7, cites: [{source: S1, locator: "2012"}], how_known: "Maastricht."}
  definition_fit: {value: "clearly meets", rationale: "The 1984 paper and the 1987 volume are lasting original work in the sociology of technology.", certainty: 0.7, cites: [{source: S1, locator: "new sociology of technology"}], how_known: "Maastricht."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe the household."}
  schooling:
    - {value: "Delft University of Technology, engineering in physics, 1976.", stage: university, years: "to 1976", certainty: 0.7, cites: [{source: S2, locator: "1976"}], how_known: "The curriculum vitae."}
    - {value: "University of Twente, Ph.D. in the history and sociology of technology, 1990.", stage: university, years: "to 1990", certainty: 0.7, cites: [{source: S2, locator: "1990"}], how_known: "The curriculum vitae."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "Engineering training in physics at Delft.", certainty: 0.7, cites: [{source: S1, locator: "applied physics"}], how_known: "Maastricht."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [Dutch], certainty: 0.7, cites: [{source: S2, locator: "Dutch (native)"}], how_known: "The curriculum vitae."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1984-1987", certainty: 0.7, cites: [{source: S2, locator: "1984"}, {source: S1, locator: "1987"}], how_known: "From the 1984 paper to the 1987 volume."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of sociology of technology. A physics degree is not a listed lasting theory or result about natural systems (P30). No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The curriculum vitae gives Dutch nationality.", certainty: 0.7, cites: [{source: S2, locator: "Nationality: Dutch"}], how_known: "The curriculum vitae. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1984-1987", certainty: 0.7, cites: [{source: S2, locator: "1984"}, {source: S1, locator: "1987"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 33, certainty: 0.7, cites: [{source: S2, locator: "1951"}, {source: S2, locator: "1984"}], how_known: "1984 minus 1951."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Bijker"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is sociology of technology.", certainty: 0.7, cites: [{source: S1, locator: "SCOT"}], how_known: "Maastricht. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Delft"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Bijker"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A sociologist with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The university page is Lane A."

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
  - {value: "Delft University of Technology", role: "student", kind: university, years: "to 1976", certainty: 0.7, cites: [{source: S2, locator: "Delft"}], how_known: "The curriculum vitae."}
  - {value: "University of Twente", role: "student", kind: university, years: "to 1990", certainty: 0.7, cites: [{source: S2, locator: "Twente"}], how_known: "The curriculum vitae."}
  - {value: "Maastricht University", role: "professor, later emeritus", kind: university, years: "from 1990", certainty: 0.7, cites: [{source: S2, locator: "since 1990"}, {source: S1, locator: "emeritus"}], how_known: "The curriculum vitae and Maastricht."}
collaborators:
  - {value: "Trevor Pinch, coauthor of the 1984 paper", relation: collaborator, roster_id: pinch-trevor, certainty: 0.7, cites: [{source: S2, locator: "T.Pinch"}], how_known: "The curriculum vitae."}
  - {value: "Thomas Hughes, coeditor of the 1987 volume", relation: collaborator, roster_id: hughes-thomas, certainty: 0.7, cites: [{source: S2, locator: "Hughes"}], how_known: "The curriculum vitae."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 1347"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags: []
  open_questions:
    - "A sentence of his that places or denies God. That could score A."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "Maastricht University"
    citation: "Maastricht University. 'Prof Dr Ir Wiebe Bijker.' Born 1951. Delft, Groningen, Twente. The Social Construction of Technological Systems, 1987. Bernal Prize 2006. Leonardo da Vinci Medal 2012. Emeritus. https://www.maastrichtuniversity.nl/we-bijker"
    url: "https://www.maastrichtuniversity.nl/we-bijker"
    accessed: 2026-12-26
    reliability_note: "A university profile. Used for the career, the 1987 volume, and the prizes."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: primary
    kind: other
    author: "Wiebe E. Bijker"
    citation: "Bijker, Wiebe E. Curriculum vitae, December 2023. Born 19 March 1951 in Delft. Delft engineering 1976. Twente Ph.D. 1990. Pinch and Bijker, 1984. The Social Construction of Technological Systems, 1987. https://www.maastrichtuniversity.nl/sites/default/files/ppp/70000414/CV%20Bijker%202023.pdf"
    url: "https://www.maastrichtuniversity.nl/sites/default/files/ppp/70000414/CV%20Bijker%202023.pdf"
    accessed: 2026-12-26
    reliability_note: "His own curriculum vitae, as posted by Maastricht. Used for the birth date and place, the degrees, and the 1984 paper."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, institutions]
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

# Wiebe Bijker

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Wiebe Bijker was born on 19 March 1951 in Delft [S2]. The Social Construction of Facts and Artefacts appeared in 1984 [S2]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Delft, Twente, and Maastricht [S1][S2].

## Contribution and impact

The span used is 1984-1987. The coarse band is 20c_late.

## Childhood and education

Delft [S2]. Delft and Twente [S2].

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

The Dutch nationality is the heritage line [S2]. Context only.

## Timing

The age at the first lasting work is 33. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is sociology of technology [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God.

## Research log

- 2026-12-26: Read the Maastricht profile and the December 2023 curriculum vitae.
