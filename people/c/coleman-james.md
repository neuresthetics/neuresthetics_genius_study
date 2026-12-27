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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Education Next and a Graz biography page. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the listed work is sociology. Would not plot. Draft, not reviewed."}

identity:
  id: coleman-james
  display_name: "James Coleman"
  roster:
    canonical_name: "James Coleman"
    rank: 842
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: sociology
    field_bucket: social science
  full_name: {value: "James Samuel Coleman", certainty: 1.0, cites: [{source: S1, locator: "James Samuel Coleman"}, {source: S2, locator: "James Samuel Coleman"}], how_known: "Education Next and the Graz biography agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English and German."}
  aliases: []

basics:
  birth:
    date: {value: "1926-05-12", certainty: 0.7, cites: [{source: S2, locator: "12. Mai 1926"}], how_known: "The Graz biography. One source. Education Next gives the year 1926 and the state Indiana."}
    place: {value: "Bedford, Indiana", modern_name: "Bedford, Indiana, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S2, locator: "Bedford, Indiana"}], how_known: "The Graz biography. One source."}
  death:
    date: {value: "1995-03-25", certainty: 0.5, cites: [{source: S2, locator: "25. März 1995"}, {source: S1, locator: "March 1995"}], how_known: "The Graz page gives 25 March 1995. Education Next gives March 1995 and does not give the day. Held at 0.5 because the day rests on one page."}
    place: {value: "Chicago, Illinois", modern_name: "Chicago, Illinois, United States", certainty: 0.7, cites: [{source: S2, locator: "Chicago, Illinois"}], how_known: "The Graz biography. One source."}
  first_lasting_contribution_year: {value: 1966, certainty: 0.7, cites: [{source: S1, locator: "1966"}], how_known: "Equality of Educational Opportunity, 1966. Education Next. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1966"}], how_known: "1966 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Indiana"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "University of Chicago"}], how_known: "The later post is at Chicago. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He"}], how_known: "Education Next uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "Equality of Educational Opportunity"}], how_known: "The report named is in English."}
  occupations: {value: ["sociologist"], certainty: 0.7, cites: [{source: S1, locator: "sociologists"}], how_known: "Education Next."}

