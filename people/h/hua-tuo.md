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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article. A UNKNOWN: no sentence of his on God was opened. B BELOW_THRESHOLD: Britannica says some stories are possibly apocryphal, the book was burned, and the end of the life is hidden in conflicting stories. Would not plot. Draft, not reviewed."}

identity:
  id: hua-tuo
  display_name: "Hua Tuo"
  roster:
    canonical_name: "Hua Tuo"
    rank: 809
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: medicine
    field_bucket: medicine
  full_name: {value: "Hua Tuo", certainty: 0.7, cites: [{source: S1, locator: "Hua Tuo"}], how_known: "The Britannica Kids scholars article. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English. The Chinese form was not opened on Britannica."}
  aliases:
    - {name: "Hua T'o", kind: transliteration, cites: [{source: S1, locator: "Hua T'o"}]}

basics:
  birth:
    date: {value: UNKNOWN, how_known: "Britannica says he flourished from the late 2nd century CE to the early 3rd century. No birth year was given."}
    place: {value: UNKNOWN, how_known: "The Britannica article does not name a birthplace."}
  death:
    date: {value: UNKNOWN, how_known: "Britannica says the end of the life is hidden in conflicting and doubtful stories. No death year was given."}
    place: {value: UNKNOWN, how_known: "Not stated."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "Britannica dates the surgical work only as around the beginning of the 3rd century. A floruit is not a composition year."}
  era_bucket: {value: UNKNOWN, how_known: "The first lasting year is UNKNOWN, so the fine bucket is not set."}
  region_of_birth: {value: "East Asia", certainty: 0.5, cites: [{source: S1, locator: "Chinese physician"}], how_known: "The article places him as a Chinese physician. The birthplace is unknown. Held at 0.5."}
  region_of_work: {value: "East Asia", certainty: 0.5, cites: [{source: S1, locator: "Chinese"}], how_known: "The work is Chinese medicine. Held at 0.5 because the life is thin."}
  sex_as_recorded: {value: "male", certainty: 0.5, cites: [{source: S1, locator: "surgeon"}], how_known: "The article does not use a pronoun in the opening. The male reading is the usual one and is held at 0.5."}
  languages_of_work: {value: [Chinese], certainty: 0.5, cites: [{source: S1, locator: "Qingnang shu"}], how_known: "The book title is Chinese. Held at 0.5 because the page does not name the language."}
  occupations: {value: ["physician", "surgeon"], certainty: 0.7, cites: [{source: S1, locator: "physician and surgeon"}], how_known: "The article."}

