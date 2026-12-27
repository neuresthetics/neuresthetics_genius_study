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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Cornell Chronicle, the family obituary, and the Library of Congress. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the listed work is sociology of science and technology. Would not plot. Draft, not reviewed."}

identity:
  id: pinch-trevor
  display_name: "Trevor Pinch"
  roster:
    canonical_name: "Trevor Pinch"
    rank: 1316
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-sociology
    field_bucket: history
  full_name: {value: "Trevor J. Pinch", certainty: 0.7, cites: [{source: S2, locator: "Trevor J. Pinch"}], how_known: "The family obituary. One source. Cornell uses Trevor Pinch."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1952-01-01", certainty: 1.0, cites: [{source: S2, locator: "January 1st, 1952"}, {source: S3, locator: "1952-01-01"}], how_known: "The family obituary and the Library of Congress agree."}
    place: {value: "Lisnaskea, Northern Ireland", modern_name: "Lisnaskea, Northern Ireland, United Kingdom", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "Lisnaskea"}], how_known: "Cornell Chronicle. One source. The family obituary says Northern Ireland."}
  death:
    date: {value: "2021-12-16", certainty: 1.0, cites: [{source: S1, locator: "Dec. 16"}, {source: S2, locator: "December 16th, 2021"}, {source: S3, locator: "2021-12-16"}], how_known: "Cornell, the family obituary, and the Library of Congress agree."}
    place: {value: UNKNOWN, how_known: "The pages used do not name the place of death."}
  first_lasting_contribution_year: {value: 1993, certainty: 0.7, cites: [{source: S1, locator: "1993"}], how_known: "The Golem: What Everyone Should Know About Science, with Harry Collins, 1993. Cornell Chronicle. One source. The 1984 paper with Wiebe Bijker is named without a year on the pages opened."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1993"}], how_known: "1993 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Northern Ireland"}], how_known: "Northern Ireland is in the United Kingdom, Northern Europe."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Cornell"}], how_known: "The long post is at Cornell. The United States is North America. Earlier posts were in Britain."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He was 69"}], how_known: "Cornell Chronicle uses he."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "The Golem"}], how_known: "The books named are in English. Held at 0.5."}
  occupations: {value: ["sociologist"], certainty: 0.7, cites: [{source: S1, locator: "Science and Technology Studies"}], how_known: "Cornell Chronicle."}

