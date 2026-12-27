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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from his own site, the Ian Ramsey Centre, the Academy CV, and the British Library interview summary. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the listed work is history of science. Would not plot. Draft, not reviewed."}

identity:
  id: brooke-john-hedley
  display_name: "John Hedley Brooke"
  roster:
    canonical_name: "John Hedley Brooke"
    rank: 889
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-history
    field_bucket: history
  full_name: {value: "John Hedley Brooke", certainty: 1.0, cites: [{source: S1, locator: "John Hedley Brooke"}, {source: S2, locator: "John Hedley Brooke"}], how_known: "His site and the Ian Ramsey Centre agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1944-05-20", certainty: 0.7, cites: [{source: S3, locator: "20 May 1944"}], how_known: "The Academy CV. One source. The interview summary gives 20th May 1944."}
    place: {value: "Retford, Nottinghamshire", modern_name: "Retford, England", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S4, locator: "Retford"}], how_known: "The British Library interview summary, and his own answer that he was born in Retford. One interview transcript, partial on the page opened."}
  death:
    date: {value: UNKNOWN, how_known: "His site describes a living emeritus fellow. Living as of 2026-12-26."}
    place: {value: UNKNOWN, how_known: "Not applicable while living, on the pages used."}
  first_lasting_contribution_year: {value: 1991, certainty: 0.7, cites: [{source: S2, locator: "1991"}], how_known: "Science and Religion: Some Historical Perspectives, Cambridge, 1991. The Ian Ramsey Centre. One source. Earlier Open University texts of 1974 are named on his site and were not dated as a lasting book."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1991"}], how_known: "1991 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S4, locator: "Retford"}], how_known: "England is in the United Kingdom, Northern Europe."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Oxford"}], how_known: "The later chair is at Oxford. Lancaster was the longer earlier post."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S4, locator: "Sex: Male"}], how_known: "The British Library summary sheet."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S2, locator: "Science and Religion"}], how_known: "The book named is in English. Held at 0.5."}
  occupations: {value: ["historian of science"], certainty: 0.7, cites: [{source: S4, locator: "Historian of science"}], how_known: "The British Library summary."}

