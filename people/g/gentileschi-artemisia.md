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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the National Gallery translation of her 1620 letters to Francesco Maria Maringhi. On 11 April she says God has taken her son away. On 26 June she says she awaits Maringhi as one awaits God's grace. Those sentences name God. They do not say where God is. A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the National Gallery and the Getty. A UNKNOWN: no sentence of hers on God was read. B UNKNOWN: the listed work is painting. Would not plot. Draft, not reviewed."}

identity:
  id: gentileschi-artemisia
  display_name: "Artemisia Gentileschi"
  roster:
    canonical_name: "Artemisia Gentileschi"
    rank: 481
    F: 1
    models: [Grok]
    band: "single-source (1)"
    status: core
    field: art
    field_bucket: arts
  full_name: {value: "Artemisia Gentileschi", certainty: 1.0, cites: [{source: S1, locator: "Artemisia Gentileschi"}, {source: S2, locator: "Artemisia Gentileschi"}], how_known: "The National Gallery and the Getty agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1593", certainty: 1.0, cites: [{source: S1, locator: "1593"}, {source: S2, locator: "1593"}], how_known: "The National Gallery and the Getty agree on the year. No day was used."}
    place: {value: "Rome", modern_name: "Rome, Italy", polity_then: "Papal States", certainty: 1.0, cites: [{source: S1, locator: "Rome"}, {source: S2, locator: "Rome"}], how_known: "The National Gallery and the Getty agree."}
  death:
    date: {value: "1654", certainty: 0.5, cites: [{source: S1, locator: "1654 or later"}, {source: S2, locator: "1654"}], how_known: "The National Gallery says 1654 or later, and that a document records her living in Naples in August 1654. The Getty says she probably died in 1656. The year 1654 is the last recorded year, held at 0.5.", approx: true, alternatives: [{value: "1656", cites: [{source: S2, locator: "1656"}], note: "The Getty, as a probable plague death."}]}
    place: {value: "Naples", modern_name: "Naples, Italy", certainty: 0.5, cites: [{source: S1, locator: "Naples"}, {source: S2, locator: "Naples"}], how_known: "Both pages place her last years in Naples. The place of death is not named as a death record. Held at 0.5."}
  first_lasting_contribution_year: {value: 1610, certainty: 1.0, cites: [{source: S1, locator: "1610"}, {source: S2, locator: "1610"}], how_known: "Susanna and the Elders, signed and dated 1610. The National Gallery and the Getty."}
  era_bucket: {value: "1600 to 1749", certainty: 1.0, cites: [{source: S1, locator: "1610"}, {source: S2, locator: "1610"}], how_known: "1610 is in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 1.0, cites: [{source: S1, locator: "Rome"}, {source: S2, locator: "Rome"}], how_known: "Italy is Southern Europe in regions.csv."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Naples"}], how_known: "The long later work is in Naples. Italy is Southern Europe."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S1, locator: "female painter"}], how_known: "The National Gallery."}
  languages_of_work: {value: [Italian], certainty: 0.5, cites: [{source: S2, locator: "letters"}], how_known: "The Getty quotes her letters in English translation. The working language is not named. Held at 0.5."}
  occupations: {value: ["painter"], certainty: 0.7, cites: [{source: S1, locator: "painter"}], how_known: "The National Gallery."}

