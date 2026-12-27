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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Encyclopaedia Iranica and the 1911 Britannica. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the listed work is history. Would not plot. Draft, not reviewed."}

identity:
  id: appian
  display_name: "Appian"
  roster:
    canonical_name: "Appian"
    rank: 473
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: history
    field_bucket: history
  full_name: {value: "Appian of Alexandria", certainty: 1.0, cites: [{source: S1, locator: "APPIAN OF ALEXANDRIA"}, {source: S2, locator: "of Alexandria"}], how_known: "Iranica and the 1911 Britannica agree."}
  native_name: {value: UNKNOWN, how_known: "The Greek printing was not opened."}
  aliases:
    - {name: "Appianus", kind: latinized, cites: [{source: S1, locator: "APPIANUS"}]}

basics:
  birth:
    date: {value: UNKNOWN, how_known: "Iranica says he was born probably toward the end of the 1st century A.D. No year was used."}
    place: {value: "Alexandria", modern_name: "Alexandria, Egypt", polity_then: "Roman Egypt", certainty: 1.0, cites: [{source: S1, locator: "ALEXANDRIA"}, {source: S2, locator: "Alexandria"}], how_known: "Iranica and the 1911 Britannica agree."}
  death:
    date: {value: UNKNOWN, how_known: "Iranica says the Roman History must have been composed before 165. It does not give a death year."}
    place: {value: UNKNOWN, how_known: "The pages used do not name the place of death."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "P39: Iranica says the Roman History must have been composed before 165. That is a bound, not a composition year."}
  era_bucket: {value: "-500 to 499", certainty: 0.5, cites: [{source: S1, locator: "1st century A.D."}], how_known: "Every candidate adult year falls in this bucket (P2, P39)."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 1.0, cites: [{source: S1, locator: "ALEXANDRIA"}, {source: S2, locator: "Alexandria"}], how_known: "Egypt is Middle East and North Africa in regions.csv."}
  region_of_work: {value: "Southern Europe", certainty: 0.5, cites: [{source: S1, locator: "Rome"}, {source: S2, locator: "Rome"}], how_known: "Both pages place the later career in Rome. Italy is Southern Europe. Iranica also places the procuratorship under Marcus Aurelius. Held at 0.5 because Britannica supposes the procuratorship was in Egypt."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "his"}], how_known: "Iranica uses his."}
  languages_of_work: {value: ["Ancient Greek"], certainty: 0.7, cites: [{source: S2, locator: "written in Greek"}], how_known: "The 1911 Britannica."}
  occupations: {value: ["historian", "advocate"], certainty: 0.7, cites: [{source: S2, locator: "advocate"}], how_known: "The 1911 Britannica."}

contribution:
  primary_domain: history
  era_bucket: ancient
  fields: {value: ["Roman history"], certainty: 0.7, cites: [{source: S1, locator: "Roman History"}, {source: S2, locator: "Roman historian"}], how_known: "The Roman History. The coarse band is ancient. No dated window was available."}
  lasting_original_contributions:
    - {value: "Roman History", year: UNKNOWN, kind: work, lasting: "Iranica and Britannica treat the twenty-four books as the lasting work. Eleven books and fragments survive.", certainty: 1.0, cites: [{source: S1, locator: "twenty-four volumes"}, {source: S2, locator: "twenty-four books"}], how_known: "Iranica and the 1911 Britannica. The books were not opened. No composition year was used."}
  evidence_of_impact:
    - {value: "Britannica says the work is very valuable, especially for the civil wars.", kind: other, certainty: 0.7, cites: [{source: S2, locator: "civil wars"}], how_known: "The 1911 Britannica."}
  major_works:
    - {value: "Roman History", year: UNKNOWN, kind: book, certainty: 1.0, cites: [{source: S1, locator: "Roman History"}, {source: S2, locator: "Romaika"}], how_known: "Iranica and the 1911 Britannica."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Roman History is lasting original work in history.", certainty: 0.7, cites: [{source: S2, locator: "very valuable"}], how_known: "The 1911 Britannica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe the childhood household."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "P39: the lasting book is undated, so the span stays UNKNOWN."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how history stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened. The books were not opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contribution is a work of history. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Alexandrian.", certainty: 0.7, cites: [{source: S1, locator: "ALEXANDRIA"}], how_known: "Iranica. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "P39: undated lasting book."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The first lasting year is unknown."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Appian"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The listed work is history. No sentence of his was read that treats nature as a geometric order.", certainty: 0.5, cites: [{source: S1, locator: "historian"}], how_known: "Iranica. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Appian"}], how_known: "The pages read. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Appian"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with A and B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The history is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Imperial procuratorship", role: "procurator", kind: "government or state body", certainty: 0.5, cites: [{source: S1, locator: "procurator"}, {source: S2, locator: "procurator"}], how_known: "Iranica places the post under Marcus Aurelius. Britannica says the dignity came through Fronto and supposes Egypt. Held at 0.5."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 473"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth year and the death year were not used."
    - "The Roman History was not opened."
  open_questions:
    - "A sentence in the preface that places or denies God. That could score A."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Marie Louise Chaumont, Encyclopaedia Iranica"
    citation: "Chaumont, Marie Louise. Appianus. Encyclopaedia Iranica. Published 15 December 1986. Born probably toward the end of the 1st century A.D. Imperial procurator under Marcus Aurelius. Roman History in twenty-four volumes, composed before 165. https://www.iranicaonline.org/articles/appianus-alexandria-historian/"
    url: "https://www.iranicaonline.org/articles/appianus-alexandria-historian/"
    accessed: 2026-12-26
    reliability_note: "A signed scholarly encyclopedia entry. Used for the life and the history. The books were not opened."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, institutions, heritage]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica, 1911"
    citation: "Encyclopaedia Britannica, 11th edition, 1911. Appian of Alexandria. Flourished under Trajan, Hadrian, and Antoninus Pius. Advocate at Rome. Procurator through Fronto. Roman History in twenty-four books, written in Greek. https://en.wikisource.org/wiki/1911_Encyclopaedia_Britannica/Appian"
    url: "https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Appian"
    accessed: 2026-12-26
    reliability_note: "The 1911 Britannica, read on Wikisource. Used for the career and the language of the history."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, institutions]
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

# Appian

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Appian of Alexandria wrote the Roman History [S1][S2]. Iranica says he was born toward the end of the first century and composed the history before 165 [S1]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Alexandria, advocacy at Rome, and a procuratorship [S1][S2].

## Contribution and impact

The lasting book is undated on the pages used.

## Childhood and education

The childhood household is not described.

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

Alexandrian [S1].

## Timing

The first lasting year and the age are unknown.

## Lane B notes (labeled belief model)

The listed work is history [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence in the preface that places or denies God.

## Research log

- 2026-12-26: Read Encyclopaedia Iranica and the 1911 Britannica on Wikisource.
