---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 3
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Rosenthal volume 1 chapter on the sun and the moon in a web PDF. He says God gave them constant movement. The prostration under the Throne is a report he transmits from the Prophet. Constant movement does not say whether events have exceptions. B stays below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "The Rosenthal preface was re-read in a web PDF. The sun and the moon run constantly, and time is measured by their running. He does not say whether events have exceptions. B stays below the bar. Would not plot."}
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from Waines's Britannica article body. A 0 at 0.7 from the History preface in Rosenthal's English: he confesses one God, creator, with no partner, whom circumstances do not change. B stays below the bar. Would not plot. Draft, not reviewed."}

identity:
  id: al-tabari
  display_name: "Al-Tabari"
  roster:
    canonical_name: "Al-Tabari"
    rank: 430
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: history
    field_bucket: history
  full_name: {value: "Abu Ja'far Muhammad ibn Jarir al-Tabari", certainty: 0.7, cites: [{source: S1, locator: "Also known as"}], how_known: "The article's name line. One source. Diacritics are not copied."}
  native_name: {value: UNKNOWN, how_known: "The Arabic printing was not opened. The English title is Ta'rikh al-Rusul wa al-Muluk."}
  aliases:
    - {name: "Abu Ja'far Muhammad ibn Jarir al-Tabari", kind: transliteration}