contribution:
  primary_domain: visual_arts
  era_bucket: early_modern
  fields: {value: ["Baroque painting", "history painting"], certainty: 0.7, cites: [{source: S1, locator: "1610"}, {source: S2, locator: "1630"}], how_known: "From Susanna and the Elders to the Naples studio. The dated window runs from 1610 into the 1650s. Most of those years are before 1700, so the coarse band is early_modern."}
  lasting_original_contributions:
    - {value: "Susanna and the Elders", year: 1610, kind: work, lasting: "The National Gallery calls it her earliest signed and dated painting.", certainty: 1.0, cites: [{source: S1, locator: "1610"}, {source: S2, locator: "1610"}], how_known: "The National Gallery and the Getty."}
    - {value: "The Naples studio, including the Annunciation of 1630", year: 1630, kind: work, lasting: "The Getty calls the Annunciation her first public commission.", certainty: 0.7, cites: [{source: S2, locator: "1630"}], how_known: "The Getty. The painting was not seen."}
  evidence_of_impact:
    - {value: "Member of the Accademia del Disegno, 1616. The Getty calls her the first woman to join.", kind: other, certainty: 1.0, cites: [{source: S1, locator: "1616"}, {source: S2, locator: "1616"}], how_known: "The National Gallery and the Getty."}
  major_works:
    - {value: "Susanna and the Elders", year: 1610, kind: artwork, certainty: 1.0, cites: [{source: S1, locator: "1610"}, {source: S2, locator: "1610"}], how_known: "The National Gallery and the Getty."}
  honours:
    - {value: "Member of the Accademia del Disegno, 1616.", certainty: 1.0, cites: [{source: S1, locator: "1616"}, {source: S2, locator: "1616"}], how_known: "The National Gallery and the Getty."}
  definition_fit: {value: "clearly meets", rationale: "Susanna and the Elders and the later paintings are lasting original work.", certainty: 0.7, cites: [{source: S1, locator: "most celebrated female painter"}], how_known: "The National Gallery."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father Orazio Gentileschi, a painter.", role: father, certainty: 1.0, cites: [{source: S1, locator: "Orazio Gentileschi"}, {source: S2, locator: "Orazio Gentileschi"}], how_known: "The National Gallery and the Getty."}
    - {value: "Mother Prudenzia di Montone, who died in 1605.", role: mother, certainty: 0.7, cites: [{source: S2, locator: "Prudenzia di Montone"}], how_known: "The Getty."}
  household_circumstances: {value: "She trained in her father's workshop. After her mother's death she looked after three younger siblings.", certainty: 0.7, cites: [{source: S2, locator: "three younger siblings"}], how_known: "The Getty."}
  schooling:
    - {value: "Training in her father's workshop.", stage: apprenticeship, certainty: 1.0, cites: [{source: S1, locator: "under whom she trained"}, {source: S2, locator: "father's workshop"}], how_known: "The National Gallery and the Getty."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "Orazio Gentileschi.", certainty: 1.0, cites: [{source: S1, locator: "Orazio"}, {source: S2, locator: "Orazio"}], how_known: "The National Gallery and the Getty."}
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events:
    - {value: "The National Gallery records a rape by Agostino Tassi in 1611 and a trial in 1612.", year: "1611", certainty: 0.7, cites: [{source: S1, locator: "1611"}], how_known: "The National Gallery."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1610-1630", certainty: 0.7, cites: [{source: S1, locator: "1610"}, {source: S2, locator: "1630"}], how_known: "From Susanna and the Elders to the Naples Annunciation. Later paintings are named without a closing year that both pages share."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of hers on how painting stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of hers that places or denies God was opened. The letters quoted by the Getty are about her work and her debts."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated in a sentence of hers that was opened. Religious subjects are the commissions, not a confession."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of hers that says where God is, or that there is no God. The letters quoted do not place God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are paintings. She is not a scientist under P30. No sentence of hers on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "She would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. She would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The Getty says her father was a Tuscan painter.", certainty: 0.7, cites: [{source: S2, locator: "Tuscan"}], how_known: "The Getty. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1610-1630", certainty: 0.7, cites: [{source: S1, locator: "1610"}, {source: S2, locator: "1630"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 17, certainty: 0.7, cites: [{source: S1, locator: "1593"}, {source: S1, locator: "1610"}], how_known: "1610 minus 1593. The Getty also says she was 17."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Gentileschi"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of hers on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The listed work is painting. No sentence of hers was read that treats nature as a geometric order.", certainty: 0.5, cites: [{source: S1, locator: "painter"}], how_known: "The National Gallery. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Gentileschi"}], how_known: "The pages read. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of hers was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S2, locator: "Gentileschi"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A painter with A and B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The paintings are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation in her own words."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in her setting."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Accademia del Disegno", role: "member", kind: "academy or learned society", certainty: 1.0, cites: [{source: S1, locator: "Academy"}, {source: S2, locator: "Accademia del Disegno"}], how_known: "The National Gallery and the Getty."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 481"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The death year is 1654 or later, or probably 1656."
  open_questions:
    - "A sentence of hers that places or denies God. That could score A."
    - "The death year."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "National Gallery, London"
    citation: "National Gallery. Artemisia Gentileschi, 1593-1654 or later. Born in Rome. Susanna and the Elders, 1610. Academy of the Arts of Drawing, 1616. Naples studio. Living in Naples in August 1654. https://www.nationalgallery.org.uk/artists/artemisia-gentileschi"
    url: "https://www.nationalgallery.org.uk/artists/artemisia-gentileschi"
    accessed: 2026-12-26
    reliability_note: "The museum artist page. Used for the dates, the painting, and the academy."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: secondary
    kind: institutional page
    author: "Davide Gasparotto, Getty"
    citation: "Gasparotto, Davide. Artemisia Gentileschi: the Woman, the Artist. Getty, 1 September 2021. Born in Rome in 1593. Parents Prudenzia di Montone and Orazio Gentileschi. Susanna and the Elders, 1610. Accademia del Disegno, 1616. Naples from 1630. Last recorded in 1654; probably died in 1656. https://www.getty.edu/news/artemisia-gentileschi-the-woman-the-artist/"
    url: "https://www.getty.edu/news/artemisia-gentileschi-the-woman-the-artist/"
    accessed: 2026-12-26
    reliability_note: "A Getty essay. Used for the parents, the academy, Naples, and the death. The letter quotations were not used to score A."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, heritage]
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

# Artemisia Gentileschi

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Artemisia Gentileschi was born in Rome in 1593 [S1][S2]. Susanna and the Elders is dated 1610 [S1][S2]. She was still recorded in Naples in 1654 [S1]. A and B are unknown. She would not plot. The chart image was not redrawn.

## Life and work

Rome, Florence, and Naples [S1][S2].

## Contribution and impact

The span used is 1610-1630.

## Childhood and education

Training in her father's workshop [S1][S2].

## Adult working worldview

No sentence of hers on God was opened. A and B are unknown. She would not plot.

## Heritage (context only)

The father was a Tuscan painter [S2].

## Timing

The age at the first lasting work is 17. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The listed work is painting [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. The death year.

## Research log

- 2026-12-26: Read the National Gallery artist page and the Getty essay.
- 2026-12-31: Read the Maringhi letters. God is named. No locus. A stays UNKNOWN.
