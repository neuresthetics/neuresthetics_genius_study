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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Indiana University and the Herald-Times obituary. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the listed work is history of science. Would not plot. Draft, not reviewed."}

identity:
  id: grant-edward
  display_name: "Edward Grant"
  roster:
    canonical_name: "Edward Grant"
    rank: 628
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-history
    field_bucket: history
  full_name: {value: "Edward Grant", certainty: 1.0, cites: [{source: S1, locator: "Edward Grant"}, {source: S2, locator: "Edward Grant"}], how_known: "Indiana and the Herald-Times agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1926-04-06", certainty: 0.7, cites: [{source: S2, locator: "April 6, 1926"}], how_known: "The Herald-Times. One source. Indiana gives the year only."}
    place: {value: "Canton, Ohio", modern_name: "Canton, Ohio, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S2, locator: "Canton, Ohio"}], how_known: "The Herald-Times. One source."}
  death:
    date: {value: "2020-06-21", certainty: 0.7, cites: [{source: S3, locator: "June 21, 2020"}], how_known: "Indiana's news notice. One source. The Herald-Times gives the age and does not repeat the day in the text opened."}
    place: {value: UNKNOWN, how_known: "The pages used do not name the place of death. The Herald-Times notice is headed Bloomington."}
  first_lasting_contribution_year: {value: 1971, certainty: 0.7, cites: [{source: S4, locator: "1971"}], how_known: "Physical Science in the Middle Ages, Wiley, 1971. Wellcome Collection. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S4, locator: "1971"}], how_known: "1971 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Ohio"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Indiana University"}], how_known: "The long post is at Indiana. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "He"}], how_known: "The Herald-Times uses he."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S4, locator: "Physical science in the Middle Ages"}], how_known: "The book named is in English. Held at 0.5."}
  occupations: {value: ["historian of science"], certainty: 0.7, cites: [{source: S1, locator: "Historian of Science"}], how_known: "Indiana."}