contribution:
  primary_domain: medicine
  era_bucket: ancient
  fields: {value: ["surgery", "anesthesia", "physiotherapy"], certainty: 0.5, cites: [{source: S1, locator: "late 2nd century"}], how_known: "The floruit sits before 500. The coarse band is ancient. Certainty 0.5 because the life years are thin."}
  lasting_original_contributions:
    - {value: "Surgical operations under mafeisan, an herbal anesthetic made from hemp", year: UNKNOWN, kind: method, lasting: "Britannica says he began to change Chinese surgery, and that he used a preparation of hemp and wine to make patients insensitive to pain.", certainty: 0.7, cites: [{source: S1, locator: "mafeisan"}], how_known: "The article. Undated as a first year."}
    - {value: "The frolics of the five animals, exercises imitating the tiger, deer, bear, ape, and bird", year: UNKNOWN, kind: method, lasting: "Britannica says the series of exercises was well known and widely adopted.", certainty: 0.7, cites: [{source: S1, locator: "five animals"}], how_known: "The article. Undated."}
  evidence_of_impact:
    - {value: "Britannica calls him the greatest surgeon in Chinese history.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "greatest surgeon"}], how_known: "The article."}
  major_works:
    - {value: "Qingnang shu (Book of the Blue Bag)", kind: book, certainty: 0.5, cites: [{source: S1, locator: "Qingnang shu"}], how_known: "The article says the book was burned. Held at 0.5 because the book does not survive."}
  honours: []
  definition_fit: {value: "arguable", rationale: "The surgical reputation is lasting. Britannica says some stories are possibly apocryphal, and that the major book was burned. The fit is arguable because the record is thin.", certainty: 0.5, cites: [{source: S1, locator: "possibly apocryphal"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The article does not name a household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The article does not describe a household."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "Britannica says he probably first became interested in medicine while trying to help soldiers wounded in the wars of that period.", certainty: 0.5, cites: [{source: S1, locator: "probably first became interested"}], how_known: "The article hedges. Held at 0.5."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "The first lasting year is UNKNOWN, so the span is not set."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not quote a sentence of his on how medicine stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica Kids scholars article. It does not quote a confession of his. The Sanguozhi biography was seen and was not used for a worldview score (P42)."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: TAO, reason: "Not stated on the Britannica page."}
    - {code: CONFUC, reason: "Not stated."}
    - {code: BUDDH, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Britannica article. It does not say where God is, or that there is no God. The Sanguozhi biography was not used for a locus (P42)."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). Britannica describes surgery, mafeisan, and the five-animal exercises. It also says one famous story is possibly apocryphal, that the major book was burned, and that the end of the life is hidden in conflicting stories. The evidence is present and stays below the bar.", note: "If a surviving text attributed to him is opened, B could be scored under P35."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. Coder's call: B stays below the bar, because the surgical record is thin and partly doubtful. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The article calls him a Chinese physician. No further label was read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "The first lasting year is UNKNOWN."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The birth year and the first lasting year are UNKNOWN."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown and B stays below the bar.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was opened.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The lasting work includes a named set of exercises.", certainty: 0.5, cites: [{source: S1, locator: "five animals"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A surgical name with A unknown and B below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The surgical record is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Britannica Kids scholars article does not state an adult religious affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The article does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 809"}], how_known: "The study roster."}
  controversies:
    - {value: "Britannica says one story of an operation on General Guan Di is possibly apocryphal.", certainty: 0.7, cites: [{source: S1, locator: "possibly apocryphal"}], how_known: "The article."}
    - {value: "Britannica says the end of the life is hidden in conflicting and doubtful stories.", certainty: 0.7, cites: [{source: S1, locator: "conflicting and doubtful stories"}], how_known: "The article."}
  data_quality_flags:
    - "Life facts rest on one short Britannica scholars article."
    - "Birth, death, and birthplace are UNKNOWN."
    - "The major book was burned."
    - "The Sanguozhi biography was not used for a worldview score."
  open_questions:
    - "A surviving text attributed to him, opened. That could bear on B."
    - "A fuller life source for the birthplace."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Hua Tuo.' Britannica Kids, Scholars. Flourished late 2nd century CE to early 3rd century. Mafeisan. Qingnang shu burned. https://kids.britannica.com/scholars/article/Hua-Tuo/475343"
    url: "https://kids.britannica.com/scholars/article/Hua-Tuo/475343"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. Used for the life and the work. Not used for a worldview score on A."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, timing, review]
  - id: S2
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

# Hua Tuo

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Hua Tuo flourished from the late 2nd century CE to the early 3rd century [S1]. He is known for surgery under mafeisan [S1]. No sentence of his on God was opened. A is unknown. B stays below the bar. He would not plot. The chart image was not redrawn.

## Life and work

A Chinese physician and surgeon. The end of the life is hidden in conflicting stories [S1].

## Contribution and impact

The first lasting year is UNKNOWN. The coarse band is ancient.

## Childhood and education

The article does not describe the childhood, beyond a probable interest in wounded soldiers [S1].

## Adult working worldview

No sentence of his on God was opened. A is unknown. B stays below the bar. He would not plot.

## Heritage (context only)

The article calls him a Chinese physician [S1]. Context only.

## Timing

The age at the first lasting work is UNKNOWN. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work includes a named set of exercises [S1]. No circle was scored. Belief, not a finding.

## Open questions

A surviving text attributed to him. A fuller life source for the birthplace.

## Research log

- 2026-12-26: Read the Britannica Kids scholars article. The Sanguozhi biography was seen and was not used for a worldview score.
