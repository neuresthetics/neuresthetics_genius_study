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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Radcliffe, the Library of Congress, Princeton, and Wellcome. A UNKNOWN: no sentence of hers on God was read. B UNKNOWN: the listed work is history of science. Would not plot. Draft, not reviewed."}

identity:
  id: park-katharine
  display_name: "Katharine Park"
  roster:
    canonical_name: "Katharine Park"
    rank: 940
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-history
    field_bucket: history
  full_name: {value: "Katharine Park", certainty: 1.0, cites: [{source: S1, locator: "Katharine Park"}, {source: S2, locator: "Park, Katharine"}], how_known: "Radcliffe and the Library of Congress agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases:
    - {name: "Katharine Park Dyer", kind: other, cites: [{source: S2, locator: "Dyer, Katharine Park"}]}

basics:
  birth:
    date: {value: "1950-06-24", certainty: 0.7, cites: [{source: S2, locator: "1950-06-24"}], how_known: "The Library of Congress authority. One source."}
    place: {value: UNKNOWN, how_known: "The Library of Congress gives the United States as an associated locale, not a birth place. Radcliffe does not name a birth place."}
  death:
    date: {value: UNKNOWN, how_known: "The Radcliffe page describes a living professor. Living as of 2026-12-26."}
    place: {value: UNKNOWN, how_known: "Not applicable while living, on the pages used."}
  first_lasting_contribution_year: {value: 1985, certainty: 1.0, cites: [{source: S3, locator: "Originally published in 1985"}, {source: S4, locator: "1985"}], how_known: "Doctors and Medicine in Early Renaissance Florence, Princeton, 1985. Princeton University Press and Wellcome agree."}
  era_bucket: {value: "1950 on", certainty: 1.0, cites: [{source: S3, locator: "1985"}, {source: S4, locator: "1985"}], how_known: "1985 is in this bucket (P2)."}
  region_of_birth: {value: UNKNOWN, how_known: "The birth place was not named on the pages opened."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Harvard University"}], how_known: "The long post is at Harvard. The United States is North America."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S1, locator: "she teaches"}], how_known: "Radcliffe uses she."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S3, locator: "Doctors and Medicine"}], how_known: "The book named is in English. Held at 0.5."}
  occupations: {value: ["historian of science"], certainty: 0.7, cites: [{source: S1, locator: "History of Science"}], how_known: "Radcliffe."}

contribution:
  primary_domain: history
  era_bucket: 20c_late
  fields: {value: ["history of science", "history of medicine"], certainty: 0.7, cites: [{source: S3, locator: "1985"}, {source: S1, locator: "1998"}], how_known: "From Doctors and Medicine to Wonders and the Order of Nature. The dated window 1985-1998 sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Doctors and Medicine in Early Renaissance Florence", year: 1985, kind: work, lasting: "Princeton describes it as a social, intellectual, and institutional history of medicine in Florence.", certainty: 1.0, cites: [{source: S3, locator: "1985"}, {source: S4, locator: "1985"}], how_known: "Princeton and Wellcome. The book was not opened."}
    - {value: "Wonders and the Order of Nature, 1150-1750, with Lorraine Daston", year: 1998, kind: work, lasting: "Radcliffe records the Pfizer Prize and the Bainton Prize for this book.", certainty: 0.7, cites: [{source: S1, locator: "1998"}], how_known: "Radcliffe. The book was not opened."}
  evidence_of_impact:
    - {value: "Pfizer Prize and Bainton Prize for Wonders and the Order of Nature. Fellow of the American Academy of Arts and Sciences.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Pfizer Prize"}], how_known: "Radcliffe."}
  major_works:
    - {value: "Doctors and Medicine in Early Renaissance Florence", year: 1985, kind: book, certainty: 1.0, cites: [{source: S3, locator: "1985"}, {source: S4, locator: "1985"}], how_known: "Princeton and Wellcome."}
    - {value: "Wonders and the Order of Nature", year: 1998, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1998"}], how_known: "Radcliffe."}
  honours:
    - {value: "Pfizer Prize, for Wonders and the Order of Nature.", certainty: 0.7, cites: [{source: S1, locator: "Pfizer Prize"}], how_known: "Radcliffe. Year of the prize not given on that page."}
  definition_fit: {value: "clearly meets", rationale: "Doctors and Medicine and Wonders and the Order of Nature are lasting original work in the history of science and medicine.", certainty: 0.7, cites: [{source: S1, locator: "Pfizer Prize"}], how_known: "Radcliffe."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe the household."}
  schooling:
    - {value: "University of London, Warburg Institute, M.Phil.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "MPhil"}], how_known: "Radcliffe. The year was not on that page."}
    - {value: "Harvard University, Ph.D.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "PhD"}], how_known: "Radcliffe. The year was not on that page."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1985-1998", certainty: 0.7, cites: [{source: S3, locator: "1985"}, {source: S1, locator: "1998"}], how_known: "From Doctors and Medicine to Wonders and the Order of Nature."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of hers on how science stands to religion. The Radcliffe project describes medieval religious culture around dissection. That is a historian's subject, not her creed."}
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
  major_work_period: {value: "1985-1998", certainty: 0.7, cites: [{source: S3, locator: "1985"}, {source: S1, locator: "1998"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 35, certainty: 0.7, cites: [{source: S2, locator: "1950"}, {source: S3, locator: "1985"}], how_known: "1985 minus 1950."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Park"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of hers on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history of science.", certainty: 0.7, cites: [{source: S1, locator: "History of Science"}], how_known: "Radcliffe. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Harvard"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of hers was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Park"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Radcliffe page is Lane A."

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
  - {value: "University of London, Warburg Institute", role: "student", kind: university, certainty: 0.7, cites: [{source: S1, locator: "University of London"}], how_known: "Radcliffe."}
  - {value: "Harvard University", role: "student, then professor of the history of science", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Harvard"}], how_known: "Radcliffe."}
collaborators:
  - {value: "Lorraine Daston, coauthor of Wonders and the Order of Nature", relation: collaborator, roster_id: daston-lorraine, certainty: 0.7, cites: [{source: S1, locator: "Lorraine Daston"}], how_known: "Radcliffe."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 940"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth place was not named on the pages opened."
    - "The Harvard department page refused a fetch."
  open_questions:
    - "A sentence of hers that places or denies God. That could score A."
    - "The birth place."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "Radcliffe Institute for Advanced Study"
    citation: "Radcliffe Institute. 'Katharine Park.' 2003-2004 fellow. Harvard professor. M.Phil. London. Ph.D. Harvard. Wonders and the Order of Nature, 1998, with Lorraine Daston. Pfizer Prize. https://www.radcliffe.harvard.edu/people/katharine-park"
    url: "https://www.radcliffe.harvard.edu/people/katharine-park"
    accessed: 2026-12-26
    reliability_note: "An institutional fellow page. Used for the degrees, the 1998 book, and the prizes."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, institutions, collaborators]
  - id: S2
    type: secondary
    kind: database
    author: "Library of Congress"
    citation: "Library of Congress Name Authority. Park, Katharine, 1950- . n84125917. Birth date 1950-06-24. Variant Dyer, Katharine Park. https://id.loc.gov/authorities/names/n84125917"
    url: "https://id.loc.gov/authorities/names/n84125917"
    accessed: 2026-12-26
    reliability_note: "A library authority record, read as JSON. Used for the birth date and the name variant. No birth place was on the record read."
    source_quality: "other"
    used_for: [identity, basics]
  - id: S3
    type: secondary
    kind: other
    author: "Princeton University Press"
    citation: "Princeton University Press. Doctors and Medicine in Early Renaissance Florence. Katharine Park. Originally published in 1985. Copyright 1985. https://press.princeton.edu/books/paperback/9780691611570/doctors-and-medicine-in-early-renaissance-florence"
    url: "https://press.princeton.edu/books/paperback/9780691611570/doctors-and-medicine-in-early-renaissance-florence"
    accessed: 2026-12-26
    reliability_note: "The publisher's page for a later printing. Used for the 1985 first publication."
    source_quality: "other"
    used_for: [contribution, timing]
  - id: S4
    type: secondary
    kind: database
    author: "Wellcome Collection"
    citation: "Wellcome Collection. Doctors and medicine in early Renaissance Florence. Katharine Park. Princeton University Press, 1985. https://wellcomecollection.org/works/gyqh6adz"
    url: "https://wellcomecollection.org/works/gyqh6adz"
    accessed: 2026-12-26
    reliability_note: "A library catalog record. Used for the 1985 date."
    source_quality: "other"
    used_for: [contribution]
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

# Katharine Park

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Katharine Park was born on 24 June 1950 [S2]. Doctors and Medicine in Early Renaissance Florence appeared in 1985 [S3][S4]. A and B are unknown. She would not plot. The chart image was not redrawn.

## Life and work

London and Harvard [S1].

## Contribution and impact

The span used is 1985-1998. The coarse band is 20c_late.

## Childhood and education

The birth place was not named. London and Harvard [S1].

## Adult working worldview

No sentence of hers on God was opened. A and B are unknown. She would not plot.

## Heritage (context only)

The pages used do not name a communal heritage.

## Timing

The age at the first lasting work is 35. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history of science [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. The birth place.

## Research log

- 2026-12-26: Read Radcliffe, the Library of Congress authority, Princeton, and Wellcome.