contribution:
  primary_domain: sociology
  era_bucket: 20c_late
  fields: {value: ["sociology of science", "sociology of technology", "sound studies"], certainty: 0.7, cites: [{source: S1, locator: "1993"}, {source: S1, locator: "SCOT"}], how_known: "From The Golem to the later sound studies. The dated window on the pages opened begins in 1993."}
  lasting_original_contributions:
    - {value: "The Golem: What Everyone Should Know About Science, with Harry Collins", year: 1993, kind: work, lasting: "Cornell calls it a prizewinning book.", certainty: 0.7, cites: [{source: S1, locator: "1993"}], how_known: "Cornell Chronicle. The book was not opened."}
    - {value: "The Social Construction of Facts and Artefacts, with Wiebe E. Bijker", kind: work, lasting: "Cornell calls it his most highly cited paper and the start of SCOT.", certainty: 0.7, cites: [{source: S1, locator: "Bijker"}], how_known: "Cornell Chronicle. The year was not on the pages opened."}
  evidence_of_impact:
    - {value: "J. D. Bernal Prize, 2018.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "2018"}, {source: S2, locator: "2018"}], how_known: "Cornell and the family obituary."}
  major_works:
    - {value: "The Golem", year: 1993, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1993"}], how_known: "Cornell Chronicle."}
  honours:
    - {value: "Bernal Prize, 2018.", year: 2018, certainty: 0.7, cites: [{source: S1, locator: "Bernal Prize"}], how_known: "Cornell Chronicle."}
  definition_fit: {value: "clearly meets", rationale: "The SCOT paper and The Golem are lasting original work in the sociology of science and technology.", certainty: 0.7, cites: [{source: S1, locator: "helped found"}], how_known: "Cornell Chronicle."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Parents Joan Elizabeth Pinch and Owain Fey Trevor Pinch, both teachers.", certainty: 0.7, cites: [{source: S2, locator: "teachers"}], how_known: "The family obituary."}
  household_circumstances: {value: "He grew up in Rackheath, a village outside Norwich.", certainty: 0.7, cites: [{source: S2, locator: "Rackheath"}], how_known: "The family obituary."}
  schooling:
    - {value: "Imperial College London, B.A. in physics, 1973.", stage: university, years: "to 1973", certainty: 0.7, cites: [{source: S1, locator: "1973"}, {source: S2, locator: "1973"}], how_known: "Cornell and the family obituary."}
    - {value: "University of Manchester, M.Sc., 1976.", stage: university, years: "1976", certainty: 0.7, cites: [{source: S1, locator: "1976"}], how_known: "Cornell Chronicle."}
    - {value: "University of Bath, Ph.D. in sociology, 1982.", stage: university, years: "to 1982", certainty: 0.7, cites: [{source: S1, locator: "1982"}], how_known: "Cornell Chronicle."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "Physics at Imperial College.", certainty: 0.7, cites: [{source: S1, locator: "physics"}], how_known: "Cornell Chronicle."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1993", certainty: 0.7, cites: [{source: S1, locator: "1993"}], how_known: "The one dated lasting book on the pages opened is The Golem, 1993. The SCOT paper was not dated on those pages."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how science stands to religion. The Golem's claim that science is no guarantor of truth is Cornell's summary, not a sentence of his on God."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of sociology. A physics degree is not a listed lasting theory or result about natural systems (P30). No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not name a communal heritage. The family obituary says he remained a true Brit."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1993", certainty: 0.7, cites: [{source: S1, locator: "1993"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 41, certainty: 0.7, cites: [{source: S2, locator: "1952"}, {source: S1, locator: "1993"}], how_known: "1993 minus 1952."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Pinch"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is sociology of science and technology.", certainty: 0.7, cites: [{source: S1, locator: "Science and Technology Studies"}], how_known: "Cornell Chronicle. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Bath"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Pinch"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A sociologist with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The obituaries are Lane A."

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
  - {value: "Imperial College London", role: "student", kind: university, years: "to 1973", certainty: 0.7, cites: [{source: S1, locator: "Imperial College"}], how_known: "Cornell Chronicle."}
  - {value: "University of Bath", role: "student, then research fellow", kind: university, years: "to 1982", certainty: 0.7, cites: [{source: S1, locator: "Bath"}], how_known: "Cornell Chronicle."}
  - {value: "Cornell University", role: "professor of science and technology studies", kind: university, years: "from 1990", certainty: 0.7, cites: [{source: S1, locator: "1990"}], how_known: "Cornell Chronicle."}
collaborators:
  - {value: "Wiebe E. Bijker, coauthor of the SCOT paper", relation: collaborator, roster_id: bijker-wiebe, certainty: 0.7, cites: [{source: S1, locator: "Wiebe E. Bijker"}], how_known: "Cornell Chronicle."}
  - {value: "Harry Collins, coauthor of The Golem", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Harry Collins"}], how_known: "Cornell Chronicle."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 1316"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The year of the SCOT paper was not on the pages opened."
    - "The place of death was not named."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."
    - "The year of the SCOT paper."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "Linda B. Glaser, Cornell Chronicle"
    citation: "Glaser, Linda B. 'Pioneering professor Trevor Pinch dies at 69.' Cornell Chronicle, 20 December 2021. Died Dec. 16. Born in Lisnaskea, Northern Ireland. Imperial College 1973. Manchester 1976. Bath Ph.D. 1982. Cornell from 1990. The Golem, 1993. Bernal Prize 2018. https://news.cornell.edu/stories/2021/12/pioneering-professor-trevor-pinch-dies-69"
    url: "https://news.cornell.edu/stories/2021/12/pioneering-professor-trevor-pinch-dies-69"
    accessed: 2026-12-26
    reliability_note: "A university news notice. Used for the birth place, the degrees, the books named, and the death."
    source_quality: "other"
    used_for: [basics, contribution, childhood, institutions]
  - id: S2
    type: secondary
    kind: other
    author: "Bangs Funeral Home, family obituary"
    citation: "Bangs Funeral Home. 'Trevor J. Pinch.' Jan 1, 1952 - Dec 16, 2021. Born January 1st, 1952 in Northern Ireland. Grew up in Rackheath. Parents teachers. Imperial College 1973. Cornell from 1990. Bernal Prize 2018. https://www.bangsfuneralhome.com/obituaries/trevor-pinch"
    url: "https://www.bangsfuneralhome.com/obituaries/trevor-pinch"
    accessed: 2026-12-26
    reliability_note: "A family obituary. Used for the birth date, the parents, and the childhood place."
    source_quality: "other"
    used_for: [identity, basics, childhood]
  - id: S3
    type: secondary
    kind: database
    author: "Library of Congress"
    citation: "Library of Congress Name Authority. Pinch, Trevor, 1952-2021. n81099695. Birth date 1952-01-01. Death date 2021-12-16. https://id.loc.gov/authorities/names/n81099695"
    url: "https://id.loc.gov/authorities/names/n81099695"
    accessed: 2026-12-26
    reliability_note: "A library authority record, read as JSON. Used for the birth and death dates."
    source_quality: "other"
    used_for: [basics]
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

# Trevor Pinch

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Trevor Pinch was born on 1 January 1952 and died on 16 December 2021 [S1][S2][S3]. The Golem appeared in 1993 [S1]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Imperial College, Bath, and Cornell [S1].

## Contribution and impact

The span used is 1993. The coarse band is 20c_late.

## Childhood and education

Northern Ireland, then Rackheath [S1][S2]. Imperial College, Manchester, and Bath [S1].

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

The pages used do not name a communal heritage.

## Timing

The age at the first lasting work is 41. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is sociology of science and technology [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. The year of the SCOT paper.

## Research log

- 2026-12-26: Read Cornell Chronicle, the family obituary, and the Library of Congress authority.
