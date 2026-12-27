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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the National Gallery of Art and the Vatican Museums note. A UNKNOWN: no sentence of his on God was read. Catholic last rites are a documented act, not a locus. B UNKNOWN: the listed work is painting. Would not plot. Draft, not reviewed."}

identity:
  id: greco-el
  display_name: "El Greco"
  roster:
    canonical_name: "El Greco"
    rank: 634
    F: 1
    models: [Gemini]
    band: "single-source (1)"
    status: core
    field: art-painting
    field_bucket: arts
  full_name: {value: "Domenikos Theotokopoulos", certainty: 1.0, cites: [{source: S1, locator: "Domenikos Theotokopoulos"}, {source: S2, locator: "Dominikos Theotokopoulos"}], how_known: "The National Gallery of Art and the Vatican Museums note agree, with a small spelling difference."}
  native_name: {value: UNKNOWN, how_known: "The Greek printing was not opened."}
  aliases:
    - {name: "El Greco", kind: "pen or art name", cites: [{source: S1, locator: "El Greco"}, {source: S2, locator: "El Greco"}]}

basics:
  birth:
    date: {value: "1541", certainty: 1.0, cites: [{source: S1, locator: "1541"}, {source: S2, locator: "1541"}], how_known: "The National Gallery of Art and the Vatican note agree on the year. No day was used."}
    place: {value: "Candia, Crete", modern_name: "Heraklion, Crete, Greece", polity_then: "Republic of Venice", certainty: 1.0, cites: [{source: S1, locator: "Candia"}, {source: S2, locator: "Candia"}], how_known: "The National Gallery of Art and the Vatican note agree."}
  death:
    date: {value: "1614", certainty: 1.0, cites: [{source: S1, locator: "1614"}, {source: S2, locator: "1614"}], how_known: "The National Gallery of Art and the Vatican note agree on the year. The Vatican note also gives 7 April. The day was not used as the scored date, because the fetched note's year labels are out of order."}
    place: {value: "Toledo", modern_name: "Toledo, Spain", polity_then: "Spain", certainty: 0.7, cites: [{source: S2, locator: "Toledo"}], how_known: "The Vatican note. One source. The National Gallery of Art gives the year and does not name the place."}
  first_lasting_contribution_year: {value: 1579, certainty: 0.7, cites: [{source: S1, locator: "1579"}], how_known: "By September 1579 he had completed nine paintings for Santo Domingo el Antiguo. The National Gallery of Art. One source. The Vatican note dates The Burial of the Count of Orgaz to 1586-1588."}
  era_bucket: {value: "1400 to 1599", certainty: 0.7, cites: [{source: S1, locator: "1579"}], how_known: "1579 is in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 1.0, cites: [{source: S1, locator: "Crete"}, {source: S2, locator: "Crete"}], how_known: "Greece is Southern Europe in regions.csv. Crete was then under Venice."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Toledo"}], how_known: "The long later work is in Toledo. Spain is Southern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The National Gallery of Art uses he."}
  languages_of_work: {value: UNKNOWN, how_known: "The pages do not name the language of his surviving papers."}
  occupations: {value: ["painter"], certainty: 0.7, cites: [{source: S1, locator: "painter"}], how_known: "The National Gallery of Art."}