contribution:
  primary_domain: sociology
  era_bucket: 20c_late
  fields: {value: ["sociology of education", "social capital", "mathematical sociology"], certainty: 0.7, cites: [{source: S1, locator: "1966"}, {source: S1, locator: "1975"}], how_known: "From the Coleman Report to the 1975 follow-up. The window sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Equality of Educational Opportunity, the Coleman Report", year: 1966, kind: work, lasting: "Education Next says the report found that family background had a greater influence on achievement than school resources.", certainty: 0.7, cites: [{source: S1, locator: "1966"}], how_known: "Education Next. The report was not opened."}
  evidence_of_impact:
    - {value: "President of the American Sociological Association, 1990.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1990"}], how_known: "Education Next."}
  major_works:
    - {value: "Equality of Educational Opportunity", year: 1966, kind: other, certainty: 0.7, cites: [{source: S1, locator: "1966"}], how_known: "Education Next."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Coleman Report is lasting original work in the sociology of education.", certainty: 0.7, cites: [{source: S1, locator: "Coleman Report"}], how_known: "Education Next."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion. The Graz page lists Religion as juedisch. That is a lexicon label, not a household statement."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: "Education Next says his father was a teacher and coach, then left education for manufacturing, and the family moved often.", certainty: 0.7, cites: [{source: S1, locator: "teacher and coach"}], how_known: "Education Next."}
  schooling:
    - {value: "duPont Manual High School, Louisville, graduated 1944.", stage: "grammar or secondary school", years: "to 1944", certainty: 0.7, cites: [{source: S1, locator: "1944"}], how_known: "Education Next."}
    - {value: "Purdue University, chemical engineering, 1949.", stage: university, years: "to 1949", certainty: 0.7, cites: [{source: S1, locator: "1949"}], how_known: "Education Next."}
    - {value: "Columbia University, Ph.D. in sociology, 1955.", stage: university, years: "to 1955", certainty: 0.7, cites: [{source: S1, locator: "1955"}], how_known: "Education Next."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Indiana"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1966-1975", certainty: 0.7, cites: [{source: S1, locator: "1966"}, {source: S1, locator: "1975"}], how_known: "From the Coleman Report to the 1975 follow-up named by Education Next."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "Education Next reports his argument that religious schools can supply social capital. That is a sociological claim, not a creed."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened. The Graz religion label is not his own words.", note: "The Graz line Religion: juedisch was not used as a code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: JUDA, reason: "The Graz lexicon label. Not scored."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contribution is a work of sociology. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not settle a heritage label."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The Graz religion label was not used as a heritage fact."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1966-1975", certainty: 0.7, cites: [{source: S1, locator: "1966"}, {source: S1, locator: "1975"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 40, certainty: 0.7, cites: [{source: S2, locator: "1926"}, {source: S1, locator: "1966"}], how_known: "1966 minus 1926."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "the page"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is sociology.", certainty: 0.7, cites: [{source: S1, locator: "sociologists"}], how_known: "Education Next. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the page"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the page"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A sociologist with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The social-capital argument is Lane A context."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation in his own words."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Purdue University", role: "student", kind: university, years: "to 1949", certainty: 0.7, cites: [{source: S1, locator: "Purdue"}], how_known: "Education Next."}
  - {value: "Columbia University", role: "student", kind: university, years: "to 1955", certainty: 0.7, cites: [{source: S1, locator: "Columbia"}], how_known: "Education Next."}
  - {value: "Johns Hopkins University", role: "professor", kind: university, years: "1959-1973", certainty: 0.7, cites: [{source: S1, locator: "1959"}], how_known: "Education Next."}
  - {value: "University of Chicago", role: "professor", kind: university, years: "1973-1995", certainty: 0.7, cites: [{source: S1, locator: "1973"}], how_known: "Education Next."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 842"}], how_known: "The study roster."}
  controversies:
    - {value: "Education Next says the 1975 follow-up drew a vitriolic response, including an attempt to expel him from the American Sociological Association.", certainty: 0.7, cites: [{source: S1, locator: "1976"}], how_known: "Education Next."}
  data_quality_flags:
    - "Education Next gives the death as March 1995. The Graz page gives 25 March 1995."
    - "The Graz page lists Religion as juedisch. That label was not used as a code."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."
    - "The Graz religion label, checked against a sentence of his."

sources:
  - id: S1
    type: secondary
    kind: other
    author: "Sally B. Kilgore"
    citation: "Education Next. 'The Life and Times of James S. Coleman.' Born in Indiana in 1926. Equality of Educational Opportunity, 1966. Died March 1995. https://www.educationnext.org/life-times-james-s-coleman-school-policy-research/"
    url: "https://www.educationnext.org/life-times-james-s-coleman-school-policy-research/"
    accessed: 2026-12-26
    reliability_note: "A signed magazine article. Used for the life and the report."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, timing, institutions, review]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "AGSO, University of Graz"
    citation: "AGSO, University of Graz. 'Biografie James S. Coleman.' Born 12 May 1926, Bedford, Indiana. Died 25 March 1995, Chicago. https://agso.uni-graz.at/archive/lexikon/klassiker/coleman/07bio.htm"
    url: "https://agso.uni-graz.at/archive/lexikon/klassiker/coleman/07bio.htm"
    accessed: 2026-12-26
    reliability_note: "A university lexicon page. Used for the birth date and place, and the death day."
    source_quality: "reference entry"
    used_for: [identity, basics]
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

# James Coleman

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

James Samuel Coleman was born on 12 May 1926 in Bedford, Indiana, and died on 25 March 1995 in Chicago [S2][S1]. Equality of Educational Opportunity appeared in 1966 [S1]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Purdue, Columbia, Johns Hopkins, and Chicago [S1].

## Contribution and impact

The span used is 1966-1975. The coarse band is 20c_late.

## Childhood and education

Manual High School, Purdue, and Columbia [S1].

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

The pages used do not settle a heritage line.

## Timing

The age at the first lasting work is 40. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is sociology [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. The Graz religion label.

## Research log

- 2026-12-26: Read the Education Next article and the Graz biography page.
