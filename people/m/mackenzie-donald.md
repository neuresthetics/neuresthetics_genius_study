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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Encyclopedia.com, his Edinburgh curriculum vitae, and the Library of Congress. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the listed work is sociology of science and technology. Would not plot. Draft, not reviewed."}

identity:
  id: mackenzie-donald
  display_name: "Donald MacKenzie"
  roster:
    canonical_name: "Donald MacKenzie"
    rank: 609
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-sociology
    field_bucket: history
  full_name: {value: "Donald Angus MacKenzie", certainty: 1.0, cites: [{source: S1, locator: "Donald Angus MacKenzie"}, {source: S2, locator: "DONALD ANGUS MACKENZIE"}], how_known: "Encyclopedia.com and the curriculum vitae agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases:
    - {name: "Donald A. MacKenzie", kind: other, cites: [{source: S3, locator: "MacKenzie, Donald A."}]}

basics:
  birth:
    date: {value: "1950-05-03", certainty: 0.7, cites: [{source: S1, locator: "May 3, 1950"}], how_known: "Encyclopedia.com. One source. The Library of Congress gives May 1950, without the day."}
    place: {value: "Inverness, Scotland", modern_name: "Inverness, Scotland, United Kingdom", polity_then: "United Kingdom", certainty: 1.0, cites: [{source: S1, locator: "Inverness"}, {source: S2, locator: "Inverness"}], how_known: "Encyclopedia.com and the curriculum vitae agree."}
  death:
    date: {value: UNKNOWN, how_known: "The curriculum vitae of April 2026 lists a present chair. Living as of 2026-12-26."}
    place: {value: UNKNOWN, how_known: "Not applicable while living, on the pages used."}
  first_lasting_contribution_year: {value: 1981, certainty: 1.0, cites: [{source: S1, locator: "1981"}, {source: S2, locator: "1981"}], how_known: "Statistics in Britain, 1865-1930, Edinburgh University Press, 1981. Encyclopedia.com and the curriculum vitae agree."}
  era_bucket: {value: "1950 on", certainty: 1.0, cites: [{source: S1, locator: "1981"}, {source: S2, locator: "1981"}], how_known: "1981 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 1.0, cites: [{source: S1, locator: "Scotland"}, {source: S2, locator: "Scotland"}], how_known: "Scotland is in the United Kingdom, Northern Europe."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S2, locator: "University of Edinburgh"}], how_known: "The long post is at Edinburgh. The United Kingdom is Northern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "son of Angus"}], how_known: "Encyclopedia.com."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S2, locator: "Statistics in Britain"}], how_known: "The books named are in English. Held at 0.5."}
  occupations: {value: ["sociologist"], certainty: 0.7, cites: [{source: S2, locator: "Professor of Sociology"}], how_known: "The curriculum vitae."}

