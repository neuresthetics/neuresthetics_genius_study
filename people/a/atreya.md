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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article on the Charaka Samhita. A UNKNOWN: no sentence of his on God was opened. B BELOW_THRESHOLD: the teachings are handed down through disciples' compendiums, and the text was not opened (P42). Would not plot. Draft, not reviewed."}

identity:
  id: atreya
  display_name: "Atreya"
  roster:
    canonical_name: "Atreya"
    rank: 492
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: medicine
    field_bucket: medicine
  full_name: {value: "Punarvasu Atreya", certainty: 0.7, cites: [{source: S1, locator: "Punarvasu Atreya"}], how_known: "The Britannica Kids scholars article on the Charaka Samhita. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English. The Sanskrit form was not opened."}
  aliases:
    - {name: "Atreya", kind: "roster alias"}

basics:
  birth:
    date: {value: UNKNOWN, how_known: "The Britannica article names him as the teacher of Agnivesha and does not give a birth year."}
    place: {value: UNKNOWN, how_known: "The article does not name a birthplace."}
  death:
    date: {value: UNKNOWN, how_known: "No death year was given."}
    place: {value: UNKNOWN, how_known: "Not stated."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "The article says the original text was written several centuries before the 1st century CE by Agnivesha, a disciple. No year of Atreya's own teaching is given."}
  era_bucket: {value: UNKNOWN, how_known: "The first lasting year is UNKNOWN, so the fine bucket is not set."}
  region_of_birth: {value: "South Asia", certainty: 0.5, cites: [{source: S1, locator: "Indian medicine"}], how_known: "The article places the medicine in India. The birthplace is unknown. Held at 0.5."}
  region_of_work: {value: "South Asia", certainty: 0.5, cites: [{source: S1, locator: "Ayurveda"}], how_known: "The work is Indian medicine. Held at 0.5 because the life is thin."}
  sex_as_recorded: {value: "male", certainty: 0.5, cites: [{source: S1, locator: "scholar"}], how_known: "The article does not use a pronoun for Atreya. The male reading is the usual one and is held at 0.5."}
  languages_of_work: {value: [Sanskrit], certainty: 0.5, cites: [{source: S1, locator: "Samhita"}], how_known: "The treatise is the Sanskrit medical text. Held at 0.5 because the page does not name the language."}
  occupations: {value: ["physician", "teacher"], certainty: 0.7, cites: [{source: S1, locator: "Ayurvedic scholar"}], how_known: "The article."}

contribution:
  primary_domain: medicine
  era_bucket: ancient
  fields: {value: ["Ayurveda", "medical teaching"], certainty: 0.5, cites: [{source: S1, locator: "Atreya's school"}], how_known: "The school is placed before the 1st century CE text. The coarse band is ancient. Certainty 0.5 because the life is thin."}
  lasting_original_contributions:
    - {value: "A school of Ayurveda whose six disciples each composed a samhita, including Agnivesha", year: UNKNOWN, kind: "body of work", lasting: "Britannica says each disciple composed a compendium incorporating ideas from Atreya's school, and that the Agnivesha Samhita was later revised by Charaka.", certainty: 0.7, cites: [{source: S1, locator: "six disciples"}], how_known: "The article. Undated."}
  evidence_of_impact:
    - {value: "Britannica names him as the Ayurvedic scholar whose disciple Agnivesha wrote the text later revised as the Charaka Samhita.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "Punarvasu Atreya"}], how_known: "The article."}
  major_works: []
  honours: []
  definition_fit: {value: "arguable", rationale: "The school is lasting. Britannica attributes the original text to Agnivesha, not to Atreya. The roster keeps the name. The fit is arguable because the teachings survive through disciples.", certainty: 0.5, cites: [{source: S1, locator: "Agnivesha"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The article does not name a household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The article does not describe a household."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "The years are UNKNOWN, so the span is not set."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not quote a sentence of his on how medicine stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica article on the Charaka Samhita. It does not quote a confession of his. The Samhita was not opened (P42)."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: HINDU, reason: "The medicine is Ayurveda. That is not a confession of his that was opened."}
    - {code: BUDDH, reason: "Not stated on the page used."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Britannica article. It does not quote a sentence of his that says where God is, or that there is no God. The Samhita was not opened."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). Britannica says the disciples incorporated ideas from Atreya's school and their own understanding. A text handed down under a teacher's name scores nothing unless a source attributes that specific text to him (P42). The Samhita was not opened. The evidence is present and stays below the bar.", note: "If a scholarly source attributes a specific medical layer to him, and that layer is opened, B could be scored under P35."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. Coder's call: B stays below the bar, because the teachings survive through disciples' compendiums and the text was not opened (P42). He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The article does not settle a heritage label."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "The years are UNKNOWN."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The birth year and the first lasting year are UNKNOWN."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown and B stays below the bar.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was opened. The Samhita was not opened.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The article describes a school and does not describe a geometric form of the teaching.", certainty: 0.5, cites: [{source: S1, locator: "school of thought"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A medical teacher with A unknown and B below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The school is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Britannica article on the Charaka Samhita does not state an adult religious affiliation of his."
  conformity_pressure:
    level: unknown
    evidence: "The article does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions: []
collaborators:
  - {value: "Agnivesha, named as one of six disciples", relation: "student or assistant", certainty: 0.7, cites: [{source: S1, locator: "Agnivesha"}], how_known: "The article. No roster id was checked."}
  - {value: "Charaka, who revised the Agnivesha compendium", relation: "influenced", roster_id: charaka, certainty: 0.5, cites: [{source: S1, locator: "Charaka"}], how_known: "The article. The revision is of Agnivesha's text. Held at 0.5. The roster id is in person_ids.csv."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 492"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on one Britannica article about the Charaka Samhita."
    - "Birth, death, and birthplace are UNKNOWN."
    - "The Samhita was not opened."
    - "The teachings survive through disciples (P42)."
  open_questions:
    - "A scholarly attribution of a specific layer of the Samhita to Atreya, and that layer opened. That could bear on A or B."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Anoushka Pant and the Editors of Encyclopaedia Britannica"
    citation: "Pant, Anoushka, and the Editors of Encyclopaedia Britannica. 'Charaka Samhita.' Britannica Kids, Scholars. Punarvasu Atreya, teacher of Agnivesha. https://kids.britannica.com/scholars/article/Charaka-Samhita/599101"
    url: "https://kids.britannica.com/scholars/article/Charaka-Samhita/599101"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. Used for the school and the disciple list. Not used for a worldview score. The Samhita itself was not opened."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, worldview, timing, collaborators, review]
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

# Atreya

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Punarvasu Atreya is named by Britannica as the Ayurvedic scholar whose disciple Agnivesha wrote the text later revised as the Charaka Samhita [S1]. No sentence of his on God was opened. A is unknown. B stays below the bar. He would not plot. The chart image was not redrawn.

## Life and work

The article gives no birth year and no death year [S1].

## Contribution and impact

The first lasting year is UNKNOWN. The coarse band is ancient.

## Childhood and education

The article does not describe the childhood.

## Adult working worldview

No sentence of his on God was opened. A is unknown. B stays below the bar. He would not plot.

## Heritage (context only)

The article does not settle a heritage label.

## Timing

The age at the first lasting work is UNKNOWN. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The article describes a school [S1]. No circle was scored. Belief, not a finding.

## Open questions

A scholarly attribution of a specific layer of the Samhita to Atreya.

## Research log

- 2026-12-26: Read the Britannica Kids scholars article on the Charaka Samhita. The Samhita was not opened.
