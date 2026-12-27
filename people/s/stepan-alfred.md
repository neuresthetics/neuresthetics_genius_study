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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Oxford notice, Columbia, and the British Academy memoir. A BELOW_THRESHOLD: the memoir reports that he said he was not the most orthodox or participatory Catholic. That is reported speech, and it is not a locus. B UNKNOWN: the listed work is political science. Would not plot. Draft, not reviewed."}

identity:
  id: stepan-alfred
  display_name: "Alfred Stepan"
  roster:
    canonical_name: "Alfred Stepan"
    rank: 452
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: political science
    field_bucket: social science
  full_name: {value: "Alfred Charles Stepan", certainty: 0.7, cites: [{source: S3, locator: "Alfred Charles Stepan"}], how_known: "The British Academy memoir. One source. Oxford and Columbia use Alfred Stepan."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1936-07-22", certainty: 0.7, cites: [{source: S3, locator: "22 July 1936"}], how_known: "The British Academy memoir. One source. Columbia gives the years only."}
    place: {value: "Chicago", modern_name: "Chicago, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S3, locator: "Chicago"}], how_known: "The British Academy memoir. One source."}
  death:
    date: {value: "2017-09-27", certainty: 1.0, cites: [{source: S1, locator: "27 September 2017"}, {source: S2, locator: "September 27, 2017"}], how_known: "Oxford and Columbia agree."}
    place: {value: "New York", modern_name: "New York, United States", certainty: 0.7, cites: [{source: S1, locator: "New York"}], how_known: "Oxford. One source."}
  first_lasting_contribution_year: {value: 1971, certainty: 0.7, cites: [{source: S3, locator: "1971"}], how_known: "The Military in Politics: Changing Patterns in Brazil, 1971. The British Academy memoir. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S3, locator: "1971"}], how_known: "1971 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S3, locator: "Chicago"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Columbia"}], how_known: "The long posts are at Yale and Columbia. The United States is North America. He also taught at Oxford and Budapest."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He"}], how_known: "Oxford uses he."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Problems of Democratic Transition"}], how_known: "The books named are in English. Held at 0.5."}
  occupations: {value: ["political scientist"], certainty: 0.7, cites: [{source: S1, locator: "political scientist"}], how_known: "Oxford."}

contribution:
  primary_domain: politics_statecraft
  era_bucket: 20c_late
  fields: {value: ["comparative politics", "the military in politics", "democratization", "religion and democracy"], certainty: 0.7, cites: [{source: S3, locator: "1971"}, {source: S1, locator: "1996"}], how_known: "From The Military in Politics to Problems of Democratic Transition and Consolidation. The window sits in 20c_late."}
  lasting_original_contributions:
    - {value: "The Military in Politics: Changing Patterns in Brazil", year: 1971, kind: work, lasting: "The memoir says the book became a bestseller in Brazil in its Portuguese translation.", certainty: 0.7, cites: [{source: S3, locator: "1971"}], how_known: "The British Academy memoir. The book was not opened."}
    - {value: "Problems of Democratic Transition and Consolidation, with Juan Linz", year: 1996, kind: work, lasting: "Oxford names the book.", certainty: 0.7, cites: [{source: S1, locator: "1996"}], how_known: "Oxford. The book was not opened."}
  evidence_of_impact:
    - {value: "Fellow of the British Academy, 1997.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1997"}], how_known: "Oxford."}
  major_works:
    - {value: "The Military in Politics", year: 1971, kind: book, certainty: 0.7, cites: [{source: S3, locator: "1971"}], how_known: "The British Academy memoir."}
    - {value: "Problems of Democratic Transition and Consolidation", year: 1996, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1996"}], how_known: "Oxford."}
  honours:
    - {value: "Fellow of the British Academy, 1997.", certainty: 0.7, cites: [{source: S3, locator: "1997"}], how_known: "The memoir."}
  definition_fit: {value: "clearly meets", rationale: "The Brazil book and the Linz volume are lasting original work in comparative politics.", certainty: 0.7, cites: [{source: S1, locator: "outstanding political scientists"}], how_known: "Oxford."}

childhood:
  family_religion: {value: "The memoir says he was born into a very Catholic family.", certainty: 0.7, cites: [{source: S3, locator: "very Catholic family"}], how_known: "The British Academy memoir. One source."}
  family_religious_practice: {value: UNKNOWN, how_known: "The memoir names the family religion. It does not describe household practice."}
  parents_and_household:
    - {value: "Eldest of the sons in a family of seven. Father Alfred C. Stepan, a chemical manufacturer. Mother Mary Louise Quinn.", certainty: 0.7, cites: [{source: S3, locator: "seven"}], how_known: "The memoir."}
  household_circumstances: {value: "The memoir says the family became comfortably off as the father's chemical business grew.", certainty: 0.7, cites: [{source: S3, locator: "comfortably off"}], how_known: "The memoir."}
  schooling:
    - {value: "Loyola Academy, Chicago.", stage: grammar or secondary school, certainty: 0.7, cites: [{source: S3, locator: "Loyola Academy"}], how_known: "The memoir."}
    - {value: "University of Notre Dame.", stage: university, certainty: 0.7, cites: [{source: S3, locator: "Notre Dame"}], how_known: "The memoir."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S3, locator: "Chicago"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1971-1996", certainty: 0.7, cites: [{source: S3, locator: "1971"}, {source: S1, locator: "1996"}], how_known: "From The Military in Politics to Problems of Democratic Transition and Consolidation."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how political science stands to religion. The later work studies religion and democracy as a political question."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The memoir reports that he said he was not the most orthodox or participatory Catholic. That is reported speech. It does not deny God, and it does not place a God. The code stays below the bar.", note: "CHRIST stays a candidate. The reported sentence is why it was not scored."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The Catholic family and the reported sentence that he was a Catholic, though not the most orthodox. Not scored from reported speech."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The memoir reports that he told Chicago Democrats he was not the most orthodox or participatory Catholic. That sentence is reported speech, and it does not say where God is, or that there is no God. The evidence stays below the bar.", note: "The Congress story was the passage checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of political science. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19).", note: "A stays below the bar. He would not plot."}
  statements:
    - text: "I'm not the most orthodox or participatory Catholic."
      cites: [{source: S3, locator: "participatory Catholic"}]
      context: "Reported by Archie Brown from Stepan's interview with Richard Snyder, in the story of the Chicago congressional offer."
      axes: [A_locus]
      kind: "reported speech"
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "Reported speech. Not scored as his own locus."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The Catholic sentence is reported speech, and it is about practice and orthodoxy. Coder's call: B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The memoir says the grandparents were Czech-German on the father's side and Irish on the mother's.", certainty: 0.7, cites: [{source: S3, locator: "Czech-German"}], how_known: "The memoir. Context only."}
  religious_heritage_by_birth: {value: "Very Catholic family, on the memoir.", certainty: 0.7, cites: [{source: S3, locator: "very Catholic family"}], how_known: "The memoir. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Catholic schooling is stated. A catechism text is not."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1971-1996", certainty: 0.7, cites: [{source: S3, locator: "1971"}, {source: S1, locator: "1996"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 35, certainty: 0.7, cites: [{source: S3, locator: "1936"}, {source: S3, locator: "1971"}], how_known: "1971 minus 1936."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar and B is unknown.", certainty: 0.7, cites: [{source: S3, locator: "Catholic"}], how_known: "The pages read."}
  worldview_during_major_work: {value: BELOW_THRESHOLD, how_known: "The reported sentence does not place or deny God."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is political science.", certainty: 0.7, cites: [{source: S1, locator: "political scientist"}], how_known: "Oxford. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S3, locator: "Notre Dame"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S3, locator: "Catholic"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A political scientist whose locus stays below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The memoir is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The memoir reports a Catholic self-description. The sentence is reported speech, so the adult label stays unknown."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "University of Notre Dame", role: "student", kind: university, certainty: 0.7, cites: [{source: S3, locator: "Notre Dame"}], how_known: "The memoir."}
  - {value: "Columbia University", role: "doctoral student, later dean and professor", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Columbia"}], how_known: "Oxford."}
  - {value: "Yale University", role: "professor", kind: university, years: "until 1983", certainty: 0.7, cites: [{source: S1, locator: "Yale"}], how_known: "Oxford."}
  - {value: "University of Oxford", role: "Gladstone Professor of Government", kind: university, years: "1996-1999", certainty: 0.7, cites: [{source: S1, locator: "1996"}], how_known: "Oxford."}
collaborators:
  - {value: "Juan Linz", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Juan Linz"}], how_known: "Oxford."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 452"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Catholic sentence is reported by Archie Brown from an interview."
  open_questions:
    - "The Snyder interview, opened. A sentence in his own words could score A."
    - "A sentence of his on whether events have exceptions."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "Archie Brown"
    citation: "University of Oxford, Department of Politics. 'Professor Alfred Stepan.' 28 September 2017. Died of cancer at his home in New York on 27 September 2017, aged 81. Problems of Democratic Transition and Consolidation, 1996. https://www.politics.ox.ac.uk/news/professor-alfred-stepan"
    url: "https://www.politics.ox.ac.uk/news/professor-alfred-stepan"
    accessed: 2026-12-26
    reliability_note: "A signed departmental notice. Used for the death date and place, the posts, and the 1996 book."
    source_quality: "other"
    used_for: [basics, contribution, institutions]
  - id: S2
    type: secondary
    kind: institutional page
    author: "Columbia University, Department of Political Science"
    citation: "Columbia Political Science. 'Professor Alfred Stepan, 1936-2017.' 3 October 2017. Died on September 27, 2017. Dean of SIPA, 1983-1991. https://polisci.columbia.edu/news/professor-alfred-stepan-1936-2017"
    url: "https://polisci.columbia.edu/news/professor-alfred-stepan-1936-2017"
    accessed: 2026-12-26
    reliability_note: "A departmental notice. Used for the death date and the life years."
    source_quality: "other"
    used_for: [basics]
  - id: S3
    type: secondary
    kind: scholarly book
    author: "Archie Brown"
    citation: "Archie Brown. 'Alfred Charles Stepan, 22 July 1936-27 September 2017.' Biographical Memoirs of Fellows of the British Academy, XVIII. Born Chicago, 22 July 1936, into a very Catholic family. The Military in Politics, 1971. Reports: 'I'm not the most orthodox or participatory Catholic.' https://www.thebritishacademy.ac.uk/documents/923/Memoirs_18-20-Stepan.pdf"
    url: "https://www.thebritishacademy.ac.uk/documents/923/Memoirs_18-20-Stepan.pdf"
    accessed: 2026-12-26
    reliability_note: "A signed academy memoir. Used for the birth, the family, the 1971 book, and the reported Catholic sentence."
    source_quality: "scholarly reconstruction"
    used_for: [identity, basics, contribution, childhood, worldview, heritage]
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

# Alfred Stepan

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alfred Charles Stepan was born on 22 July 1936 in Chicago and died on 27 September 2017 in New York [S1][S2][S3]. The Military in Politics appeared in 1971 [S3]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Notre Dame, Yale, Columbia, Oxford, and Budapest [S1][S3].

## Contribution and impact

The span used is 1971-1996. The coarse band is 20c_late.

## Childhood and education

A very Catholic family in Chicago [S3]. Loyola Academy and Notre Dame [S3].

## Adult working worldview

The memoir reports that he was not the most orthodox or participatory Catholic [S3]. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

The Catholic family is the heritage line [S3]. Context only.

## Timing

The age at the first lasting work is 35. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is political science [S1]. No circle was scored. Belief, not a finding.

## Open questions

The Snyder interview. A sentence on whether events have exceptions.

## Research log

- 2026-12-26: Read the Oxford notice, the Columbia notice, and the British Academy memoir.
