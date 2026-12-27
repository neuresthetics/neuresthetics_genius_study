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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from MIT News and the National Academy of Engineering memorial. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the listed work is history of technology. Would not plot. Draft, not reviewed."}

identity:
  id: hughes-thomas
  display_name: "Thomas Hughes"
  roster:
    canonical_name: "Thomas Hughes"
    rank: 1297
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-history
    field_bucket: history
  full_name: {value: "Thomas Parke Hughes", certainty: 1.0, cites: [{source: S1, locator: "Thomas Parke Hughes"}, {source: S2, locator: "THOMAS PARKE HUGHES"}], how_known: "MIT News and the National Academy memorial agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1923-09-13", certainty: 0.7, cites: [{source: S2, locator: "September 13, 1923"}], how_known: "The National Academy memorial. One source. MIT News gives the year 1923."}
    place: {value: "Richmond, Virginia", modern_name: "Richmond, Virginia, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "Richmond"}, {source: S2, locator: "Richmond"}], how_known: "MIT News and the National Academy memorial agree."}
  death:
    date: {value: "2014-02-03", certainty: 1.0, cites: [{source: S1, locator: "Feb. 3, 2014"}, {source: S2, locator: "February 3, 2014"}], how_known: "MIT News and the National Academy memorial agree."}
    place: {value: UNKNOWN, how_known: "The pages used do not name the place of death."}
  first_lasting_contribution_year: {value: 1971, certainty: 1.0, cites: [{source: S1, locator: "1971"}, {source: S2, locator: "1971"}], how_known: "Elmer Ambrose Sperry: Inventor and Engineer, 1971. MIT News and the National Academy agree."}
  era_bucket: {value: "1950 on", certainty: 1.0, cites: [{source: S1, locator: "1971"}, {source: S2, locator: "1971"}], how_known: "1971 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "Virginia"}, {source: S2, locator: "Virginia"}], how_known: "Virginia is in the United States, North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "University of Pennsylvania"}], how_known: "The long post is at Pennsylvania. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He came"}], how_known: "MIT News uses he."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Networks of Power"}], how_known: "The books named are in English. Held at 0.5."}
  occupations: {value: ["historian of technology"], certainty: 0.7, cites: [{source: S1, locator: "historian of technology"}], how_known: "MIT News."}

