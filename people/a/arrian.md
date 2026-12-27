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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Encyclopaedia Iranica, the 1911 Britannica, and the Columbia Encyclopedia. A UNKNOWN: no sentence of his on God was read. The Discourses are Epictetus, not scored as Arrian. B UNKNOWN: the listed work is history. Would not plot. Draft, not reviewed."}

identity:
  id: arrian
  display_name: "Arrian"
  roster:
    canonical_name: "Arrian"
    rank: 480
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: history
    field_bucket: history
  full_name: {value: "Lucius Flavius Arrianus", certainty: 0.5, cites: [{source: S1, locator: "L. FLAVIUS ARRIANUS"}, {source: S2, locator: "Flavius Arrianus"}], how_known: "Iranica gives L. Flavius Arrianus. Britannica gives Flavius Arrianus. The praenomen Lucius is on Iranica only. Held at 0.5."}
  native_name: {value: UNKNOWN, how_known: "The Greek printing was not opened."}
  aliases:
    - {name: "Flavius Arrianus", kind: other, cites: [{source: S2, locator: "Flavius Arrianus"}]}

basics:
  birth:
    date: {value: "96", certainty: 0.5, cites: [{source: S2, locator: "about A.D. 96"}], how_known: "The 1911 Britannica says about A.D. 96. Iranica does not give a year. Approximate, and one source.", approx: true}
    place: {value: "Nicomedia, Bithynia", modern_name: "Izmit, Turkey", polity_then: "Roman Bithynia", certainty: 1.0, cites: [{source: S1, locator: "Nicomedia"}, {source: S2, locator: "Nicomedia"}, {source: S3, locator: "Nicomedia"}], how_known: "Iranica, Britannica, and the Columbia Encyclopedia agree."}
  death:
    date: {value: "180", certainty: 0.5, cites: [{source: S2, locator: "about 180"}], how_known: "The 1911 Britannica says about 180. Iranica does not give a death year. Approximate, and one source.", approx: true}
    place: {value: UNKNOWN, how_known: "Britannica says he retired to his native place. It does not name the place of death."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "P39: the Anabasis is not dated by the pages used. Britannica dates the Periplus of the Euxine to 131. That official account was not treated as the first lasting contribution."}
  era_bucket: {value: "-500 to 499", certainty: 0.5, cites: [{source: S2, locator: "A.D. 96"}], how_known: "Every candidate adult year falls in this bucket (P2, P39)."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 1.0, cites: [{source: S1, locator: "Nicomedia"}, {source: S2, locator: "Nicomedia"}], how_known: "Nicomedia is in modern Turkey. Turkey is Middle East and North Africa in regions.csv."}
  region_of_work: {value: "Middle East and North Africa", certainty: 0.5, cites: [{source: S1, locator: "Cappadocia"}, {source: S2, locator: "Athens"}], how_known: "Iranica places the height of the career as governor of Cappadocia. Britannica also places a long stay at Athens. Held at 0.5. Cappadocia is in modern Turkey."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "he"}], how_known: "Britannica uses he."}
  languages_of_work: {value: ["Ancient Greek"], certainty: 0.7, cites: [{source: S1, locator: "Greek historian"}], how_known: "Iranica."}
  occupations: {value: ["historian", "governor"], certainty: 0.7, cites: [{source: S1, locator: "governor of Cappadocia"}], how_known: "Iranica."}

