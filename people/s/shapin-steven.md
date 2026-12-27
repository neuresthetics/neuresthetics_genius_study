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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Harvard Gazette, Encyclopedia.com, and the Library of Congress. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the listed work is history and sociology of science. Would not plot. Draft, not reviewed."}

identity:
  id: shapin-steven
  display_name: "Steven Shapin"
  roster:
    canonical_name: "Steven Shapin"
    rank: 1261
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-sociology
    field_bucket: history
  full_name: {value: "Steven Shapin", certainty: 1.0, cites: [{source: S1, locator: "Steven Shapin"}, {source: S2, locator: "SHAPIN, Steven"}], how_known: "The Harvard Gazette and Encyclopedia.com agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1943-09-11", certainty: 0.7, cites: [{source: S3, locator: "1943-09-11"}], how_known: "The Library of Congress authority. One source. Encyclopedia.com gives the year only."}
    place: {value: "New York", modern_name: "New York, New York, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S3, locator: "New York"}], how_known: "The Library of Congress authority. One source."}
  death:
    date: {value: UNKNOWN, how_known: "The Harvard Gazette of 2014 describes a living professor. Living as of 2026-12-26."}
    place: {value: UNKNOWN, how_known: "Not applicable while living, on the pages used."}
  first_lasting_contribution_year: {value: 1985, certainty: 0.7, cites: [{source: S2, locator: "1985"}], how_known: "Leviathan and the Air-Pump, with Simon Schaffer, 1985. Encyclopedia.com. One source. Natural Order, 1979, is listed there as an edited book."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1985"}], how_known: "1985 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S3, locator: "New York"}], how_known: "New York is in the United States, North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Harvard faculty in 2004"}], how_known: "The later chair is at Harvard. Earlier posts were at Edinburgh and San Diego."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he joined"}], how_known: "The Harvard Gazette uses he."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S2, locator: "Leviathan and the Air-Pump"}], how_known: "The books named are in English. Held at 0.5."}
  occupations: {value: ["historian", "sociologist"], certainty: 0.7, cites: [{source: S2, locator: "historian, sociologist"}], how_known: "Encyclopedia.com."}