basics:
  birth:
    date: {value: "839", certainty: 0.5, cites: [{source: S1, locator: "c. 839"}], how_known: "The article lead says about 839. One source, and the year is approximate, so 0.5."}
    place: {value: "Amol, Tabaristan", modern_name: "Amol, Iran", polity_then: "Tabaristan", certainty: 0.7, cites: [{source: S1, locator: "Amol, Tabaristan"}], how_known: "The article lead. Iran in the study's region table."}
  death:
    date: {value: "923", certainty: 0.7, cites: [{source: S1, locator: "923"}], how_known: "The article lead. One source. No day was given."}
    place: {value: "Baghdad", modern_name: "Baghdad, Iraq", polity_then: "Abbasid caliphate", certainty: 0.7, cites: [{source: S1, locator: "Baghdad"}], how_known: "The article lead and the life section."}
  first_lasting_contribution_year: {value: 915, certainty: 0.5, cites: [{source: S1, locator: "915"}], how_known: "The History terminates in 915. The Commentary came first, and its year is not given, so 915 may be late."}
  era_bucket: {value: "500 to 1399", certainty: 0.5, cites: [{source: S1, locator: "915"}], how_known: "915 is in this bucket if that is the year used (P2). The start of the work is undated."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Tabaristan"}], how_known: "Iran is Middle East and North Africa in regions.csv (the study's exception to the M49 line)."}
  region_of_work: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Baghdad"}], how_known: "Iraq is the same region in regions.csv. He also studied in Syria and Egypt."}
  sex_as_recorded: {value: "male", certainty: 1.0, cites: [{source: S1, locator: "he"}, {source: S2, locator: "I confess"}], how_known: "The article uses he. The preface is first person. Two sources."}
  languages_of_work: {value: [Arabic], certainty: 0.7, cites: [{source: S1, locator: "Ta'rikh"}, {source: S2, locator: "Rosenthal"}], how_known: "The article gives the Arabic title. The text read is an English translation of that book."}
  occupations: {value: ["historian", "scholar"], certainty: 0.7, cites: [{source: S1, locator: "Muslim scholar"}], how_known: "The article."}

contribution:
  primary_domain: history
  era_bucket: medieval
  fields: {value: ["Islamic history", "Quran commentary"], certainty: 0.7, cites: [{source: S1, locator: "History"}, {source: S1, locator: "Commentary"}], how_known: "The Commentary, then the History, which ends in 915. The coarse band is medieval. The start year of the Commentary is not given."}
  lasting_original_contributions:
    - {value: "Quran Commentary", year: 915, kind: work, lasting: "The article says it assembles the reports transmitted up to his time and became a basic tafsir. The year is not given. 915 is the History's end, and the Commentary came first, so the year may be late.", certainty: 0.5, cites: [{source: S1, locator: "Commentary"}], how_known: "The article. The Commentary was not opened."}
    - {value: "History of Prophets and Kings", year: 915, kind: work, lasting: "The article says the History runs from the Creation to the year 915, arranged as annals after the hijrah, and that a Samanid prince had it translated into Persian about 963.", certainty: 0.7, cites: [{source: S1, locator: "915"}], how_known: "The article. The preface was read in English. The annals were not scored."}
  evidence_of_impact:
    - {value: "A Persian translation for the Samanid prince Mansur ibn Nuh, about 963.", kind: "institutional or technological lineage", certainty: 0.7, cites: [{source: S1, locator: "963"}], how_known: "The article."}
  major_works:
    - {value: "History of Prophets and Kings", year: 915, kind: book, certainty: 0.7, cites: [{source: S2, locator: "preface"}], how_known: "Rosenthal's English of volume 1. The Arabic was not opened. 915 is the terminal year in the article."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Commentary and the History are lasting original compendia, and the article marks both as the foundation of later Quranic and historical study.", certainty: 0.7, cites: [{source: S1, locator: "foundations"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The adult preface is a Muslim confession. A childhood household is not described."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Amol is the birthplace. The household is not described."}
  schooling:
    - {value: "He left Amol to study in the major centres of learning in Iraq, Syria, and Egypt, and later taught and wrote in Baghdad.", stage: other, certainty: 0.7, cites: [{source: S1, locator: "centres of learning"}], how_known: "The life section. No school is named."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [Arabic], certainty: 0.5, cites: [{source: S1, locator: "Amol"}], how_known: "Inferred from the Arabic book and the region. Not named as a childhood language."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "to 915", certainty: 0.5, cites: [{source: S1, locator: "915"}], how_known: "The History ends in 915. The Commentary came first and is undated. He died in 923."}
  nominal_affiliations:
    - {value: "In the preface he confesses that there is no God but God, and that Muhammad is His messenger.", certainty: 0.7, cites: [{source: S2, locator: "I confess"}], how_known: "The English preface. A legal school is a separate matter: the article says he set up his own school of jurisprudence and stood back from the Hanbali faction. That is not the confession."}
  self_described_science_religion_relation: {value: "The preface says knowledge of past men comes by transmission, and only very exceptionally by rational argument. It does not say whether physical events have exceptions.", certainty: 0.7, cites: [{source: S2, locator: "rational arguments"}], how_known: "The same preface, later than the confession. The article's sentence that the ultimate explanation is known to God alone is the article's summary, not his, and was not scored."}
  primary_system: {value: ISLAM, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "I confess"}], how_known: "He confesses one God with no partner, and Muhammad as the messenger. The Arabic was not opened, so not 1.0.", alternatives: [{value: CLASS_THEISM, note: "If the code follows the creator who is one and unchanging, and the messenger sentence is only the frame, the code is classical theism. He names the messenger in the same confession.", cites: [{source: S2, locator: "no partner"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ISLAM, reason: "The confession is one God and Muhammad as messenger."}
    - {code: CLASS_THEISM, reason: "The alternative. Creator from no model, one, not changed by circumstances."}
    - {code: DEISM, reason: "Against: he asks God to bring him close, and he says God tests people by worship and bestows favors. Not a distant creator known only by reason (P27)."}
    - {code: PANT, reason: "Against: creation is from no model, and circumstances do not change Him. God is not the world."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "I confess"}], how_known: "The Arabic was not opened, and the text is an OCR layer, so not 1.0. He confesses one God, and the praise says the creator is not changed by circumstances and was not made from a model.", alternatives: [{value: 1, note: "If 'He reaches the eyes' is presence in the world and the confession is only oneness, A is 1. The same lines say the eyes do not reach Him and circumstances do not change Him.", cites: [{source: S2, locator: "reaches them"}]}], rationale: "A transcendent person. One God, no partner, creator from no original, not changed by circumstances, not reached by the eyes. Not the world, and not a God only inside it."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). The preface says the sun and the moon run constantly. In the chapter on their creation he says God gave them constant movement (S2). The reports that the sun prostrates under the Throne are transmitted reports, not his account (P42). Constant movement does not say whether the course of events has exceptions.", note: "The constant-movement sentence was the line checked."}
    C_ledger: {value: UNKNOWN, how_known: "He says God tests by worship and bestows favors. That is the creation account in the preface. It was not separated from the confession far enough to score a ledger on its own."}
    D_authority: {value: UNKNOWN, how_known: "Relying on transmitters for the history of men is a method for events he did not see. It does not rank revelation against observation for the world's order."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7). Jinn and men are in a Quran verse he quotes."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "B is below the bar. The true branch needs B at least 3 at 0.7 (P4).", note: "A is 0, which is the right side of the true branch, and B is the axis under the bar."}
  statements:
    - text: "I confess that there is no God but God, being one and having no partner. I confess that Muhammad is His noble servant and His trustworthy Messenger."
      cites: [{source: S2, locator: "I confess"}]
      date: "915"
      context: "The author's preface to the History, after the praise of the creator. The History ends in 915, so the preface is not later than that. It may be earlier."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-12
      note: "Rosenthal's English, read from a text layer. Page images were not viewed. The Arabic was not opened. Long s and broken words in the layer were joined. Quran verses he quotes were not scored as his wording."
    - text: "He remains after everyone infinitely without term. ... circumstances do not change Him, fatigue does not affect Him, and (the passing of) days and nights does not diminish His authority because He is the Creator of all eternal and temporal time."
      cites: [{source: S2, locator: "circumstances do not change Him"}]
      date: "915"
      context: "The same preface. The first clause is the opening praise. The second is the introduction after the confession."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-12
      note: "Third person, in a preface he writes as his own. The Arabic was not opened."
  changes_over_life: []
  coder_notes: "Coder's call: A is 0 from the confession and the lines that he is not changed by circumstances. B stays below the bar. He would not plot. The article's sentence that history's ultimate explanation is known to God alone is the article's summary and was not scored. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Tabaristan and Baghdad are the places. No further label was read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The confession is adult. A childhood rite is not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "to 915", certainty: 0.5, cites: [{source: S1, locator: "915"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 76, certainty: 0.5, cites: [{source: S1, locator: "c. 839"}, {source: S1, locator: "915"}], how_known: "915 minus 839, no month adjustment (P30). Birth is about 839, and the Commentary may start earlier, so the age is not firm."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 0. No axis is at 3 or 4 with certainty 0.7."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The preface is inside the span and is not a LIO-type score.", certainty: 0.7, cites: [{source: S2, locator: "I confess"}], how_known: "The preface."}
  worldview_during_major_work: {value: "The preface is the text of the History, which ends in 915. No earlier sentence was used.", certainty: 0.7, cites: [{source: S2, locator: "preface"}], how_known: "The Commentary was not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is a history and a commentary, not a formal system.", certainty: 0.7, cites: [{source: S1, locator: "History"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S1, locator: "centres of learning"}], how_known: "The studies are not dated against a form."}
  circle_present: {value: "no", rationale: "He confesses a creator who is not changed by circumstances and was not made from a model. That is not identifying God with the world.", certainty: 0.7, cites: [{source: S2, locator: "circumstances do not change Him"}], how_known: "The preface. Lane B only."}
  reading: "Lane B, as belief, not a finding. A creator who is not the world is not the labeled circle. The fear hypothesis is not applied."
  notes: "The confession is Lane A. This block does not change it."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: muslim
    detail: "He confesses that there is no God but God and that Muhammad is His messenger. The article also says he stood back from the Hanbali school and set up a school of law that did not last. The confession is the affiliation used here."
    cites: [{source: S2, locator: "I confess"}]
  conformity_pressure:
    level: unknown
    evidence: "The article describes rebellion and controversy in the caliphate. It does not document a sanction against him for this confession."
  practice_gap:
    gap: unknown
    evidence: "The preface states the confession. It does not describe attendance or a rite."

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 430"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Arabic preface was not opened. The scored wording is Rosenthal's English, read from a text layer."
    - "Birth is about 839. The Commentary's year is not given, so 915 may be late for the first work."
    - "The article's Top Questions box is an AI summary and was not used."
  open_questions:
    - "The Arabic preface, if Rosenthal's English departs from it."
    - "A sentence of his on whether the course of events has exceptions. That would move B."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "David Waines"
    citation: "Waines, David. 'al-Tabari.' Encyclopaedia Britannica. https://www.britannica.com/biography/al-Tabari"
    url: "https://www.britannica.com/biography/al-Tabari"
    accessed: 2026-12-12
    reliability_note: "A signed article. The body and the lead were used. The Top Questions box is marked as created by AI and was not used."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "al-Tabari"
    citation: "al-Tabari. The History of al-Tabari, volume 1: General Introduction and From the Creation to the Flood. Translated by Franz Rosenthal. Albany: State University of New York Press, 1989. Text layer: https://archive.org/stream/TheHistoryOfTheProphetsAandKings/"
    url: "https://archive.org/stream/TheHistoryOfTheProphetsAandKings/"
    accessed: 2026-12-12
    reliability_note: "His preface, in Rosenthal's English. The text layer of an Internet Archive copy. Page images were not viewed. The Arabic was not opened. Quran quotations inside the preface were not scored as his wording. The article's paraphrase that the ultimate explanation is known to God alone was not scored."
    source_quality: "archive scan (OCR only)"
    used_for: [worldview, religion_conformity]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-12
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Al-Tabari

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Al-Tabari was born about 839 in Amol, Tabaristan, and died in 923 in Baghdad [S1]. The History ends in 915 [S1]. In the preface he confesses that there is no God but God, one, with no partner, and that Muhammad is His messenger [S2]. primary_system is ISLAM. A is 0 at 0.7. B stays below the bar. He would not plot. The chart image was not redrawn.

## Life and work

He studied in Iraq, Syria, and Egypt, and taught and wrote in Baghdad [S1]. The Commentary came before the History [S1]. A Persian translation of the History was made about 963 [S1].

## Contribution and impact

The span used runs to 915. The coarse band is medieval. The Commentary's year is not given.

## Childhood and education

The article does not describe a childhood church. The studies away from Amol are the schooling it names [S1].

## Adult working worldview

The preface confesses one God with no partner, and a creator whom circumstances do not change [S2]. A is 0. The alternative is 1. He says God gave the sun and the moon constant movement [S2]. That is not a statement that events have exceptions, or that they have none. B stays below the bar. mid_basin stays below the bar because B is unset.

The article says that for him the ultimate explanation lay beyond history and was known to God alone [S1]. That sentence is the article's summary. It was not scored.

## Heritage (context only)

Amol and Baghdad are the places [S1]. Nothing further was read.

## Timing

Birth is about 839, and the History ends in 915, so the age at that end is 76 only if 915 is the first work [S1]. The Commentary may be earlier. No axis is at 3 or 4 with certainty 0.7.

## Lane B notes (labeled belief model)

The work is a history and a commentary [S1]. He does not identify God with the world [S2]. Belief, not a finding.

## Open questions

The Arabic preface, if the English departs from it. A sentence on whether the course of events has exceptions, which would move B.

## Research log

- 2026-12-12: Read Waines's Britannica article body, skipping the AI Top Questions, and the text layer of Rosenthal's English preface. The Arabic was not opened. Page images were not viewed.
- 2026-12-31: Read the sun-and-moon chapter in a web PDF of Rosenthal volume 1. He says God gave them constant movement. The Throne reports are transmitted. B stays below the bar.
- 2026-12-26: Re-read the Rosenthal preface in a web PDF of volume 1. The sun and the moon run constantly. Time is measured by their running. Neither sentence says whether events have exceptions. B stays below the bar. The chart image was not redrawn.