contribution:
  primary_domain: history
  era_bucket: ancient
  fields: {value: ["Alexander history", "Roman provincial administration"], certainty: 0.7, cites: [{source: S1, locator: "Anabasis"}, {source: S2, locator: "Anabasis"}], how_known: "The Anabasis. The coarse band is ancient. No dated window was available for the Anabasis."}
  lasting_original_contributions:
    - {value: "Anabasis of Alexander", year: UNKNOWN, kind: work, lasting: "Iranica and Britannica treat the Anabasis as the main historical work. Britannica calls it the most complete surviving account of Alexander.", certainty: 1.0, cites: [{source: S1, locator: "Anabasis"}, {source: S2, locator: "Anabasis of Alexander"}], how_known: "Iranica and the 1911 Britannica. The book was not opened. No composition year was used."}
  evidence_of_impact:
    - {value: "The Columbia Encyclopedia calls the Anabasis the prime extant source on Alexander.", kind: other, certainty: 0.7, cites: [{source: S3, locator: "prime extant source"}], how_known: "The Columbia Encyclopedia."}
  major_works:
    - {value: "Anabasis of Alexander", year: UNKNOWN, kind: book, certainty: 1.0, cites: [{source: S1, locator: "Anabasis"}, {source: S2, locator: "Anabasis"}], how_known: "Iranica and Britannica."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Anabasis is lasting original work in history.", certainty: 0.7, cites: [{source: S2, locator: "most complete and trustworthy"}], how_known: "The 1911 Britannica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Iranica says his father had obtained Roman citizenship.", role: father, certainty: 0.7, cites: [{source: S1, locator: "father"}], how_known: "Iranica. The father's name was not on the page."}
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe the childhood household."}
  schooling:
    - {value: "Pupil of Epictetus. Britannica says he took notes of the lectures and later published the Discourses and the Encheiridion.", stage: other, certainty: 0.7, cites: [{source: S2, locator: "Epictetus"}], how_known: "The 1911 Britannica. Those books are Epictetus as recorded by Arrian. They were not scored as Arrian's own creed."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "Epictetus.", certainty: 0.7, cites: [{source: S2, locator: "Epictetus"}], how_known: "The 1911 Britannica."}
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "P39: the lasting book is undated, so the span stays UNKNOWN."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how history stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened. Study with Epictetus is not a scored Stoic confession. The Discourses were not scored as his words (P42)."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: STOIC, reason: "He studied with Epictetus and published the lectures. His own confession was not opened. Not scored."}
    - {code: CHRIST, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God. The Anabasis was not opened."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contribution is a work of history. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. Epictetus was not scored as Arrian. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Greek, of Bithynia.", certainty: 0.7, cites: [{source: S1, locator: "Greek historian"}], how_known: "Iranica. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "P39: undated lasting book."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The first lasting year is unknown."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Arrian"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The listed work is history. No sentence of his was read that treats nature as a geometric order.", certainty: 0.5, cites: [{source: S1, locator: "historian"}], how_known: "Iranica. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Arrian"}], how_known: "The pages read. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Arrian"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with A and B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The history is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation in his own words."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Province of Cappadocia", role: "governor", kind: "government or state body", certainty: 1.0, cites: [{source: S1, locator: "131"}, {source: S2, locator: "131-137"}], how_known: "Iranica and the 1911 Britannica."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 480"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth year and the death year rest on the 1911 Britannica only, and both are approximate."
    - "The Anabasis was not opened."
  open_questions:
    - "A sentence in the Anabasis preface that places or denies God. That could score A."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Marie Louise Chaumont, Encyclopaedia Iranica"
    citation: "Chaumont, Marie Louise. Arrian. Encyclopaedia Iranica. Published 15 December 1986. L. Flavius Arrianus, born in Nicomedia. Governor of Cappadocia in 131 CE. Anabasis. https://www.iranicaonline.org/articles/arrian-greek-historian/"
    url: "https://www.iranicaonline.org/articles/arrian-greek-historian/"
    accessed: 2026-12-26
    reliability_note: "A signed scholarly encyclopedia entry. Used for the name, the birth place, the governorship, and the Anabasis."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions, heritage]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica, 1911"
    citation: "Encyclopaedia Britannica, 11th edition, 1911. Arrian, Flavius Arrianus, of Nicomedia. Born about A.D. 96. Died about 180. Governor of Cappadocia 131-137. Pupil of Epictetus. Anabasis of Alexander. Periplus of the Euxine, 131. https://en.wikisource.org/wiki/1911_Encyclopaedia_Britannica/Arrian"
    url: "https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Arrian"
    accessed: 2026-12-26
    reliability_note: "The 1911 Britannica, read on Wikisource. Used for the approximate dates, the career, and the Anabasis. The Epictetus books were not scored as Arrian's creed."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S3
    type: secondary
    kind: encyclopedia
    author: "Columbia Encyclopedia"
    citation: "Columbia Encyclopedia, 6th edition. Arrian, Flavius Arrianus, born Nicomedia. Governor of Cappadocia. Anabasis, the prime extant source on Alexander. https://www.encyclopedia.com/reference/encyclopedias-almanacs-transcripts-and-maps/arrian"
    url: "https://www.encyclopedia.com/reference/encyclopedias-almanacs-transcripts-and-maps/arrian"
    accessed: 2026-12-26
    reliability_note: "A reference entry. Used for the birth place and the standing of the Anabasis."
    source_quality: "reference entry"
    used_for: [basics, contribution]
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

# Arrian

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Arrian was born in Nicomedia [S1][S2][S3]. Britannica says about A.D. 96, and about 180 for the death [S2]. The Anabasis is the lasting history [S1][S2]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Nicomedia, Epictetus, and the governorship of Cappadocia [S1][S2].

## Contribution and impact

The lasting book is undated on the pages used.

## Childhood and education

The father had Roman citizenship [S1]. Study with Epictetus [S2].

## Adult working worldview

No sentence of his on God was opened. The Discourses were not scored as his creed. A and B are unknown. He would not plot.

## Heritage (context only)

Greek, of Bithynia [S1].

## Timing

The first lasting year and the age are unknown.

## Lane B notes (labeled belief model)

The listed work is history [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence in the Anabasis that places or denies God.

## Research log

- 2026-12-26: Read Encyclopaedia Iranica, the 1911 Britannica, and the Columbia Encyclopedia.
