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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Stanford memoriam and the IEEE Computer Society page. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the checkers program is a device, not a theory of natural systems (P33). Would not plot. Draft, not reviewed."}

identity:
  id: samuel-arthur
  display_name: "Arthur Samuel"
  roster:
    canonical_name: "Arthur Samuel"
    rank: 485
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: artificial intelligence
    field_bucket: computer science / AI
  full_name: {value: "Arthur Lee Samuel", certainty: 0.7, cites: [{source: S2, locator: "Arthur Lee Samuel"}], how_known: "The IEEE Computer Society page. One source. Stanford uses Arthur L. Samuel."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1901", certainty: 1.0, cites: [{source: S1, locator: "1901"}, {source: S2, locator: "1901"}], how_known: "Stanford and the IEEE page agree on the year. The day is not given on the pages used."}
    place: {value: "Emporia, Kansas", modern_name: "Emporia, Kansas, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "Emporia, Kansas"}, {source: S2, locator: "Emporia, Kan."}], how_known: "Stanford and the IEEE page agree."}
  death:
    date: {value: "1990-07-29", certainty: 1.0, cites: [{source: S1, locator: "July 29, 1990"}, {source: S2, locator: "July 29, 1990"}], how_known: "Stanford and the IEEE page agree."}
    place: {value: "Stanford hospital", modern_name: "Stanford, California, United States", certainty: 0.5, cites: [{source: S1, locator: "Stanford hospital"}, {source: S2, locator: "Menlo Park"}], how_known: "Stanford says Stanford hospital. The IEEE page says Menlo Park. Held at 0.5."}
  first_lasting_contribution_year: {value: 1959, certainty: 0.7, cites: [{source: S3, locator: "July, 1959"}], how_known: "Some Studies in Machine Learning Using the Game of Checkers, IBM Journal, July 1959. The MIT-hosted reprint. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S3, locator: "1959"}], how_known: "1959 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "Kansas"}, {source: S2, locator: "Kan."}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "IBM"}], how_known: "The IBM and Stanford work is in the United States. North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He"}], how_known: "Stanford uses he."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S3, locator: "IBM Journal"}], how_known: "The paper named is in English. Held at 0.5."}
  occupations: {value: ["electrical engineer", "computer scientist"], certainty: 0.7, cites: [{source: S1, locator: "Electrical Engineering"}, {source: S2, locator: "machine learning"}], how_known: "Stanford and the IEEE page."}

