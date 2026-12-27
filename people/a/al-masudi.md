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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Encyclopaedia Iranica and Encyclopedia.com. A UNKNOWN: Iranica says the surviving works contain no declaration of creed. B UNKNOWN: no sentence of his on exceptions was read in the pages opened. Would not plot. Draft, not reviewed."}

identity:
  id: al-masudi
  display_name: "Al-Masudi"
  roster:
    canonical_name: "Al-Masudi"
    rank: 429
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: history-geography
    field_bucket: history
  full_name: {value: "Abu al-Hasan Ali ibn al-Husayn al-Masudi", certainty: 0.7, cites: [{source: S2, locator: "Abd al-Hasan Ali ibn al-Husayn"}], how_known: "The Columbia Encyclopedia entry. One source. Iranica gives a longer form."}
  native_name: {value: UNKNOWN, how_known: "The Arabic printing was not opened."}
  aliases:
    - {name: "al-Mas'udi", kind: transliteration, cites: [{source: S3, locator: "Al-Mas'udi"}]}

basics:
  birth:
    date: {value: "890", certainty: 0.5, cites: [{source: S1, locator: "around 275/890"}], how_known: "Iranica says probably around 275/890. Approximate, and one source.", approx: true}
    place: {value: "Baghdad", modern_name: "Baghdad, Iraq", polity_then: "Abbasid caliphate", certainty: 1.0, cites: [{source: S1, locator: "Baghdad"}, {source: S2, locator: "Baghdad"}], how_known: "Iranica and the Columbia Encyclopedia agree."}
  death:
    date: {value: "956", certainty: 1.0, cites: [{source: S1, locator: "345/956"}, {source: S2, locator: "d. 956"}], how_known: "Iranica and the Columbia Encyclopedia agree on 956. No day was used."}
    place: {value: "Fustat, Egypt", modern_name: "Cairo, Egypt", polity_then: "Egypt", certainty: 0.5, cites: [{source: S1, locator: "Fosṭāṭ"}, {source: S3, locator: "Egypt"}], how_known: "Iranica says he lived in Fustat to his death. The longer Encyclopedia.com entry says he died in Egypt. Held at 0.5 because the two pages do not use the same place name."}
  first_lasting_contribution_year: {value: 943, certainty: 0.5, cites: [{source: S1, locator: "332/943-44"}], how_known: "Iranica says the Muruj manuscripts are based on a draft dated 332/943-44. The Columbia entry dates the epitome to AD 947. Held at 0.5.", alternatives: [{value: 947, cites: [{source: S2, locator: "AD 947"}], note: "The Columbia Encyclopedia."}]}
  era_bucket: {value: "500 to 1399", certainty: 0.5, cites: [{source: S1, locator: "943-44"}], how_known: "943 is in this bucket (P2)."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 1.0, cites: [{source: S1, locator: "Baghdad"}, {source: S2, locator: "Baghdad"}], how_known: "Iraq is Middle East and North Africa in regions.csv."}
  region_of_work: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Egypt"}], how_known: "The later years are in Egypt and Syria. Egypt is Middle East and North Africa in regions.csv."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Iranica uses he."}
  languages_of_work: {value: [Arabic], certainty: 0.7, cites: [{source: S1, locator: "Moruj"}], how_known: "The surviving books named are Arabic."}
  occupations: {value: ["historian", "geographer"], certainty: 0.7, cites: [{source: S1, locator: "geographer and historian"}], how_known: "Iranica."}

