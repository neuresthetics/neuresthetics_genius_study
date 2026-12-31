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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Gertrude Bell's translation of a Divan poem on Project Gutenberg. The speaker says the eyes shall see God the Creator mirrored in the face, and God's image in the glass. That is a poem's speaker. Iranica still warns against reading the ghazal persona as the historical poet. The line was not scored. A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Encyclopaedia Iranica, Hafez ii, by Baha al-Din Khorramshahi, and the overview by Ehsan Yarshater. A UNKNOWN: Iranica warns against reading the ghazal persona as the historical poet, and no prose confession was opened. B UNKNOWN: he is a poet, and no statement of his on whether events have exceptions was read. Would not plot. Draft, not reviewed."}

identity:
  id: hafez
  display_name: "Hafez"
  roster:
    canonical_name: "Hafez"
    rank: 310
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: poetry
    field_bucket: literature
  full_name: {value: "Shams al-Din Muhammad of Shiraz", certainty: 0.7, cites: [{source: S1, locator: "Šams-al-Din Moḥammad Širāzi"}], how_known: "Encyclopaedia Iranica, Hafez ii. One source. The sources are unanimous on the name, the article says."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English transliteration. The Persian form was not opened."}
  aliases:
    - {name: "Hafiz", kind: transliteration, cites: [{source: S1, locator: "Hafez"}]}
    - {name: "Khwaja Shams al-Din Muhammad", kind: "title or honorific", cites: [{source: S1, locator: "Ḵᵛāja"}]}

basics:
  birth:
    date: {value: "1315", certainty: 0.5, cites: [{source: S1, locator: "ca. 715/1315"}], how_known: "Iranica gives about 715/1315 and notes that Qasem Ghani argued for 717/1317. Held at 0.5.", alternatives: [{value: "1317", note: "Qasem Ghani's date, as Iranica reports it.", cites: [{source: S1, locator: "717/1317"}]}]}
    place: {value: "Shiraz", modern_name: "Shiraz, Iran", polity_then: "Inju Fars", certainty: 0.7, cites: [{source: S1, locator: "born in Shiraz"}], how_known: "Iranica. One source. The polity is held with the birth years of the Inju period the article describes."}
  death:
    date: {value: "1390", certainty: 0.5, cites: [{source: S1, locator: "792/1390"}], how_known: "Iranica says most modern scholars prefer 792/1390, and that some sources give 791/1389. Held at 0.5.", alternatives: [{value: "1389", note: "Some sources, as Iranica reports them.", cites: [{source: S1, locator: "791/1389"}]}]}
    place: {value: "Shiraz", modern_name: "Shiraz, Iran", certainty: 0.7, cites: [{source: S1, locator: "died there"}], how_known: "Iranica. One source."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "The Divan is the lasting work. Iranica does not date a first ghazal. A floruit is not a composition year."}
  era_bucket: {value: UNKNOWN, how_known: "The first lasting year is UNKNOWN, so the fine bucket is not set."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Shiraz"}], how_known: "Iran is Middle East and North Africa."}
  region_of_work: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Shiraz"}], how_known: "Shiraz. Iran is Middle East and North Africa."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "his"}], how_known: "The article uses his."}
  languages_of_work: {value: [Persian], certainty: 0.7, cites: [{source: S2, locator: "Persian poets"}], how_known: "The overview calls him a Persian poet."}
  occupations: {value: ["poet"], certainty: 0.7, cites: [{source: S1, locator: "greatest poets"}], how_known: "Iranica."}

contribution:
  primary_domain: literature
  era_bucket: medieval
  fields: {value: ["ghazal", "Persian lyric poetry"], certainty: 0.5, cites: [{source: S1, locator: "ca. 715/1315"}, {source: S1, locator: "792/1390"}], how_known: "The dated window used for the coarse band is adult life, because the Divan is undated. The coarse band is medieval. Certainty 0.5 with the life years."}
  lasting_original_contributions:
    - {value: "The Divan, almost entirely ghazals", year: UNKNOWN, kind: "body of work", lasting: "Yarshater says that if a book of poetry is to be found in a Persian home, it is likely to be the Divan of Hafez, and that he represents the zenith of Persian lyric poetry.", certainty: 0.7, cites: [{source: S2, locator: "most popular of Persian poets"}], how_known: "Encyclopaedia Iranica, Hafez i. Undated as a first year."}
  evidence_of_impact:
    - {value: "Yarshater says many of his lines have become proverbial sayings.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S2, locator: "proverbial sayings"}], how_known: "The overview."}
  major_works:
    - {value: "Divan", kind: book, certainty: 0.7, cites: [{source: S2, locator: "Divān"}], how_known: "The overview. Undated."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Divan is lasting original poetry. The overview marks the later place of the book.", certainty: 0.7, cites: [{source: S2, locator: "zenith of Persian lyric poetry"}], how_known: "The overview."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Iranica does not name the household religion. The pen-name is not used as a childhood fact."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Iranica says information about the father comes from late and unreliable sources, or from conjectures drawn from the poetry.", certainty: 0.7, cites: [{source: S1, locator: "late and unreliable sources"}], how_known: "Hafez ii."}
  household_circumstances: {value: UNKNOWN, how_known: "The article does not settle the household."}
  schooling:
    - {value: "Studied the traditional curriculum of Koranic sciences and Arabic, according to the Golandam preface as Iranica reports it.", stage: other, certainty: 0.5, cites: [{source: S1, locator: "Koranic sciences and Arabic"}], how_known: "Iranica reports the preface. Held at 0.5 because the preface's authorship is disputed on the same page."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [Persian], certainty: 0.5, cites: [{source: S1, locator: "Shiraz"}], how_known: "Inferred. The article names Arabic among the studies."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "The Divan is undated, so the span is not set."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages read do not give a prose sentence of his on how poetry or nature stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked Encyclopaedia Iranica, Hafez i and Hafez ii. The pen-name is generally taken to refer to knowing the Quran by heart. That is a later reading of the name, not a confession of his that was opened. Iranica warns against treating the poetic I as the historical poet."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ISLAM, reason: "The pen-name and the studies point that way. His own confession was not opened. Not scored."}
    - {code: ATHE, reason: "Not stated. Yarshater records attacks on Sufis; that is not a scored system."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked Hafez i and Hafez ii. No prose sentence of his on where God is was opened. Ghazal lines were not scored, because Iranica says the distinction between the historical poet and the poetic persona is of constant relevance, and because a poem's speaker is not scored as the person's own voice without that check (P42)."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is a poet, not a scientist (P30). No statement of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No prose sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A, B, and the code stay unknown. The ghazal persona was not scored. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Iranica places him as a poet of Shiraz in Fars.", certainty: 0.7, cites: [{source: S1, locator: "Shiraz"}], how_known: "Hafez ii. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated. The traditional curriculum is recorded under schooling."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "The Divan is undated."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The first lasting year is UNKNOWN."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "No prose confession of his was opened. The ghazal persona was not scored.", certainty: 0.7, cites: [{source: S1, locator: "persona of the poet"}], how_known: "Hafez ii."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The lasting work is lyric poetry. No geometric construction was read.", certainty: 0.5, cites: [{source: S2, locator: "ghazals"}], how_known: "The overview. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No prose sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "persona"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A poet with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Divan is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "Iranica takes the pen-name to refer to knowing the Quran by heart. That is not a stated adult affiliation of his that was opened."
  conformity_pressure:
    level: unknown
    evidence: "The pages read describe the moral police of Mobarez al-Din as a poetic target. They do not document a sanction against Hafez for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions: []
collaborators:
  - {value: "Shah Shoja, Muzaffarid patron", relation: "mentor or employer", certainty: 0.7, cites: [{source: S1, locator: "Shah Šojāʿ"}], how_known: "Hafez ii. No roster id was checked."}
  - {value: "Abu Eshaq Inju, earlier patron", relation: "mentor or employer", certainty: 0.7, cites: [{source: S1, locator: "Abu Esḥāq Inju"}], how_known: "Hafez ii. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 310"}], how_known: "The study roster."}
  controversies:
    - {value: "Iranica says details of his life are extremely sketchy, and that later biographical sketches are often unreliable.", certainty: 0.7, cites: [{source: S1, locator: "extremely sketchy"}], how_known: "Hafez ii."}
  data_quality_flags:
    - "Life facts rest on Encyclopaedia Iranica."
    - "Birth and death years are approximate and held at 0.5."
    - "No ghazal was opened in a scholarly translation for a locus score."
    - "The Divan is undated, so the span and the fine era bucket stay UNKNOWN."
  open_questions:
    - "A prose sentence of his on God, or a ghazal line that a scholarly source treats as his own voice rather than the persona. That could score A."
    - "A dated first ghazal, if one can be fixed."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Baha al-Din Khorramshahi"
    citation: "Khorramshahi, Baha al-Din. 'Hafez ii. Hafez's Life and Times.' Encyclopaedia Iranica. Born Shiraz about 715/1315. Died Shiraz about 792/1390. https://www.iranicaonline.org/articles/hafez-ii/"
    url: "https://www.iranicaonline.org/articles/hafez-ii/"
    accessed: 2026-12-26
    reliability_note: "A signed Iranica article. One source for the life facts. Birth and death stay at 0.5 because the article records competing years. Used for the life. Not used for a worldview score."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, timing, collaborators, heritage, review]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Ehsan Yarshater"
    citation: "Yarshater, Ehsan. 'Hafez i. An Overview.' Encyclopaedia Iranica. The Divan and the ghazals. https://www.iranicaonline.org/articles/hafez-i/"
    url: "https://www.iranicaonline.org/articles/hafez-i/"
    accessed: 2026-12-26
    reliability_note: "A signed Iranica overview. Used for the lasting work and the impact."
    source_quality: "reference entry"
    used_for: [contribution, basics]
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

# Hafez

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Hafez was born in Shiraz about 1315 and died there about 1390 [S1]. He is known for the Divan of ghazals [S2]. Iranica warns against reading the poetic I as the historical poet [S1]. No prose confession of his was opened. A is unknown. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Shiraz, the Inju and Muzaffarid patrons, and the Divan [S1] [S2].

## Contribution and impact

The lasting work is the Divan. It is undated. The coarse band is medieval.

## Childhood and education

The traditional curriculum is reported from a preface whose authorship Iranica says is disputed [S1]. The household religion was not stated.

## Adult working worldview

No prose sentence of his on God was opened. The ghazal persona was not scored. A is unknown. B is unknown. He would not plot.

## Heritage (context only)

Iranica places him as a poet of Shiraz [S1]. Context only.

## Timing

The first lasting year is unknown. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is lyric poetry [S2]. No circle was scored. Belief, not a finding.

## Open questions

A prose sentence of his on God, or a ghazal line that scholarship treats as his own voice. A dated first ghazal.

## Research log

- 2026-12-26: Read Encyclopaedia Iranica, Hafez i and Hafez ii. No ghazal was opened for a score.
- 2026-12-31: Read Bell's Gutenberg translation. God the Creator is named in the poem. Not scored. A stays UNKNOWN.