contribution:
  primary_domain: computer_science
  era_bucket: 20c_late
  fields: {value: ["machine learning", "computer checkers", "artificial intelligence"], certainty: 0.7, cites: [{source: S3, locator: "1959"}, {source: S1, locator: "1950s"}], how_known: "The 1959 paper and the later checker work. The window sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Some Studies in Machine Learning Using the Game of Checkers", year: 1959, kind: work, lasting: "Stanford calls the checkers program the world's first self-learning program.", certainty: 0.7, cites: [{source: S3, locator: "1959"}, {source: S1, locator: "self-learning"}], how_known: "The reprint and Stanford. The paper was opened as a reprint."}
  evidence_of_impact: []
  major_works:
    - {value: "Some Studies in Machine Learning Using the Game of Checkers", year: 1959, kind: paper or paper series, certainty: 0.7, cites: [{source: S3, locator: "1959"}], how_known: "The MIT-hosted reprint."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The checkers program and the 1959 paper are lasting original work in machine learning.", certainty: 0.7, cites: [{source: S1, locator: "pioneer"}], how_known: "Stanford."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The pages do not describe the household."}
  schooling:
    - {value: "College of Emporia.", stage: university, certainty: 0.7, cites: [{source: S2, locator: "College of Emporia"}], how_known: "The IEEE page."}
    - {value: "MIT, M.S. in electrical engineering, 1926.", stage: university, years: "to 1926", certainty: 1.0, cites: [{source: S1, locator: "1926"}, {source: S2, locator: "1926"}], how_known: "Stanford and the IEEE page agree."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Kansas"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1959", certainty: 0.7, cites: [{source: S3, locator: "1959"}], how_known: "The one dated lasting contribution is the 1959 paper."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Not stated."}
    - {code: CHRIST, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The checkers program is a device. A device is not a theory or result about physical or natural systems (P33). No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. The checkers program does not score B under P33. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not settle a heritage label."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1959", certainty: 0.7, cites: [{source: S3, locator: "1959"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 58, certainty: 0.5, cites: [{source: S1, locator: "1901"}, {source: S3, locator: "1959"}], how_known: "1959 minus 1901. Held at 0.5 because the birth day is not given."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Samuel"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is a checkers program.", certainty: 0.7, cites: [{source: S1, locator: "checker program"}], how_known: "Stanford. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "MIT"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Samuel"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A computer scientist with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The memoriam is Lane A."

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
  - {value: "MIT", role: "student, then instructor", kind: university, years: "to 1928", certainty: 0.7, cites: [{source: S1, locator: "M.I.T."}], how_known: "Stanford."}
  - {value: "Bell Telephone Laboratories", role: "researcher", kind: commercial, years: "1928-1946", certainty: 0.7, cites: [{source: S1, locator: "Bell"}], how_known: "Stanford."}
  - {value: "University of Illinois", role: "professor of electrical engineering", kind: university, years: "1946-1949", certainty: 0.7, cites: [{source: S1, locator: "1946"}], how_known: "Stanford."}
  - {value: "IBM", role: "researcher, then editor of the IBM Journal", kind: commercial, years: "1949-1966", certainty: 0.7, cites: [{source: S1, locator: "1949"}], how_known: "Stanford."}
  - {value: "Stanford University", role: "lecturer, then research professor", kind: university, years: "from 1966", certainty: 0.7, cites: [{source: S1, locator: "Stanford"}], how_known: "Stanford."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 485"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Stanford says he died at Stanford hospital. The IEEE page says Menlo Park."
    - "The birth day was not on the pages opened."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."
    - "The birth day."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "Gio Wiederhold, John McCarthy, and Ed Feigenbaum"
    citation: "Stanford Computer Science. 'Professor Arthur Samuel.' July 1990. Born Emporia, Kansas, 1901. Died July 29, 1990, at Stanford hospital. MIT M.S., 1926. IBM, 1949-1966. Checkers program. https://legacy.cs.stanford.edu/memoriam/professor-arthur-samuel"
    url: "https://legacy.cs.stanford.edu/memoriam/professor-arthur-samuel"
    accessed: 2026-12-26
    reliability_note: "A signed departmental memoriam. Used for the life, the posts, and the checkers program."
    source_quality: "other"
    used_for: [basics, contribution, childhood, institutions]
  - id: S2
    type: secondary
    kind: institutional page
    author: "IEEE Computer Society"
    citation: "IEEE Computer Society. 'Arthur Lee Samuel.' Born 1901, Emporia, Kansas. Died July 29, 1990, Menlo Park. College of Emporia. MIT, 1926. https://history.computer.org/pioneers/samuel.html"
    url: "https://history.computer.org/pioneers/samuel.html"
    accessed: 2026-12-26
    reliability_note: "A society biographical page. Used for the full name, the birth, and the death date. The death place disagrees with Stanford."
    source_quality: "other"
    used_for: [identity, basics, childhood]
  - id: S3
    type: primary
    kind: published work by the subject
    author: "Arthur L. Samuel"
    citation: "Arthur L. Samuel. 'Some Studies in Machine Learning Using the Game of Checkers.' Originally published in IBM Journal, Vol. 3, No. 3, July 1959. Reprint hosted at MIT. https://people.csail.mit.edu/brooks/idocs/Samuel.pdf"
    url: "https://people.csail.mit.edu/brooks/idocs/Samuel.pdf"
    accessed: 2026-12-26
    reliability_note: "A reprint of his paper. Used for the 1959 date. No sentence on God was found in the reprint."
    source_quality: "unofficial web copy"
    used_for: [contribution, timing]
  - id: S4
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

# Arthur Samuel

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Arthur Lee Samuel was born in 1901 in Emporia, Kansas, and died on 29 July 1990 [S1][S2]. The checkers paper appeared in 1959 [S3]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

MIT, Bell Labs, Illinois, IBM, and Stanford [S1].

## Contribution and impact

The span used is 1959. The coarse band is 20c_late.

## Childhood and education

Emporia, the College of Emporia, and MIT [S1][S2].

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

The pages used do not settle a heritage line.

## Timing

The age at the first lasting work is about 58. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is a checkers program [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. The birth day.

## Research log

- 2026-12-26: Read the Stanford memoriam, the IEEE page, and the reprint of the 1959 paper.