contribution:
  primary_domain: visual_arts
  era_bucket: early_modern
  fields: {value: ["religious painting", "portraiture"], certainty: 0.7, cites: [{source: S1, locator: "1579"}, {source: S2, locator: "1586-1588"}], how_known: "From the Santo Domingo paintings to The Burial of the Count of Orgaz. The window sits in early_modern."}
  lasting_original_contributions:
    - {value: "The Santo Domingo el Antiguo paintings in Toledo", year: 1579, kind: work, lasting: "The National Gallery of Art says these works established his reputation in Toledo.", certainty: 0.7, cites: [{source: S1, locator: "1579"}], how_known: "The National Gallery of Art."}
    - {value: "The Burial of the Count of Orgaz", year: 1586, kind: work, lasting: "The Vatican note calls it one of his most grandiose masterpieces and dates it 1586-1588.", certainty: 0.7, cites: [{source: S2, locator: "1586-1588"}], how_known: "The Vatican note. The start year of the range is used (P12)."}
  evidence_of_impact:
    - {value: "Altarpiece commissions in Toledo, including Santo Domingo el Antiguo and the Hospital of Saint John the Baptist.", kind: other, certainty: 0.7, cites: [{source: S1, locator: "Santo Domingo"}], how_known: "The National Gallery of Art."}
  major_works:
    - {value: "The Burial of the Count of Orgaz", year: 1586, kind: artwork, certainty: 0.7, cites: [{source: S2, locator: "Burial of the Count of Orgaz"}], how_known: "The Vatican note."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Toledo altarpieces and The Burial of the Count of Orgaz are lasting original work.", certainty: 0.7, cites: [{source: S1, locator: "most gifted artist in Toledo"}], how_known: "The National Gallery of Art."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father Georgios, a merchant and tax collector for Venice, who died in 1556.", role: father, certainty: 0.7, cites: [{source: S2, locator: "Georgios"}], how_known: "The Vatican note."}
  household_circumstances: {value: UNKNOWN, how_known: "The Vatican note names the father and a brother. It does not describe the household further."}
  schooling:
    - {value: "Training as an icon painter in Crete. He was recorded as a master painter in 1566.", stage: apprenticeship, years: "to 1566", certainty: 0.7, cites: [{source: S1, locator: "1566"}], how_known: "The National Gallery of Art."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1579-1586", certainty: 0.7, cites: [{source: S1, locator: "1579"}, {source: S2, locator: "1586"}], how_known: "From the Santo Domingo paintings to The Burial of the Count of Orgaz."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how painting stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened. The Vatican note says he received the sacraments according to the Catholic rite. That is a last act, not a scored confession."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated in a sentence of his that was opened. Catholic last rites are not a scored confession."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God. Religious paintings are commissions, not a locus."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are paintings. He is not a scientist under P30. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Greek, of Crete.", certainty: 0.7, cites: [{source: S1, locator: "Greek"}], how_known: "The National Gallery of Art. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1579-1586", certainty: 0.7, cites: [{source: S1, locator: "1579"}, {source: S2, locator: "1586"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 38, certainty: 0.7, cites: [{source: S1, locator: "1541"}, {source: S1, locator: "1579"}], how_known: "1579 minus 1541. The birth day is not in the file."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Greco"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The listed work is painting. No sentence of his was read that treats nature as a geometric order.", certainty: 0.5, cites: [{source: S1, locator: "painter"}], how_known: "The National Gallery of Art. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Greco"}], how_known: "The pages read. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Greco"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A painter with A and B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The paintings are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation in his own words. Catholic last rites are recorded and were not used as a stated affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Accademia di San Luca", role: "member", kind: "academy or learned society", certainty: 0.7, cites: [{source: S1, locator: "Academy of Saint Luke"}], how_known: "The National Gallery of Art."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 634"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Vatican note's year labels arrived out of order in the fetch. The day of death was not scored."
  open_questions:
    - "A sentence of his that places God. That could score A."
    - "The will, if it contains a confession."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "National Gallery of Art"
    citation: "National Gallery of Art. El Greco, Domenikos Theotokopoulos, Greek, 1541-1614. Born in Candia. Master painter in 1566. Venice 1568-1570. Rome. Academy of Saint Luke, 1572. Toledo by July 1577. Nine paintings for Santo Domingo by September 1579. Death in 1614. https://www.nga.gov/artists/1356-el-greco"
    url: "https://www.nga.gov/artists/1356-el-greco"
    accessed: 2026-12-26
    reliability_note: "The museum artist page, citing Brown and Mann 1990. Used for the life and the Toledo paintings."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, institutions, heritage]
  - id: S2
    type: secondary
    kind: institutional page
    author: "Vatican Museums"
    citation: "Vatican Museums. Domenikos Theotokopoulos known as El Greco, 1541-1614. Born in Candia. Father Georgios, died 1556. The Burial of the Count of Orgaz, 1586-1588. Died in Toledo, receiving the sacraments according to the Catholic rite. The fetched note's year labels are out of order. https://www.museivaticani.va/content/dam/museivaticani/pdf/eventi_novita/iniziative/mostre/2026/43_el_greco_biografia_en.pdf"
    url: "https://www.museivaticani.va/content/dam/museivaticani/pdf/eventi_novita/iniziative/mostre/2026/43_el_greco_biografia_en.pdf"
    accessed: 2026-12-26
    reliability_note: "A museum biographical note. Used for the birth place, the father, Orgaz, and the place of death. The Catholic last rites were not used to score A."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood]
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

# El Greco

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Domenikos Theotokopoulos, called El Greco, was born in Candia in 1541 and died in 1614 [S1][S2]. The Santo Domingo paintings were complete by 1579 [S1]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Crete, Venice, Rome, and Toledo [S1][S2].

## Contribution and impact

The span used is 1579-1586.

## Childhood and education

Icon training in Crete [S1].

## Adult working worldview

No sentence of his on God was opened. Catholic last rites were not scored as a locus. A and B are unknown. He would not plot.

## Heritage (context only)

Greek, of Crete [S1].

## Timing

The age at the first lasting work is 38. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The listed work is painting [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places God. The will.

## Research log

- 2026-12-26: Read the National Gallery of Art page and the Vatican Museums biographical note. The Prado page refused the fetch.
