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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the MacArthur Foundation, Radcliffe, Encyclopedia.com, and the Nuclear Museum. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the listed work is history of science. Would not plot. Draft, not reviewed."}

identity:
  id: galison-peter
  display_name: "Peter Galison"
  roster:
    canonical_name: "Peter Galison"
    rank: 1115
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-history
    field_bucket: history
  full_name: {value: "Peter Louis Galison", certainty: 0.7, cites: [{source: S3, locator: "Peter (Louis)"}], how_known: "Encyclopedia.com. One source. The MacArthur page uses Peter L. Galison."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1955", certainty: 1.0, cites: [{source: S3, locator: "b. 1955"}, {source: S4, locator: "1955"}, {source: S5, locator: "1955-"}], how_known: "Encyclopedia.com, the Nuclear Museum, and the Library of Congress heading agree on 1955. The day was not on the pages opened."}
    place: {value: "New York", modern_name: "New York, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S4, locator: "Born in New York"}], how_known: "The Nuclear Museum. One source. The city is not further specified on that timeline."}
  death:
    date: {value: UNKNOWN, how_known: "The Radcliffe page describes a living professor. Living as of 2026-12-26."}
    place: {value: UNKNOWN, how_known: "Not applicable while living, on the pages used."}
  first_lasting_contribution_year: {value: 1987, certainty: 1.0, cites: [{source: S1, locator: "1987"}, {source: S2, locator: "1987"}, {source: S3, locator: "1987"}], how_known: "How Experiments End, 1987. MacArthur, Radcliffe, and Encyclopedia.com agree."}
  era_bucket: {value: "1950 on", certainty: 1.0, cites: [{source: S1, locator: "1987"}, {source: S2, locator: "1987"}], how_known: "1987 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S4, locator: "New York"}], how_known: "New York is in the United States, North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Harvard University"}], how_known: "The later chair is at Harvard. Stanford was the earlier post."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He also served"}], how_known: "The MacArthur page uses he."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S2, locator: "How Experiments End"}], how_known: "The books named are in English. Held at 0.5."}
  occupations: {value: ["historian of science", "physicist"], certainty: 0.7, cites: [{source: S1, locator: "physicist and a historian of science"}], how_known: "The MacArthur Foundation."}