contribution:
  primary_domain: history
  era_bucket: 20c_late
  fields: {value: ["history of science", "science and religion"], certainty: 0.7, cites: [{source: S2, locator: "1991"}, {source: S2, locator: "1998"}], how_known: "From Science and Religion to Reconstructing Nature. The dated window 1991-1998 sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Science and Religion: Some Historical Perspectives", year: 1991, kind: work, lasting: "The Ian Ramsey Centre calls it the book he is best known for, and records the Watson Davis Prize.", certainty: 0.7, cites: [{source: S2, locator: "1991"}], how_known: "The Ian Ramsey Centre. The book was not opened."}
    - {value: "Reconstructing Nature: The Engagement of Science and Religion, with Geoffrey Cantor", year: 1998, kind: work, lasting: "Listed among his books by the Ian Ramsey Centre.", certainty: 0.7, cites: [{source: S2, locator: "1998"}], how_known: "The Ian Ramsey Centre. The book was not opened."}
  evidence_of_impact:
    - {value: "Watson Davis Prize for Science and Religion. Gifford Lectures, 1995, with Geoffrey Cantor.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "Watson Davis"}, {source: S2, locator: "1995"}], how_known: "The Ian Ramsey Centre."}
  major_works:
    - {value: "Science and Religion: Some Historical Perspectives", year: 1991, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1991"}], how_known: "The Ian Ramsey Centre."}
  honours:
    - {value: "Gifford Lectures, Glasgow, 1995.", year: 1995, certainty: 0.7, cites: [{source: S2, locator: "1995"}], how_known: "The Ian Ramsey Centre."}
  definition_fit: {value: "clearly meets", rationale: "Science and Religion is a lasting book in the history of science and religion.", certainty: 0.7, cites: [{source: S2, locator: "best known"}], how_known: "The Ian Ramsey Centre."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Both parents were teachers. His father taught geography and physical education at Retford Grammar School.", certainty: 0.7, cites: [{source: S4, locator: "teacher"}], how_known: "The interview summary and the transcript opening."}
  household_circumstances: {value: "He grew up in Retford. The family later travelled in a caravan in the summers.", certainty: 0.7, cites: [{source: S4, locator: "caravan"}], how_known: "The interview transcript opening."}
  schooling:
    - {value: "Retford Grammar School.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S4, locator: "Retford Grammar School"}], how_known: "The interview transcript."}
    - {value: "University of Cambridge, natural sciences, first class, 1965. Ph.D. 1969.", stage: university, years: "to 1969", certainty: 0.7, cites: [{source: S3, locator: "1965"}, {source: S3, locator: "1969"}], how_known: "The Academy CV."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "Natural sciences at Cambridge.", certainty: 0.7, cites: [{source: S3, locator: "Natural Sciences"}], how_known: "The Academy CV."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1991-1998", certainty: 0.7, cites: [{source: S2, locator: "1991"}, {source: S2, locator: "1998"}], how_known: "From Science and Religion to Reconstructing Nature."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "His site says he has emphasised the richness, diversity, and complexity of the relations between scientific innovation and religious belief. That is a historian's claim about other people.", certainty: 0.7, cites: [{source: S1, locator: "complexity"}], how_known: "His own site."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened. The Darwin interview discusses other people's beliefs."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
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
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not name a communal heritage."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1991-1998", certainty: 0.7, cites: [{source: S2, locator: "1991"}, {source: S2, locator: "1998"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 47, certainty: 0.7, cites: [{source: S3, locator: "1944"}, {source: S2, locator: "1991"}], how_known: "1991 minus 1944."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Brooke"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history of science.", certainty: 0.7, cites: [{source: S2, locator: "Science and Religion"}], how_known: "The Ian Ramsey Centre. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S3, locator: "Cambridge"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Brooke"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "His site is Lane A."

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
  - {value: "University of Cambridge", role: "student, then research fellow", kind: university, years: "to 1969", certainty: 0.7, cites: [{source: S3, locator: "Cambridge"}], how_known: "The Academy CV."}
  - {value: "Lancaster University", role: "lecturer, then professor of the history of science", kind: university, years: "1969-1999", certainty: 0.7, cites: [{source: S3, locator: "Lancaster"}], how_known: "The Academy CV."}
  - {value: "University of Oxford", role: "Andreas Idreos Professor of Science and Religion", kind: university, years: "1999-2006", certainty: 0.7, cites: [{source: S2, locator: "1999-2006"}], how_known: "The Ian Ramsey Centre."}
collaborators:
  - {value: "Geoffrey Cantor, Gifford Lectures and Reconstructing Nature", relation: collaborator, certainty: 0.7, cites: [{source: S2, locator: "Geoffrey Cantor"}], how_known: "The Ian Ramsey Centre."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 889"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Only the opening of the British Library transcript was on the page fetched. The rest of the interview was not read."
    - "The Open University texts of 1974 were not listed as a lasting book."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."
    - "The full oral-history transcript."

sources:
  - id: S1
    type: primary
    kind: other
    author: "John Hedley Brooke"
    citation: "Brooke, John Hedley. Personal site, About. Cambridge natural sciences, 1965. Lancaster. Oxford Idreos chair, 1999. Science and Religion republished 2014. https://johnhedleybrooke.com/"
    url: "https://johnhedleybrooke.com/"
    accessed: 2026-12-26
    reliability_note: "His own site. Used for the career and the complexity claim. No sentence on his own God was on the page."
    source_quality: "primary / own words"
    used_for: [identity, contribution, worldview, institutions]
  - id: S2
    type: secondary
    kind: institutional page
    author: "Ian Ramsey Centre, University of Oxford"
    citation: "Ian Ramsey Centre. 'John Hedley Brooke.' Idreos Professor 1999-2006. Science and Religion, Cambridge 1991. Reconstructing Nature, 1998. Gifford Lectures 1995. Watson Davis Prize. https://www.ianramseycentre.ox.ac.uk/people/john-hedley-brooke"
    url: "https://www.ianramseycentre.ox.ac.uk/people/john-hedley-brooke"
    accessed: 2026-12-26
    reliability_note: "A centre page. Used for the books, the Oxford years, and the prizes."
    source_quality: "other"
    used_for: [identity, contribution, institutions]
  - id: S3
    type: secondary
    kind: other
    author: "International Academy of the History of Science"
    citation: "International Academy of the History of Science. 'Professor John Hedley Brooke.' Date of birth 20 May 1944. Cambridge B.A. 1965, Ph.D. 1969. Lancaster, then Oxford. https://www.aihs-iahs.org/system/files/brooke.pdf"
    url: "https://www.aihs-iahs.org/system/files/brooke.pdf"
    accessed: 2026-12-26
    reliability_note: "An academy curriculum vitae. Used for the birth date and the degrees."
    source_quality: "other"
    used_for: [basics, childhood, institutions]
  - id: S4
    type: primary
    kind: other
    author: "John Hedley Brooke, interviewed by Paul Merchant"
    citation: "British Library National Life Stories, C1672/08. Interview summary: born 20th May 1944, Retford, Nottinghamshire. Sex Male. Parents teachers. Transcript opening: born in May 1944 in Retford. https://docslib.org/doc/389245/john-hedley-brooke-interviewed-by-paul-merchant-c1672-8"
    url: "https://docslib.org/doc/389245/john-hedley-brooke-interviewed-by-paul-merchant-c1672-8"
    accessed: 2026-12-26
    reliability_note: "A web copy of the British Library transcript. Only the summary and the opening tracks were on the page fetched. Used for the birth place and the parents."
    source_quality: "unofficial web copy"
    used_for: [basics, childhood]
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

# John Hedley Brooke

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

John Hedley Brooke was born on 20 May 1944 [S3]. Science and Religion appeared in 1991 [S2]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Cambridge, Lancaster, and Oxford [S2][S3].

## Contribution and impact

The span used is 1991-1998. The coarse band is 20c_late.

## Childhood and education

Retford [S4]. Cambridge [S3].

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

The pages used do not name a communal heritage.

## Timing

The age at the first lasting work is 47. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history of science [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. The full oral-history transcript.

## Research log

- 2026-12-26: Read his site, the Ian Ramsey Centre, the Academy CV, and the opening of the British Library transcript.