contribution:
  primary_domain: history
  era_bucket: 20c_late
  fields: {value: ["history of technology"], certainty: 0.7, cites: [{source: S1, locator: "1971"}, {source: S1, locator: "1983"}], how_known: "From the Sperry biography to Networks of Power. The dated window 1971-1998 sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Elmer Ambrose Sperry: Inventor and Engineer", year: 1971, kind: work, lasting: "The National Academy records the Dexter Prize of 1972 for this book.", certainty: 1.0, cites: [{source: S1, locator: "1971"}, {source: S2, locator: "1971"}], how_known: "MIT News and the National Academy. The book was not opened."}
    - {value: "Networks of Power: Electrification in Western Society, 1880-1930", year: 1983, kind: work, lasting: "MIT News says the book sealed his pre-eminence. The National Academy records the Dexter Prize of 1985.", certainty: 1.0, cites: [{source: S1, locator: "1983"}, {source: S2, locator: "1983"}], how_known: "MIT News and the National Academy. The book was not opened."}
    - {value: "American Genesis: A Century of Invention and Technological Enthusiasm, 1870-1970", year: 1989, kind: work, lasting: "A finalist for the 1990 Pulitzer Prize in history.", certainty: 1.0, cites: [{source: S1, locator: "1989"}, {source: S2, locator: "1989"}], how_known: "MIT News and the National Academy. The book was not opened."}
  evidence_of_impact:
    - {value: "Leonardo da Vinci Medal, 1985. Dexter Prize, 1972 and 1985. Pulitzer finalist, 1990.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "1985"}, {source: S1, locator: "Pulitzer"}], how_known: "The National Academy and MIT News."}
  major_works:
    - {value: "Networks of Power", year: 1983, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1983"}, {source: S2, locator: "1983"}], how_known: "MIT News and the National Academy."}
  honours:
    - {value: "Leonardo da Vinci Medal, 1985.", year: 1985, certainty: 0.7, cites: [{source: S2, locator: "Leonardo da Vinci Medal"}], how_known: "The National Academy."}
  definition_fit: {value: "clearly meets", rationale: "Networks of Power and the Sperry biography are lasting original work in the history of technology.", certainty: 0.7, cites: [{source: S1, locator: "pre-eminent"}], how_known: "MIT News."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: "Born and raised in Richmond, Virginia.", certainty: 0.7, cites: [{source: S1, locator: "Born and raised in Richmond"}], how_known: "MIT News."}
  schooling:
    - {value: "University of Virginia, mechanical engineering, 1947. Ph.D. in modern European history, 1953.", stage: university, years: "to 1953", certainty: 0.7, cites: [{source: S2, locator: "1947"}, {source: S1, locator: "1953"}], how_known: "The National Academy for the engineering degree. MIT News for the doctorate."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "Undergraduate degree in mechanical engineering.", certainty: 0.7, cites: [{source: S1, locator: "mechanical engineering"}], how_known: "MIT News."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events:
    - {value: "Served in the U.S. Navy during the Second World War.", certainty: 0.7, cites: [{source: S1, locator: "Navy"}], how_known: "MIT News."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1971-1998", certainty: 0.7, cites: [{source: S1, locator: "1971"}, {source: S1, locator: "1998"}], how_known: "From the Sperry biography to Rescuing Prometheus."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "MIT News reports that he discussed technological sin in a seminar. That report is a colleague's recollection, not a sentence of his on God."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God. The seminar remark on technological sin is reported speech."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of history of technology. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not name a communal heritage. MIT News calls him a Southern gentleman."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1971-1998", certainty: 0.7, cites: [{source: S1, locator: "1971"}, {source: S1, locator: "1998"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 48, certainty: 0.7, cites: [{source: S2, locator: "1923"}, {source: S1, locator: "1971"}], how_known: "1971 minus 1923."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Hughes"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history of technology.", certainty: 0.7, cites: [{source: S1, locator: "historian of technology"}], how_known: "MIT News. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Virginia"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Hughes"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The memorials are Lane A."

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
  - {value: "University of Virginia", role: "student", kind: university, years: "to 1953", certainty: 0.7, cites: [{source: S1, locator: "University of Virginia"}], how_known: "MIT News."}
  - {value: "Massachusetts Institute of Technology", role: "assistant professor, later distinguished visiting professor", kind: university, certainty: 0.7, cites: [{source: S1, locator: "MIT"}], how_known: "MIT News."}
  - {value: "University of Pennsylvania", role: "professor, later emeritus", kind: university, years: "1973-1994", certainty: 0.7, cites: [{source: S2, locator: "1973"}, {source: S2, locator: "1994"}], how_known: "The National Academy."}
collaborators:
  - {value: "Agatha Hughes, coeditor and wife", relation: family, certainty: 0.7, cites: [{source: S2, locator: "Agatha Hughes"}], how_known: "The National Academy."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 1297"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The place of death was not named on the pages opened."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "Rosalind Williams, MIT News"
    citation: "Williams, Rosalind. 'Tom Hughes: Remembering a non-lifer.' MIT News, 3 June 2014. Thomas Parke Hughes (1923-2014). Died Feb. 3, 2014. Born and raised in Richmond. Virginia engineering degree and doctorate in 1953. Sperry biography, 1971. Networks of Power, 1983. American Genesis, 1989. Rescuing Prometheus, 1998. https://news.mit.edu/2014/tom-hughes-remembering-non-lifer"
    url: "https://news.mit.edu/2014/tom-hughes-remembering-non-lifer"
    accessed: 2026-12-26
    reliability_note: "A university memorial by a colleague. Used for the life, the books, and the death date."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: secondary
    kind: other
    author: "Joel Moses, National Academy of Engineering"
    citation: "Moses, Joel. 'Thomas P. Hughes.' Memorial Tributes, Volume 20, 2016. September 13, 1923-February 3, 2014. Born Richmond. Virginia B.S. 1947, Ph.D. 1953. Sperry, 1971. Networks of Power, 1983. Penn from 1973, emeritus 1994. Leonardo da Vinci Medal, 1985. https://www.nationalacademies.org/read/23394/chapter/19"
    url: "https://www.nationalacademies.org/read/23394/chapter/19"
    accessed: 2026-12-26
    reliability_note: "An academy memorial. Used for the birth date, the degrees, the Penn years, and the medal."
    source_quality: "other"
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

# Thomas Hughes

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Thomas Hughes was born on 13 September 1923 in Richmond and died on 3 February 2014 [S1][S2]. The Sperry biography appeared in 1971 [S1][S2]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Virginia, MIT, and Pennsylvania [S1][S2].

## Contribution and impact

The span used is 1971-1998. The coarse band is 20c_late.

## Childhood and education

Richmond [S1]. Virginia [S1][S2].

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

The pages used do not name a communal heritage.

## Timing

The age at the first lasting work is 48. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history of technology [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God.

## Research log

- 2026-12-26: Read the MIT News memorial and the National Academy memorial.