contribution:
  primary_domain: sociology
  era_bucket: 20c_late
  fields: {value: ["sociology of science", "sociology of technology", "sociology of finance"], certainty: 0.7, cites: [{source: S2, locator: "1981"}, {source: S2, locator: "2006"}], how_known: "From Statistics in Britain to An Engine, not a Camera. The dated window 1981-2006 sits mostly in 20c_late."}
  lasting_original_contributions:
    - {value: "Statistics in Britain, 1865-1930: The Social Construction of Scientific Knowledge", year: 1981, kind: work, lasting: "The curriculum vitae lists it as his first book.", certainty: 1.0, cites: [{source: S1, locator: "1981"}, {source: S2, locator: "1981"}], how_known: "Encyclopedia.com and the curriculum vitae. The book was not opened."}
    - {value: "Inventing Accuracy: A Historical Sociology of Nuclear Missile Guidance", year: 1990, kind: work, lasting: "The curriculum vitae records the Fleck Prize and the Merton Award for this book.", certainty: 1.0, cites: [{source: S1, locator: "1990"}, {source: S2, locator: "1990"}], how_known: "Encyclopedia.com and the curriculum vitae. The book was not opened."}
    - {value: "An Engine, not a Camera: How Financial Models Shape Markets", year: 2006, kind: work, lasting: "The curriculum vitae records the 2007 book prize for this book.", certainty: 0.7, cites: [{source: S2, locator: "2006"}], how_known: "The curriculum vitae. The book was not opened."}
  evidence_of_impact:
    - {value: "Ludwik Fleck Prize and Robert K. Merton Award, 1993, for Inventing Accuracy. Bernal Prize, 2005. Fellow of the British Academy, 2004.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "1993"}, {source: S2, locator: "2005"}], how_known: "The curriculum vitae."}
  major_works:
    - {value: "Statistics in Britain, 1865-1930", year: 1981, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1981"}, {source: S2, locator: "1981"}], how_known: "Encyclopedia.com and the curriculum vitae."}
    - {value: "Inventing Accuracy", year: 1990, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1990"}, {source: S2, locator: "1990"}], how_known: "Encyclopedia.com and the curriculum vitae."}
  honours:
    - {value: "Bernal Prize, 2005.", year: 2005, certainty: 0.7, cites: [{source: S2, locator: "Bernal Prize"}], how_known: "The curriculum vitae."}
  definition_fit: {value: "clearly meets", rationale: "Statistics in Britain and Inventing Accuracy are lasting original work in the sociology of science and technology.", certainty: 0.7, cites: [{source: S2, locator: "Bernal Prize"}], how_known: "The curriculum vitae."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father Angus MacKenzie, a teacher.", role: father, certainty: 0.7, cites: [{source: S1, locator: "Angus"}], how_known: "Encyclopedia.com."}
    - {value: "Mother Anne MacKenzie, a teacher, maiden name Paterson.", role: mother, certainty: 0.7, cites: [{source: S1, locator: "Anne"}], how_known: "Encyclopedia.com."}
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe the household beyond the parents' work."}
  schooling:
    - {value: "University of Edinburgh, B.Sc. in applied mathematics, 1972, first class honours.", stage: university, years: "to 1972", certainty: 1.0, cites: [{source: S1, locator: "1972"}, {source: S2, locator: "1972"}], how_known: "Encyclopedia.com and the curriculum vitae."}
    - {value: "University of Edinburgh, Ph.D., 1978. Thesis on the development of statistical theory in Britain. Supervisor Barry Barnes.", stage: university, years: "to 1978", certainty: 1.0, cites: [{source: S1, locator: "1978"}, {source: S2, locator: "1978"}], how_known: "Encyclopedia.com and the curriculum vitae."}
  early_mathematics: {value: "advanced mathematics", certainty: 0.7, cites: [{source: S2, locator: "Applied Mathematics"}], how_known: "The first degree is in applied mathematics. The school mathematics before that is not described."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "He began at Edinburgh intending to study physics, then moved to applied mathematics.", certainty: 0.7, cites: [{source: S4, locator: "physics"}], how_known: "(interview) The 2018 interview with Pablo Schyfter."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1981-2006", certainty: 0.7, cites: [{source: S2, locator: "1981"}, {source: S2, locator: "2006"}], how_known: "From Statistics in Britain to An Engine, not a Camera."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of sociology. A first degree in applied mathematics is not a listed lasting theory or result about natural systems (P30). No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Encyclopedia.com records the ethnicity line as White Scottish.", certainty: 0.7, cites: [{source: S1, locator: "White Scottish"}], how_known: "Encyclopedia.com. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1981-2006", certainty: 0.7, cites: [{source: S2, locator: "1981"}, {source: S2, locator: "2006"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 31, certainty: 0.7, cites: [{source: S1, locator: "1950"}, {source: S2, locator: "1981"}], how_known: "1981 minus 1950."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S2, locator: "MacKenzie"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is sociology of science and technology.", certainty: 0.7, cites: [{source: S2, locator: "Professor of Sociology"}], how_known: "The curriculum vitae. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S2, locator: "Edinburgh"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S2, locator: "MacKenzie"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A sociologist with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The curriculum vitae is Lane A."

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
  - {value: "University of Edinburgh", role: "student, then lecturer, reader, and professor of sociology", kind: university, years: "from 1968", certainty: 0.7, cites: [{source: S2, locator: "University of Edinburgh"}, {source: S4, locator: "1968"}], how_known: "The curriculum vitae for the degrees and posts. The interview for the 1968 arrival."}
collaborators:
  - {value: "Barry Barnes, doctoral supervisor", relation: "mentor or employer", certainty: 0.7, cites: [{source: S2, locator: "Barry Barnes"}], how_known: "The curriculum vitae."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 609"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Library of Congress gives May 1950. The day rests on Encyclopedia.com alone."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopedia.com, Contemporary Authors"
    citation: "Encyclopedia.com. 'MacKenzie, Donald 1950-.' Born May 3, 1950, Inverness, Scotland. Son of Angus and Anne. Edinburgh B.Sc. 1972, Ph.D. 1978. Statistics in Britain, 1981. Inventing Accuracy, 1990. https://www.encyclopedia.com/arts/educational-magazines/mackenzie-donald-1950"
    url: "https://www.encyclopedia.com/arts/educational-magazines/mackenzie-donald-1950"
    accessed: 2026-12-26
    reliability_note: "A reference entry from Contemporary Authors. Used for the birth date and place, the parents, and the early books."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage]
  - id: S2
    type: primary
    kind: other
    author: "Donald MacKenzie"
    citation: "MacKenzie, Donald Angus. Curriculum vitae, updated 7 April 2026. Born Inverness. B.Sc. Applied Mathematics, Edinburgh, 1972. Ph.D. 1978, supervisor Barry Barnes. Statistics in Britain, 1981. Inventing Accuracy, 1990. An Engine, not a Camera, 2006. https://www.sps.ed.ac.uk/sites/default/files/assets/MainCVApril2026.pdf"
    url: "https://www.sps.ed.ac.uk/sites/default/files/assets/MainCVApril2026.pdf"
    accessed: 2026-12-26
    reliability_note: "His own curriculum vitae, as posted by the University of Edinburgh. Used for the degrees, the books, and the honours."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S3
    type: secondary
    kind: database
    author: "Library of Congress"
    citation: "Library of Congress Name Authority. MacKenzie, Donald A. n82008489. Birth date 1950-05. Variant Donald Angus MacKenzie. https://id.loc.gov/authorities/names/n82008489"
    url: "https://id.loc.gov/authorities/names/n82008489"
    accessed: 2026-12-26
    reliability_note: "A library authority record, read as JSON. Used for the name form and the birth month."
    source_quality: "other"
    used_for: [identity, basics]
  - id: S4
    type: primary
    kind: journal article
    author: "Pablo Schyfter and Donald MacKenzie"
    citation: "Schyfter, Pablo, and Donald MacKenzie. 'STS and its Challenging Obligations.' Engaging Science, Technology, and Society 4 (2018): 335-351. He says he came to Edinburgh in 1968, initially to study physics, then applied mathematics. https://estsjournal.org/index.php/ests/article/download/206/137"
    url: "https://estsjournal.org/index.php/ests/article/download/206/137"
    accessed: 2026-12-26
    reliability_note: "A published interview. Used for the undergraduate start and the move from physics. No sentence on God was in the pages read."
    source_quality: "primary / own words"
    used_for: [childhood, institutions]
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

# Donald MacKenzie

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Donald MacKenzie was born on 3 May 1950 in Inverness [S1][S2]. Statistics in Britain appeared in 1981 [S1][S2]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Edinburgh, from the first degree to the chair in sociology [S2].

## Contribution and impact

The span used is 1981-2006. The coarse band is 20c_late.

## Childhood and education

Inverness. Parents who were teachers [S1]. Applied mathematics and the doctorate at Edinburgh [S2].

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

The ethnicity line is the heritage line [S1]. Context only.

## Timing

The age at the first lasting work is 31. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is sociology of science and technology [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God.

## Research log

- 2026-12-26: Read Encyclopedia.com, the Edinburgh curriculum vitae, the Library of Congress authority, and the 2018 interview.