contribution:
  primary_domain: history
  era_bucket: medieval
  fields: {value: ["history", "geography"], certainty: 0.7, cites: [{source: S1, locator: "Moruj"}, {source: S1, locator: "Tanbih"}], how_known: "The Muruj and the Tanbih. The coarse band is medieval."}
  lasting_original_contributions:
    - {value: "Muruj al-dhahab wa ma'adin al-jawhar", year: 943, kind: work, lasting: "Iranica calls the surviving books indispensable sources. The Columbia entry calls the Muruj an epitome of a longer history.", certainty: 0.5, cites: [{source: S1, locator: "943-44"}], how_known: "Iranica for the draft date. The book was not opened."}
    - {value: "Kitab al-tanbih wa al-ishraf", year: 956, kind: work, lasting: "Iranica says he completed it shortly before his death.", certainty: 0.7, cites: [{source: S1, locator: "shortly before his death"}], how_known: "Iranica. The book was not opened."}
  evidence_of_impact:
    - {value: "Iranica treats the two surviving books as indispensable sources for the cultural history of Southwest Asia.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "indispensable sources"}], how_known: "Iranica."}
  major_works:
    - {value: "Muruj al-dhahab", year: 943, kind: book, certainty: 0.5, cites: [{source: S1, locator: "943-44"}], how_known: "Iranica."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Muruj and the Tanbih are lasting original work in history and geography.", certainty: 0.7, cites: [{source: S1, locator: "indispensable"}], how_known: "Iranica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Iranica reports a descent from Abd Allah ibn Mas'ud. A family practice is not described."}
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
  working_years: {value: "943-956", certainty: 0.5, cites: [{source: S1, locator: "943-44"}, {source: S1, locator: "956"}], how_known: "From the Muruj draft to the Tanbih and his death."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how inquiry stands to revelation. Iranica reports that he preferred direct observation over uncritical citation. That report was not checked against the Muruj."}
  primary_system: {value: UNKNOWN, how_known: "Iranica says the surviving works contain no declarations of creed, and reconstructs an Imami Shi'ite position from his treatment of Ali and from lost titles. That reconstruction was not used as a scored code, because the books were not opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ISLAM, reason: "Iranica's reconstruction. Not scored, because the surviving works were not opened and Iranica says they contain no declaration of creed."}
    - {code: CHRIST, reason: "Against: the pages do not place him in a Christian confession."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is. The books were not opened."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). Iranica says he proposed naturalistic explanations of demonic apparitions. That report was not checked against the Muruj, and it is not a statement about whether physical events have exceptions."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence of his ranking revelation against observation was opened in his own text."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Iranica and Encyclopedia.com report a descent from Abd Allah ibn Mas'ud.", certainty: 0.7, cites: [{source: S1, locator: "Abd-Allāh b. Masʿud"}], how_known: "Iranica. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The descent is a lineage claim. A childhood confession is not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "943-956", certainty: 0.5, cites: [{source: S1, locator: "943-44"}, {source: S1, locator: "956"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 53, certainty: 0.5, cites: [{source: S1, locator: "890"}, {source: S1, locator: "943"}], how_known: "943 minus 890. Both years are approximate or disputed."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Masʿudi"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No sentence of his on God was opened in his own text."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history and geography.", certainty: 0.7, cites: [{source: S1, locator: "historian"}], how_known: "Iranica. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Baghdad"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "creed"}], how_known: "Iranica. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "Iranica is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "Iranica says the surviving works contain no declarations of creed. The books were not opened."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 429"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Muruj draft is dated 943-44 by Iranica. The Columbia entry dates the epitome to 947."
    - "The Muruj and the Tanbih were not opened."
  open_questions:
    - "A sentence in the Muruj or the Tanbih that places God. That could score A."
    - "Whether the naturalistic remarks on apparitions are his account of events."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Michael Cooperson, Encyclopaedia Iranica"
    citation: "Cooperson, Michael. 'Masʿudi.' Encyclopaedia Iranica. Born in Baghdad, probably around 275/890. Death 345/956. Muruj draft 332/943-44. Surviving works contain no declarations of creed. https://www.iranicaonline.org/articles/masudi/"
    url: "https://www.iranicaonline.org/articles/masudi/"
    accessed: 2026-12-26
    reliability_note: "A signed encyclopedia article. Used for the life, the book dates, and the statement that no creed is declared in the surviving works."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, worldview, heritage]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "The Columbia Encyclopedia"
    citation: "The Columbia Encyclopedia, 6th ed. 'Masudi, Abd al-Hasan Ali ibn al-Husayn.' Died 956. Born Baghdad. Muruj, epitome of a history from creation to AD 947. https://www.encyclopedia.com/reference/encyclopedias-almanacs-transcripts-and-maps/masudi-abd-al-hasan-ali-ibn-al-husayn"
    url: "https://www.encyclopedia.com/reference/encyclopedias-almanacs-transcripts-and-maps/masudi-abd-al-hasan-ali-ibn-al-husayn"
    accessed: 2026-12-26
    reliability_note: "A reference entry. Used for the name, the birth place, the death year, and the 947 date."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution]
  - id: S3
    type: tertiary
    kind: encyclopedia
    author: "Judson Knight, Encyclopedia.com"
    citation: "Knight, Judson. 'Al-Mas'udi.' Science and Its Times. Born in Baghdad. Died in Egypt in about 956. Meadows of Gold. https://www.encyclopedia.com/science/encyclopedias-almanacs-transcripts-and-maps/al-masudi"
    url: "https://www.encyclopedia.com/science/encyclopedias-almanacs-transcripts-and-maps/al-masudi"
    accessed: 2026-12-26
    reliability_note: "A reference entry. Used for the death place Egypt and the alias form."
    source_quality: "reference entry"
    used_for: [identity, basics]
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

# Al-Masudi

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Al-Masudi was born in Baghdad and died in 956 [S1][S2]. The Muruj draft is dated 943-44 [S1]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Baghdad, travel, and the later years in Egypt [S1].

## Contribution and impact

The span used is 943-956. The coarse band is medieval.

## Childhood and education

The pages used do not describe the childhood.

## Adult working worldview

Iranica says the surviving works contain no declaration of creed [S1]. The books were not opened. A and B are unknown. He would not plot.

## Heritage (context only)

The reported descent is the heritage line [S1]. Context only.

## Timing

The age at the first lasting work is about 53. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history and geography [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence in the surviving books that places God.

## Research log

- 2026-12-26: Read Encyclopaedia Iranica and two Encyclopedia.com entries. The Muruj was not opened.
