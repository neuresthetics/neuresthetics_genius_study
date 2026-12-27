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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from MacTutor and Trinity College. A UNKNOWN: no sentence of his on God was read. B BELOW_THRESHOLD: the listed work is mathematics. Would not plot. Draft, not reviewed."}

identity:
  id: baker-alan
  display_name: "Alan Baker"
  roster:
    canonical_name: "Alan Baker"
    rank: 433
    F: 1
    models: [GPT]
    band: "single-source (1)"
    status: core
    field: mathematics
    field_bucket: mathematics
  full_name: {value: "Alan Baker", certainty: 1.0, cites: [{source: S1, locator: "Alan Baker"}, {source: S2, locator: "Alan Baker"}], how_known: "MacTutor and Trinity agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1939-08-19", certainty: 1.0, cites: [{source: S1, locator: "19 August 1939"}, {source: S2, locator: "1939-2018"}], how_known: "MacTutor gives the day. Trinity gives the years 1939-2018."}
    place: {value: "London, England", modern_name: "London, United Kingdom", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "London, England"}], how_known: "MacTutor. One source."}
  death:
    date: {value: "2018-02-04", certainty: 1.0, cites: [{source: S1, locator: "4 February 2018"}, {source: S2, locator: "4 February 2018"}], how_known: "MacTutor and Trinity agree."}
    place: {value: "Cambridge, England", modern_name: "Cambridge, United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "Cambridge, England"}], how_known: "MacTutor. One source. Trinity says he died after a stroke and does not name the place."}
  first_lasting_contribution_year: {value: 1964, certainty: 0.7, cites: [{source: S1, locator: "1964"}], how_known: "MacTutor lists Rational approximations to certain algebraic numbers, 1964, among the papers published before the 1965 dissertation. One source. The paper was not opened."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1964"}], how_known: "1964 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "England"}], how_known: "The United Kingdom is Northern Europe in regions.csv."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S2, locator: "Trinity College"}], how_known: "The long post is at Cambridge. The United Kingdom is Northern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "He"}], how_known: "Trinity uses he in the Bollobas tribute. The page also says Professor Baker."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Transcendental number theory"}], how_known: "The books named are in English. Held at 0.5."}
  occupations: {value: ["mathematician"], certainty: 0.7, cites: [{source: S1, locator: "mathematician"}], how_known: "MacTutor."}