contribution:
  primary_domain: history
  era_bucket: 20c_late
  fields: {value: ["history of science", "history of physics"], certainty: 0.7, cites: [{source: S1, locator: "1987"}, {source: S2, locator: "1997"}], how_known: "From How Experiments End to Image and Logic. The dated window 1987-1997 sits in 20c_late."}
  lasting_original_contributions:
    - {value: "How Experiments End", year: 1987, kind: work, lasting: "MacArthur names the book as his first, on laboratory practices.", certainty: 0.7, cites: [{source: S1, locator: "1987"}], how_known: "The MacArthur Foundation. The book was not opened."}
    - {value: "Image and Logic: A Material Culture of Microphysics", year: 1997, kind: work, lasting: "Radcliffe and Encyclopedia.com date the book 1997.", certainty: 1.0, cites: [{source: S2, locator: "1997"}, {source: S3, locator: "1997"}], how_known: "Radcliffe and Encyclopedia.com. The book was not opened."}
  evidence_of_impact:
    - {value: "MacArthur Fellowship, 1997. Pfizer Award, 1998, for Image and Logic.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1997"}, {source: S2, locator: "1998"}], how_known: "MacArthur for the fellowship. Radcliffe for the Pfizer Award."}
  major_works:
    - {value: "How Experiments End", year: 1987, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1987"}, {source: S2, locator: "1987"}], how_known: "MacArthur and Radcliffe."}
    - {value: "Image and Logic", year: 1997, kind: book, certainty: 1.0, cites: [{source: S2, locator: "1997"}, {source: S3, locator: "1997"}], how_known: "Radcliffe and Encyclopedia.com."}
  honours:
    - {value: "MacArthur Fellowship, 1997.", year: 1997, certainty: 0.7, cites: [{source: S1, locator: "Class of 1997"}], how_known: "The MacArthur Foundation."}
  definition_fit: {value: "clearly meets", rationale: "How Experiments End and Image and Logic are lasting original work in the history of science.", certainty: 0.7, cites: [{source: S1, locator: "Historian of Science"}], how_known: "The MacArthur Foundation."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe the household."}
  schooling:
    - {value: "Harvard University, B.A. and M.A. 1977, Ph.D. 1983.", stage: university, years: "to 1983", certainty: 0.7, cites: [{source: S1, locator: "1983"}], how_known: "The MacArthur Foundation."}
    - {value: "University of Cambridge, M.Phil. 1978.", stage: university, years: "1978", certainty: 0.7, cites: [{source: S1, locator: "1978"}], how_known: "The MacArthur Foundation."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "Harvard degrees in physics and the history of science, on the Nuclear Museum page.", certainty: 0.7, cites: [{source: S4, locator: "Physics and the History of Science"}], how_known: "The Nuclear Museum."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1987-1997", certainty: 1.0, cites: [{source: S1, locator: "1987"}, {source: S2, locator: "1997"}], how_known: "From How Experiments End to Image and Logic."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how science stands to religion. Later talks discuss images in science, religion, and art. Those pages were not used to score a creed."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated."}
    - {code: JUDA, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of history of science. A Harvard doctorate in physics is not itself a listed lasting theory or result about natural systems (P30). No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not name a communal heritage."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1987-1997", certainty: 1.0, cites: [{source: S1, locator: "1987"}, {source: S2, locator: "1997"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 32, certainty: 1.0, cites: [{source: S3, locator: "1955"}, {source: S1, locator: "1987"}], how_known: "1987 minus 1955."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Galison"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history of science.", certainty: 0.7, cites: [{source: S1, locator: "Historian of Science"}], how_known: "The MacArthur Foundation. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Harvard"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Galison"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The MacArthur page is Lane A."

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
  - {value: "Harvard University", role: "student, then professor of the history of science and of physics", kind: university, years: "to 1983, and from 1992", certainty: 0.7, cites: [{source: S1, locator: "Harvard"}], how_known: "The MacArthur Foundation."}
  - {value: "University of Cambridge", role: "student", kind: university, years: "1978", certainty: 0.7, cites: [{source: S1, locator: "Cambridge"}], how_known: "The MacArthur Foundation."}
  - {value: "Stanford University", role: "faculty", kind: university, years: "1982-1992", certainty: 0.7, cites: [{source: S1, locator: "1982-92"}], how_known: "The MacArthur Foundation."}
collaborators:
  - {value: "Lorraine Daston, coauthor of Objectivity", relation: collaborator, roster_id: daston-lorraine, certainty: 0.7, cites: [{source: S2, locator: "Lorraine Daston"}], how_known: "Radcliffe."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S6, locator: "roster.csv rank 1115"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth day was not on the pages opened. The Library of Congress heading gives the year only."
    - "The Harvard department page refused a fetch."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."
    - "The birth day."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "John D. and Catherine T. MacArthur Foundation"
    citation: "MacArthur Foundation. 'Peter L. Galison.' Class of 1997. How Experiments End, 1987. Stanford 1982-92. Harvard B.A. 1977, M.A. 1977, Ph.D. 1983. Cambridge M.Phil. 1978. https://www.macfound.org/fellows/class-of-1997/peter-l-galison"
    url: "https://www.macfound.org/fellows/class-of-1997/peter-l-galison"
    accessed: 2026-12-26
    reliability_note: "A fellowship biography. Used for the degrees, the Stanford years, and How Experiments End."
    source_quality: "other"
    used_for: [basics, contribution, childhood, institutions]
  - id: S2
    type: secondary
    kind: institutional page
    author: "Radcliffe Institute for Advanced Study"
    citation: "Radcliffe Institute. 'Peter Galison.' 2009-2010 fellow. How Experiments End, 1987. Image and Logic, 1997. Objectivity with Lorraine Daston, 2007. Ph.D. 1983. MacArthur Fellow 1997. Pfizer Award 1998. https://www.radcliffe.harvard.edu/people/peter-galison"
    url: "https://www.radcliffe.harvard.edu/people/peter-galison"
    accessed: 2026-12-26
    reliability_note: "An institutional fellow page. Used for the book years and the Pfizer Award."
    source_quality: "other"
    used_for: [contribution, collaborators]
  - id: S3
    type: tertiary
    kind: encyclopedia
    author: "Encyclopedia.com, Writers Directory"
    citation: "Encyclopedia.com. 'Galison, Peter (Louis).' American, b. 1955. How Experiments End, 1987. Image and Logic, 1997. Stanford, then Harvard. https://www.encyclopedia.com/arts/culture-magazines/galison-peter-louis"
    url: "https://www.encyclopedia.com/arts/culture-magazines/galison-peter-louis"
    accessed: 2026-12-26
    reliability_note: "A reference entry. Used for the full name, the birth year, and the book years."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution]
  - id: S4
    type: secondary
    kind: institutional page
    author: "Atomic Heritage Foundation, Nuclear Museum"
    citation: "Nuclear Museum. 'Peter Galison.' Timeline: 1955 Born in New York. 1983 Ph.D. in Physics and History of Science from Harvard. https://ahf.nuclearmuseum.org/ahf/profile/peter-galison/"
    url: "https://ahf.nuclearmuseum.org/ahf/profile/peter-galison/"
    accessed: 2026-12-26
    reliability_note: "An institutional profile. Used for the birth year and place."
    source_quality: "other"
    used_for: [basics, childhood]
  - id: S5
    type: secondary
    kind: database
    author: "Library of Congress"
    citation: "Library of Congress Name Authority. Galison, Peter, 1955- . n85812057. https://id.loc.gov/authorities/names/n85812057"
    url: "https://id.loc.gov/authorities/names/n85812057"
    accessed: 2026-12-26
    reliability_note: "A library authority record, read as JSON. The heading gives the birth year. No birth place was on the record read."
    source_quality: "other"
    used_for: [basics]
  - id: S6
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

# Peter Galison

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Peter Galison was born in 1955 in New York [S3][S4]. How Experiments End appeared in 1987 [S1][S2]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Harvard, Cambridge, Stanford, and Harvard again [S1].

## Contribution and impact

The span used is 1987-1997. The coarse band is 20c_late.

## Childhood and education

The childhood pages used do not describe the household. Harvard and Cambridge [S1].

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

The pages used do not name a communal heritage.

## Timing

The age at the first lasting work is 32. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history of science [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. The birth day.

## Research log

- 2026-12-26: Read the MacArthur page, Radcliffe, Encyclopedia.com, the Nuclear Museum, and the Library of Congress authority.
