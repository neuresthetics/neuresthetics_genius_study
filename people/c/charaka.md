---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Nayana Sharma's authorship essay. Caraka is the redactor of Agnivesha's tantra, and Dridhabala later supplied lost chapters. The essay does not isolate a sentence of his on God. A stays UNKNOWN. B stays below the bar (P42). Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article on the Charaka Samhita, the Encyclopedia.com entry, and Encyclopaedia Iranica on Caraka. A UNKNOWN: no sentence of his on God was opened. B BELOW_THRESHOLD: the Samhita is a revision of an earlier text, and the text was not opened (P42). Would not plot. Draft, not reviewed."}

identity:
  id: charaka
  display_name: "Charaka"
  roster:
    canonical_name: "Charaka"
    rank: 262
    F: 2
    models: [Claude, DeepSeek]
    band: "extended (2)"
    status: core
    field: medicine
    field_bucket: medicine
  full_name: {value: "Charaka", certainty: 0.7, cites: [{source: S1, locator: "credited to Charaka"}], how_known: "The Britannica Kids scholars article. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. The Sanskrit form was not opened."}
  aliases:
    - {name: "Caraka", kind: transliteration, cites: [{source: S3, locator: "CARAKA"}]}
    - {name: "Charaka Samhita", kind: other, cites: [{source: S1, locator: "Charaka Samhita"}]}

basics:
  birth:
    date: {value: UNKNOWN, how_known: "Britannica says he is thought to have flourished between the 2nd century BCE and the 2nd century CE. No birth year was given."}
    place: {value: UNKNOWN, how_known: "The pages used do not name a birthplace."}
  death:
    date: {value: UNKNOWN, how_known: "No death year was given."}
    place: {value: UNKNOWN, how_known: "Not stated."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "Britannica says the Samhita as it exists today is thought to have arisen in the 1st century CE. That is a text date, not a dated contribution of a recoverable author (P39)."}
  era_bucket: {value: UNKNOWN, how_known: "The first lasting year is UNKNOWN, so the fine bucket is not set."}
  region_of_birth: {value: "South Asia", certainty: 0.5, cites: [{source: S1, locator: "Indian medicine"}], how_known: "The article places the medicine in India. The birthplace is unknown. Held at 0.5."}
  region_of_work: {value: "South Asia", certainty: 0.5, cites: [{source: S1, locator: "Ayurveda"}], how_known: "The work is Indian medicine. Held at 0.5 because the life is thin."}
  sex_as_recorded: {value: "male", certainty: 0.5, cites: [{source: S1, locator: "practitioner"}], how_known: "The article does not use a pronoun for Charaka. The male reading is the usual one and is held at 0.5."}
  languages_of_work: {value: [Sanskrit], certainty: 0.5, cites: [{source: S1, locator: "Samhita"}], how_known: "The treatise is the Sanskrit medical text. Held at 0.5 because the page does not name the language."}
  occupations: {value: ["physician"], certainty: 0.7, cites: [{source: S1, locator: "practitioner"}], how_known: "The article."}