contribution:
  primary_domain: mathematics
  era_bucket: 20c_late
  fields: {value: ["transcendence theory", "Diophantine equations", "number theory"], certainty: 0.7, cites: [{source: S1, locator: "1964"}, {source: S1, locator: "1975"}], how_known: "From the 1964 papers to Transcendental Number Theory. The window 1964-1975 sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Rational approximations to certain algebraic numbers, and the related papers of 1964-65", year: 1964, kind: work, lasting: "MacTutor lists the papers before the dissertation.", certainty: 0.7, cites: [{source: S1, locator: "1964"}], how_known: "MacTutor. The papers were not opened."}
    - {value: "The Fields Medal work on linear forms in logarithms and Diophantine equations", year: 1970, kind: theory, lasting: "Trinity records the 1970 Fields Medal for this work.", certainty: 1.0, cites: [{source: S1, locator: "1970"}, {source: S2, locator: "1970"}], how_known: "MacTutor and Trinity."}
    - {value: "Transcendental Number Theory", year: 1975, kind: work, lasting: "MacTutor and Trinity both name the book.", certainty: 1.0, cites: [{source: S1, locator: "1975"}, {source: S2, locator: "1975"}], how_known: "MacTutor and Trinity. The book was not opened."}
  evidence_of_impact:
    - {value: "Fields Medal, 1970. Fellow of the Royal Society, 1973.", kind: "honours in lifetime", certainty: 1.0, cites: [{source: S1, locator: "Fields Medal 1970"}, {source: S2, locator: "Fields Medal"}], how_known: "MacTutor and Trinity. The Royal Society year is on MacTutor."}
  major_works:
    - {value: "Transcendental Number Theory", year: 1975, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1975"}, {source: S2, locator: "1975"}], how_known: "MacTutor and Trinity."}
  honours:
    - {value: "Fields Medal, 1970.", certainty: 1.0, cites: [{source: S1, locator: "1970"}, {source: S2, locator: "1970"}], how_known: "MacTutor and Trinity."}
  definition_fit: {value: "clearly meets", rationale: "The transcendence theorems and Transcendental Number Theory are lasting original work in mathematics.", certainty: 0.7, cites: [{source: S2, locator: "world leader"}], how_known: "Trinity."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe the household."}
  schooling:
    - {value: "Stratford Grammar School.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "Stratford Grammar School"}], how_known: "MacTutor."}
    - {value: "University College London, B.Sc. in mathematics, 1961.", stage: university, years: "to 1961", certainty: 0.7, cites: [{source: S1, locator: "1961"}], how_known: "MacTutor."}
    - {value: "University of Cambridge, Ph.D., 1965, advised by Harold Davenport.", stage: university, years: "to 1965", certainty: 1.0, cites: [{source: S1, locator: "1965"}, {source: S2, locator: "Davenport"}], how_known: "MacTutor and Trinity."}
  early_mathematics: {value: "advanced mathematics", certainty: 0.7, cites: [{source: S1, locator: "Mathematics"}], how_known: "The university degree. The school syllabus is not described."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1964-1975", certainty: 0.7, cites: [{source: S1, locator: "1964"}, {source: S1, locator: "1975"}], how_known: "From the 1964 papers to Transcendental Number Theory."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how mathematics stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: JUDA, reason: "Not stated on the pages used."}
    - {code: ATHE, reason: "Not stated."}
    - {code: PLATO, reason: "Not stated. A view about mathematical objects would not by itself score B (P16)."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). He is a mathematician, not a scientist under P30. P16: mathematics alone does not score B. No sentence of his on whether physical events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A stays unknown. B stays below the bar because the work is mathematics. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not name a communal heritage."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated on the pages used."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1964-1975", certainty: 0.7, cites: [{source: S1, locator: "1964"}, {source: S1, locator: "1975"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 25, certainty: 0.7, cites: [{source: S1, locator: "1939"}, {source: S1, locator: "1964"}], how_known: "1964 minus 1939."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown. B is below the bar.", certainty: 0.7, cites: [{source: S1, locator: "Baker"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The listed work is number theory and Diophantine equations.", certainty: 0.7, cites: [{source: S2, locator: "Diophantine"}], how_known: "Trinity. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "Cambridge"}], how_known: "The doctorate is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Baker"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A mathematician with A unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The mathematics is Lane A."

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
  - {value: "University College London", role: "student", kind: university, certainty: 0.7, cites: [{source: S1, locator: "University College London"}], how_known: "MacTutor."}
  - {value: "Trinity College, Cambridge", role: "fellow and professor", kind: university, certainty: 1.0, cites: [{source: S1, locator: "Trinity"}, {source: S2, locator: "Trinity College"}], how_known: "MacTutor and Trinity."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 433"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The childhood household was not described on the pages used."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."

sources:
  - id: S1
    type: secondary
    kind: other
    author: "J. J. O'Connor and E. F. Robertson, MacTutor"
    citation: "O'Connor, J. J., and Robertson, E. F. Alan Baker. MacTutor History of Mathematics. Born 19 August 1939, London. Died 4 February 2018, Cambridge. Stratford Grammar School. UCL B.Sc. 1961. Cambridge Ph.D. 1965. Papers of 1964. Fields Medal 1970. Transcendental Number Theory, 1975. https://mathshistory.st-andrews.ac.uk/Biographies/Baker_Alan/"
    url: "https://mathshistory.st-andrews.ac.uk/Biographies/Baker_Alan/"
    accessed: 2026-12-26
    reliability_note: "A signed MacTutor biography. Used for the dates, the schools, the papers, and the books."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: secondary
    kind: institutional page
    author: "Trinity College, Cambridge"
    citation: "Trinity College Cambridge. Tributes paid to Professor Alan Baker, 5 February 2018. Died 4 February 2018 after a stroke. Fields Medal 1970. Transcendental number theory, 1975. https://www.trin.cam.ac.uk/news/tributes-paid-to-professor-alan-baker/"
    url: "https://www.trin.cam.ac.uk/news/tributes-paid-to-professor-alan-baker/"
    accessed: 2026-12-26
    reliability_note: "The college notice. Used for the death date, the Fields Medal, and the books."
    source_quality: "other"
    used_for: [identity, basics, contribution, institutions]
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

# Alan Baker

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alan Baker was born in London on 19 August 1939 and died in Cambridge on 4 February 2018 [S1][S2]. The Fields Medal is 1970 [S1][S2]. A is unknown. B stays below the bar. He would not plot. The chart image was not redrawn.

## Life and work

Stratford Grammar School, University College London, and Trinity College [S1][S2].

## Contribution and impact

The span used is 1964-1975.

## Childhood and education

The childhood pages used do not describe the household. Stratford, UCL, and Cambridge [S1].

## Adult working worldview

No sentence of his on God was opened. A is unknown. B stays below the bar. He would not plot.

## Heritage (context only)

The pages used do not name a communal heritage.

## Timing

The age at the first lasting work is 25. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The listed work is number theory [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God.

## Research log

- 2026-12-26: Read MacTutor and the Trinity College notice.