contribution:
  primary_domain: history
  era_bucket: 20c_late
  fields: {value: ["medieval science", "natural philosophy", "science and religion"], certainty: 0.7, cites: [{source: S4, locator: "1971"}, {source: S1, locator: "Much Ado About Nothing"}], how_known: "From Physical Science in the Middle Ages to the later books named by Indiana. The window sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Physical Science in the Middle Ages", year: 1971, kind: work, lasting: "Wellcome dates the Wiley edition 1971.", certainty: 0.7, cites: [{source: S4, locator: "1971"}], how_known: "Wellcome Collection. The book was not opened."}
    - {value: "Much Ado About Nothing: Theories of Space and Vacuum from the Middle Ages to the Scientific Revolution", kind: work, lasting: "Indiana names the book among his numerous books.", certainty: 0.7, cites: [{source: S1, locator: "Much Ado About Nothing"}], how_known: "Indiana. The year was not on the page used. The book was not opened."}
  evidence_of_impact:
    - {value: "George Sarton Medal, 1992.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1992"}], how_known: "Indiana."}
  major_works:
    - {value: "Physical Science in the Middle Ages", year: 1971, kind: book, certainty: 0.7, cites: [{source: S4, locator: "1971"}], how_known: "Wellcome Collection."}
  honours:
    - {value: "George Sarton Medal, 1992.", certainty: 0.7, cites: [{source: S1, locator: "Sarton Medal"}], how_known: "Indiana."}
  definition_fit: {value: "clearly meets", rationale: "Physical Science in the Middle Ages and the later books are lasting original work in the history of science.", certainty: 0.7, cites: [{source: S1, locator: "distinguished medievalist"}], how_known: "Indiana."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion. The Herald-Times says the parents were Hungarian."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Born to Hungarian parents. The family moved to New York City when he was six months old.", certainty: 0.7, cites: [{source: S2, locator: "Hungarian parents"}], how_known: "The Herald-Times."}
  household_circumstances: {value: "He grew up in the Bronx.", certainty: 0.7, cites: [{source: S2, locator: "Bronx"}], how_known: "The Herald-Times."}
  schooling:
    - {value: "Trade school, finished in order to enlist in the Navy.", stage: other, certainty: 0.7, cites: [{source: S2, locator: "trade school"}], how_known: "The Herald-Times."}
    - {value: "City College of New York, graduated 1951.", stage: university, years: "to 1951", certainty: 0.7, cites: [{source: S1, locator: "1951"}], how_known: "Indiana."}
    - {value: "University of Wisconsin, master's and doctorate, 1957.", stage: university, years: "to 1957", certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "Indiana."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events:
    - {value: "Served as a radar man on the USS San Jacinto in the Pacific during the Second World War.", certainty: 0.7, cites: [{source: S2, locator: "San Jacinto"}], how_known: "The Herald-Times."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1971", certainty: 0.7, cites: [{source: S4, locator: "1971"}], how_known: "The one dated lasting contribution is the 1971 book. Much Ado About Nothing was not dated on the page used."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how science stands to religion. Indiana says he wrote for The New Catholic Encyclopedia. That is a venue, not his creed."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated."}
    - {code: JUDA, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of history of science. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Hungarian parents, on the Herald-Times.", certainty: 0.7, cites: [{source: S2, locator: "Hungarian"}], how_known: "The Herald-Times. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1971", certainty: 0.7, cites: [{source: S4, locator: "1971"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 45, certainty: 0.7, cites: [{source: S2, locator: "1926"}, {source: S4, locator: "1971"}], how_known: "1971 minus 1926."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Grant"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history of science.", certainty: 0.7, cites: [{source: S1, locator: "Historian of Science"}], how_known: "Indiana. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Wisconsin"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Grant"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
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
  - {value: "City College of New York", role: "student", kind: university, years: "to 1951", certainty: 0.7, cites: [{source: S1, locator: "City College"}], how_known: "Indiana."}
  - {value: "University of Wisconsin", role: "student", kind: university, years: "to 1957", certainty: 0.7, cites: [{source: S1, locator: "Wisconsin"}], how_known: "Indiana."}
  - {value: "Indiana University", role: "professor, then emeritus", kind: university, years: "1959-2001", certainty: 0.5, cites: [{source: S1, locator: "1960"}, {source: S3, locator: "1959"}], how_known: "The memoriam says the faculty years began in 1960. The news notice says 1959. Held at 0.5."}
collaborators:
  - {value: "Marshall Clagett", relation: "mentor or employer", certainty: 0.7, cites: [{source: S1, locator: "Marshall Clagett"}], how_known: "Indiana."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 628"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Indiana's memoriam starts the faculty years in 1960. The news notice starts the teaching career in 1959."
    - "The death place was not named on the pages opened."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."
    - "The year of Much Ado About Nothing."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "Indiana University, Department of History and Philosophy of Science and Medicine"
    citation: "Indiana University. 'Ed Grant.' Born 1926. City College, 1951. Wisconsin doctorate, 1957. Indiana faculty. Much Ado About Nothing. Sarton Medal, 1992. Died 2020. https://hpsc.indiana.edu/about/memoriam/grant-ed.html"
    url: "https://hpsc.indiana.edu/about/memoriam/grant-ed.html"
    accessed: 2026-12-26
    reliability_note: "A departmental memoriam. Used for the degrees, the books named, and the medal."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: secondary
    kind: other
    author: "Herald-Times"
    citation: "Herald-Times. 'Edward Grant, 94.' 1 August 2020. Born April 6, 1926, Canton, Ohio. Hungarian parents. Bronx. Navy. City College. Wisconsin Ph.D. Indiana from 1959. https://www.heraldtimesonline.com/obituaries/story-obituaries-2020-08-01-edward-grant-94-43852107"
    url: "https://www.heraldtimesonline.com/obituaries/story-obituaries-2020-08-01-edward-grant-94-43852107"
    accessed: 2026-12-26
    reliability_note: "A family obituary. Used for the birth date and place, the parents, and the early life."
    source_quality: "other"
    used_for: [identity, basics, childhood, heritage]
  - id: S3
    type: secondary
    kind: institutional page
    author: "Indiana University"
    citation: "Indiana University HPS. 'Edward Grant (1926-2020).' 22 June 2020. Passed away on June 21, 2020. Teaching career beginning in 1959. https://hpsc.indiana.edu/news-events/news/news-archive/ed-grant-obituary-2020.html"
    url: "https://hpsc.indiana.edu/news-events/news/news-archive/ed-grant-obituary-2020.html"
    accessed: 2026-12-26
    reliability_note: "A departmental news notice. Used for the death date."
    source_quality: "other"
    used_for: [basics, institutions]
  - id: S4
    type: secondary
    kind: database
    author: "Wellcome Collection"
    citation: "Wellcome Collection. Physical science in the Middle Ages. Edward Grant. New York: Wiley, 1971. https://wellcomecollection.org/works/bfdcup8m"
    url: "https://wellcomecollection.org/works/bfdcup8m"
    accessed: 2026-12-26
    reliability_note: "A library catalog record. Used for the 1971 date."
    source_quality: "other"
    used_for: [contribution, timing]
  - id: S5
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

# Edward Grant

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Edward Grant was born on 6 April 1926 in Canton, Ohio, and died on 21 June 2020 [S2][S3]. Physical Science in the Middle Ages appeared in 1971 [S4]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

City College, Wisconsin, and Indiana [S1][S2].

## Contribution and impact

The span used is 1971. The coarse band is 20c_late.

## Childhood and education

Canton, then the Bronx [S2]. City College and Wisconsin [S1].

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

The Hungarian parents are the heritage line [S2]. Context only.

## Timing

The age at the first lasting work is 45. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history of science [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. The year of Much Ado About Nothing.

## Research log

- 2026-12-26: Read the Indiana pages, the Herald-Times obituary, and the Wellcome record.