contribution:
  primary_domain: history
  era_bucket: 20c_late
  fields: {value: ["history of science", "sociology of science"], certainty: 0.7, cites: [{source: S2, locator: "1985"}, {source: S2, locator: "1996"}], how_known: "From Leviathan and the Air-Pump to The Scientific Revolution. The dated window 1985-1996 sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Leviathan and the Air-Pump: Hobbes, Boyle, and the Experimental Life, with Simon Schaffer", year: 1985, kind: work, lasting: "The Harvard Gazette calls it the book he is best known for.", certainty: 0.7, cites: [{source: S2, locator: "1985"}, {source: S1, locator: "Leviathan and the Air-Pump"}], how_known: "Encyclopedia.com for the year. The Gazette for the standing. The book was not opened."}
    - {value: "A Social History of Truth: Civility and Science in Seventeenth-Century England", year: 1994, kind: work, lasting: "Encyclopedia.com lists the book. The Gazette names it among his works.", certainty: 0.7, cites: [{source: S2, locator: "1994"}], how_known: "Encyclopedia.com. The book was not opened."}
    - {value: "The Scientific Revolution", year: 1996, kind: work, lasting: "Encyclopedia.com lists the book.", certainty: 0.7, cites: [{source: S2, locator: "1996"}], how_known: "Encyclopedia.com. The book was not opened."}
  evidence_of_impact:
    - {value: "Sarton Medal, 2014.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "2014"}], how_known: "The Harvard Gazette."}
  major_works:
    - {value: "Leviathan and the Air-Pump", year: 1985, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1985"}], how_known: "Encyclopedia.com."}
    - {value: "A Social History of Truth", year: 1994, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1994"}], how_known: "Encyclopedia.com."}
  honours:
    - {value: "Sarton Medal, 2014.", year: 2014, certainty: 0.7, cites: [{source: S1, locator: "2014"}], how_known: "The Harvard Gazette."}
  definition_fit: {value: "clearly meets", rationale: "Leviathan and the Air-Pump and the later books are lasting original work in the history and sociology of science.", certainty: 0.7, cites: [{source: S1, locator: "lifetime of scholarly achievement"}], how_known: "The Harvard Gazette."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe the household."}
  schooling:
    - {value: "University of Pennsylvania, Ph.D.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "University of Pennsylvania"}], how_known: "The Harvard Gazette. The year was not on that page."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1985-1996", certainty: 0.7, cites: [{source: S2, locator: "1985"}, {source: S2, locator: "1996"}], how_known: "From Leviathan and the Air-Pump to The Scientific Revolution, the dated books on Encyclopedia.com."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how science stands to religion. A publisher interview describes Christian conceptions of Nature as God's Book. That is a historian's account of other people."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated."}
    - {code: JUDA, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of history and sociology of science. No sentence of his on whether events have exceptions was read."}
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
  major_work_period: {value: "1985-1996", certainty: 0.7, cites: [{source: S2, locator: "1985"}, {source: S2, locator: "1996"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 42, certainty: 0.7, cites: [{source: S3, locator: "1943"}, {source: S2, locator: "1985"}], how_known: "1985 minus 1943."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Shapin"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history and sociology of science.", certainty: 0.7, cites: [{source: S2, locator: "historian, sociologist"}], how_known: "Encyclopedia.com. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Pennsylvania"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Shapin"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Gazette is Lane A."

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
  - {value: "University of Pennsylvania", role: "student", kind: university, certainty: 0.7, cites: [{source: S1, locator: "University of Pennsylvania"}], how_known: "The Harvard Gazette. Years not given there."}
  - {value: "University of Edinburgh", role: "faculty, Science Studies Unit", kind: university, certainty: 0.7, cites: [{source: S1, locator: "University of Edinburgh"}], how_known: "The Harvard Gazette. Years not given there."}
  - {value: "University of California, San Diego", role: "professor of sociology", kind: university, certainty: 0.7, cites: [{source: S1, locator: "San Diego"}, {source: S2, locator: "San Diego"}], how_known: "The Gazette and Encyclopedia.com."}
  - {value: "Harvard University", role: "professor of the history of science", kind: university, years: "from 2004", certainty: 0.7, cites: [{source: S1, locator: "2004"}], how_known: "The Harvard Gazette."}
collaborators:
  - {value: "Simon Schaffer, coauthor of Leviathan and the Air-Pump", relation: collaborator, roster_id: schaffer-simon, certainty: 0.7, cites: [{source: S1, locator: "Simon Schaffer"}], how_known: "The Harvard Gazette."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 1261"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Harvard faculty CV page refused a fetch. Posts and book years rest on the Gazette and Encyclopedia.com."
    - "The Pennsylvania doctorate year was not on the Gazette page."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."
    - "The year of the Pennsylvania Ph.D."

sources:
  - id: S1
    type: secondary
    kind: other
    author: "Peter Reuell, Harvard Gazette"
    citation: "Reuell, Peter. 'A lifetime of scholarship, recognized.' Harvard Gazette, 18 November 2014. Steven Shapin receives the 2014 Sarton Medal. Ph.D. from the University of Pennsylvania. Faculty at Edinburgh and San Diego. Harvard from 2004. Leviathan and the Air-Pump with Simon Schaffer. https://news.harvard.edu/gazette/story/2014/11/a-lifetime-of-scholarship-recognized/"
    url: "https://news.harvard.edu/gazette/story/2014/11/a-lifetime-of-scholarship-recognized/"
    accessed: 2026-12-26
    reliability_note: "A university news story. Used for the posts, the Sarton Medal, and the book he is best known for."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Encyclopedia.com, Writers Directory"
    citation: "Encyclopedia.com. 'Shapin, Steven.' American, b. 1943. Leviathan and the Air-Pump, 1985. A Social History of Truth, 1994. The Scientific Revolution, 1996. Editor, Natural Order, 1979. https://www.encyclopedia.com/arts/culture-magazines/shapin-steven"
    url: "https://www.encyclopedia.com/arts/culture-magazines/shapin-steven"
    accessed: 2026-12-26
    reliability_note: "A reference entry from the Writers Directory. Used for the birth year and the book years. The address is the older San Diego post."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing]
  - id: S3
    type: secondary
    kind: database
    author: "Library of Congress"
    citation: "Library of Congress Name Authority. Shapin, Steven. n78069419. Birth date 1943-09-11. Birth place New York (N.Y.). https://id.loc.gov/authorities/names/n78069419"
    url: "https://id.loc.gov/authorities/names/n78069419"
    accessed: 2026-12-26
    reliability_note: "A library authority record, read as JSON. Used for the birth date and place."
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

# Steven Shapin

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Steven Shapin was born on 11 September 1943 in New York [S3]. Leviathan and the Air-Pump appeared in 1985 [S2]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Pennsylvania, Edinburgh, San Diego, and Harvard [S1].

## Contribution and impact

The span used is 1985-1996. The coarse band is 20c_late.

## Childhood and education

The childhood pages used do not describe the household. The Pennsylvania doctorate is named without a year [S1].

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

The pages used do not name a communal heritage.

## Timing

The age at the first lasting work is 42. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history and sociology of science [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. The year of the Pennsylvania Ph.D.

## Research log

- 2026-12-26: Read the Harvard Gazette, Encyclopedia.com, and the Library of Congress authority. The Harvard faculty CV page refused a fetch.