contribution:
  primary_domain: medicine
  era_bucket: ancient
  fields: {value: ["Ayurveda", "diagnosis", "therapeutics"], certainty: 0.5, cites: [{source: S1, locator: "1st century ce"}], how_known: "The text date sits before 500. The coarse band is ancient. Certainty 0.5 because the author and the date are both held loosely."}
  lasting_original_contributions:
    - {value: "The Charaka Samhita, a revision of the Agnivesha compendium, in eight parts", year: UNKNOWN, kind: work, lasting: "Britannica says Charaka revised, refined, and annotated the Agnivesha Samhita, and that he placed special emphasis on the diagnosis of disease.", certainty: 0.7, cites: [{source: S1, locator: "revised, refined, and annotated"}], how_known: "The article. The text date is the 1st century CE. The author's own year is UNKNOWN."}
  evidence_of_impact:
    - {value: "Britannica calls the Charaka Samhita a comprehensive text on ancient Indian medicine.", kind: "standard textbook canon", certainty: 0.7, cites: [{source: S1, locator: "comprehensive text"}], how_known: "The article."}
  major_works:
    - {value: "Charaka Samhita", kind: book, certainty: 0.7, cites: [{source: S1, locator: "Charaka Samhita"}], how_known: "The article. The text was not opened."}
  honours: []
  definition_fit: {value: "arguable", rationale: "The Samhita is lasting medical work. Britannica says the original text was written by Agnivesha and later revised by Charaka. The roster keeps the name. The fit is arguable because the revision history is layered.", certainty: 0.5, cites: [{source: S1, locator: "Later revised"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe a household."}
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
  working_years: {value: UNKNOWN, how_known: "The author's years are UNKNOWN, so the span is not set."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not quote a sentence of his on how medicine stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica article, the Encyclopedia.com entry, and Encyclopaedia Iranica. None quotes a confession of his. The Samhita was not opened (P42)."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: HINDU, reason: "The medicine is Ayurveda. That is not a confession of his that was opened."}
    - {code: BUDDH, reason: "Iranica notes a Chinese Buddhist text that names Kanishka's physician Caraka. That is not scored."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the three reference pages. None quotes a sentence of his that says where God is, or that there is no God. The Samhita was not opened. Sharma's authorship essay treats him as the redactor of a layered text (P42).", cites: [{source: S5, locator: "pratisaṃskarta"}]}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). Britannica describes diagnosis, the three humors, and fetal development in the Samhita. The text is a revision of Agnivesha's compendium, and it was not opened. A text handed down under the name scores nothing unless a source attributes that specific text to him (P42). The evidence is present and stays below the bar.", note: "If a scholarly source attributes a specific medical layer to him, and that layer is opened, B could be scored under P35."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. Coder's call: B stays below the bar, because the Samhita is a layered revision and was not opened (P42). He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not settle a heritage label."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "The author's years are UNKNOWN."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The birth year and the first lasting year are UNKNOWN."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown and B stays below the bar.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "No sentence of his on God was opened. The Samhita was not opened.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The pages read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The lasting work classifies the body by three humors and by diagnostic signs.", certainty: 0.5, cites: [{source: S1, locator: "tridosha"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A medical name with A unknown and B below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Samhita is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The three reference pages do not state an adult religious affiliation of his."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions: []
collaborators:
  - {value: "Agnivesha, whose compendium the article says Charaka revised", relation: "influenced by", certainty: 0.7, cites: [{source: S1, locator: "Agnivesha"}], how_known: "The article. No roster id was checked."}
  - {value: "Punarvasu Atreya, named as the teacher of Agnivesha", relation: "influenced by", certainty: 0.5, cites: [{source: S1, locator: "Punarvasu Atreya"}], how_known: "The article. The teacher is of Agnivesha, not stated as Charaka's own teacher. Held at 0.5."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 262"}], how_known: "The study roster."}
  controversies:
    - {value: "Iranica says it has been suggested that Kanishka's physician Caraka was the same person as the redactor of the Samhita, and points to Meulenbeld for the evidence.", certainty: 0.7, cites: [{source: S3, locator: "suggested that this Caraka"}], how_known: "Encyclopaedia Iranica."}
    - {value: "Encyclopedia.com says he reportedly served as court physician for Kanishka, or at least for the ruling Kushan dynasty.", certainty: 0.5, cites: [{source: S2, locator: "court physician"}], how_known: "The Encyclopedia.com entry. Held at 0.5 because the entry hedges."}
  data_quality_flags:
    - "Life facts rest on three short reference pages."
    - "Birth, death, and birthplace are UNKNOWN."
    - "The Samhita was not opened."
    - "The text is a revision of an earlier compendium (P42)."
  open_questions:
    - "A scholarly attribution of a specific layer of the Samhita to Charaka, and that layer opened. That could bear on A or B."
    - "Whether Kanishka's physician is the same person as the redactor."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Anoushka Pant and the Editors of Encyclopaedia Britannica"
    citation: "Pant, Anoushka, and the Editors of Encyclopaedia Britannica. 'Charaka Samhita.' Britannica Kids, Scholars. Charaka flourished between the 2nd century BCE and the 2nd century CE. The text as it exists arose in the 1st century CE. https://kids.britannica.com/scholars/article/Charaka-Samhita/599101"
    url: "https://kids.britannica.com/scholars/article/Charaka-Samhita/599101"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. Used for the work and the floruit. Not used for a worldview score. The Samhita itself was not opened."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, worldview, timing, collaborators, review]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Encyclopedia.com"
    citation: "Encyclopedia.com. 'Charaka.' Science and Its Times. Flourished second century AD. Court physician for Kanishka, or at least for the Kushan dynasty. https://www.encyclopedia.com/science/encyclopedias-almanacs-transcripts-and-maps/charaka"
    url: "https://www.encyclopedia.com/science/encyclopedias-almanacs-transcripts-and-maps/charaka"
    accessed: 2026-12-26
    reliability_note: "A short reference entry. Used for the Kanishka report only."
    source_quality: "reference entry"
    used_for: [review]
  - id: S3
    type: secondary
    kind: encyclopedia
    author: "Ronald E. Emmerick"
    citation: "Emmerick, Ronald E. 'Caraka.' Encyclopaedia Iranica. Published 15 December 1990. The Samhita is Caraka's revision of the Agnivesatantra. https://www.iranicaonline.org/articles/caraka-indian-physician/"
    url: "https://www.iranicaonline.org/articles/caraka-indian-physician/"
    accessed: 2026-12-26
    reliability_note: "A signed Iranica article. Used for the name and the revision."
    source_quality: "reference entry"
    used_for: [identity, review]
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
  - id: S5
    type: secondary
    kind: other
    author: "Nayana Sharma"
    citation: "Sharma, Nayana. 'The Question of Authorship.' Charaka Samhita and Sushruta Samhita, 2015. https://www.wisdomlib.org/hinduism/essay/charaka-samhita-and-sushruta-samhita/d/doc1146961.html"
    url: "https://www.wisdomlib.org/hinduism/essay/charaka-samhita-and-sushruta-samhita/d/doc1146961.html"
    accessed: 2026-12-31
    reliability_note: "A scholarly essay on layered authorship. Not used to score an axis (P42)."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
---

# Charaka

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Charaka is the name credited with the Charaka Samhita, a revision of an earlier Ayurvedic compendium [S1] [S3]. Britannica places the floruit between the 2nd century BCE and the 2nd century CE [S1]. No sentence of his on God was opened. A is unknown. B stays below the bar. He would not plot. The chart image was not redrawn.

## Life and work

The pages used give a floruit and a text, and they do not give a birth year or a birthplace [S1]. Iranica records the suggestion that Kanishka's physician was the same person as the redactor [S3].

## Contribution and impact

The lasting work is the Samhita. The author's year is unknown. The coarse band is ancient.

## Childhood and education

The pages used do not describe a childhood.

## Adult working worldview

No sentence of his on God was opened. A is unknown. The Samhita is a layered revision and was not opened. B stays below the bar. He would not plot.

## Heritage (context only)

No heritage line was taken from the pages used.

## Timing

The first lasting year is unknown. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work classifies the body by humors and signs [S1]. No circle was scored. Belief, not a finding.

## Open questions

A scholarly attribution of a specific layer of the Samhita, and that layer opened. Whether Kanishka's physician is the redactor.

## Research log

- 2026-12-26: Read the Britannica Kids scholars article, the Encyclopedia.com entry, and Encyclopaedia Iranica on Caraka. The Samhita was not opened.
- 2026-12-31: Read Sharma's authorship essay. Layered text. A stays UNKNOWN.
