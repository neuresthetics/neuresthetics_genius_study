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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Robert Shaplen's New Yorker article of 22 March 1958. Shaplen quotes a letter to a Swedish pastor: to know what one must believe is as impossible as squaring the circle, and what one believes one sees is individual fantasy. The letter itself was not opened. A secondary quotation does not move A off UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article. A UNKNOWN: no sentence of his on God was read. A later atheist report was not used. B UNKNOWN: dynamite and the blasting cap are devices (P33). Would not plot. Draft, not reviewed."}

identity:
  id: nobel-alfred
  display_name: "Alfred Nobel"
  roster:
    canonical_name: "Alfred Nobel"
    rank: 449
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: chemistry-invention
    field_bucket: chemistry
  full_name: {value: "Alfred Bernhard Nobel", certainty: 0.7, cites: [{source: S1, locator: "Alfred Bernhard Nobel"}], how_known: "The Britannica Kids scholars article. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1833-10-21", certainty: 0.7, cites: [{source: S1, locator: "October 21, 1833"}], how_known: "The article. One source."}
    place: {value: "Stockholm", modern_name: "Stockholm, Sweden", polity_then: "Sweden", certainty: 0.7, cites: [{source: S1, locator: "Stockholm"}], how_known: "The article. One source."}
  death:
    date: {value: "1896-12-10", certainty: 0.7, cites: [{source: S1, locator: "December 10, 1896"}], how_known: "The article. One source."}
    place: {value: "San Remo, Italy", modern_name: "San Remo, Italy", certainty: 0.7, cites: [{source: S1, locator: "San Remo"}], how_known: "The article. One source."}
  first_lasting_contribution_year: {value: 1863, certainty: 0.7, cites: [{source: S1, locator: "1863"}], how_known: "The article. One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1863"}], how_known: "1863 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Sweden"}], how_known: "Sweden is Northern Europe."}
  region_of_work: {value: "Northern Europe", certainty: 0.5, cites: [{source: S1, locator: "Sweden"}], how_known: "The factories were across Europe, and the early work was in Sweden and Russia. Held at 0.5 because the main place of work is mixed."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [Swedish, English, French, German, Russian], certainty: 0.7, cites: [{source: S1, locator: "fluent"}], how_known: "The article."}
  occupations: {value: ["chemist", "engineer", "industrialist"], certainty: 0.7, cites: [{source: S1, locator: "chemist, engineer, and industrialist"}], how_known: "The article."}

contribution:
  primary_domain: invention
  era_bucket: 19c
  fields: {value: ["dynamite", "blasting cap", "explosives"], certainty: 0.7, cites: [{source: S1, locator: "1863"}, {source: S1, locator: "1887"}], how_known: "From the 1863 detonator to ballistite in 1887. The coarse band is 19c."}
  lasting_original_contributions:
    - {value: "The blasting cap and dynamite", year: 1863, kind: invention, lasting: "The article says the blasting cap inaugurated the modern use of high explosives, and that dynamite established his fame worldwide.", certainty: 0.7, cites: [{source: S1, locator: "dynamite"}], how_known: "The article. A blasting cap and dynamite are devices (P33)."}
    - {value: "The Nobel Prizes, founded by his will of 1895", year: 1895, kind: institution, lasting: "The article says the will established what came to be the most highly regarded of international awards.", certainty: 0.7, cites: [{source: S1, locator: "Nobel Prizes"}], how_known: "The article."}
  evidence_of_impact:
    - {value: "The article says that at his death his business empire consisted of more than 90 factories.", kind: "institutional or technological lineage", certainty: 0.7, cites: [{source: S1, locator: "90 factories"}], how_known: "The article."}
  major_works:
    - {value: "Dynamite", year: 1867, kind: device, certainty: 0.7, cites: [{source: S1, locator: "1867"}], how_known: "The article."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Dynamite and the prizes are lasting original work.", certainty: 0.7, cites: [{source: S1, locator: "dynamite"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The article does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "The fourth son of Immanuel and Caroline Nobel.", certainty: 0.7, cites: [{source: S1, locator: "Immanuel and Caroline"}], how_known: "The article."}
  household_circumstances: {value: "The family left Stockholm in 1842 to join the father in St. Petersburg.", certainty: 0.7, cites: [{source: S1, locator: "1842"}], how_known: "The article."}
  schooling:
    - {value: "Private tutors in St. Petersburg. A competent chemist by age 16.", stage: tutor, certainty: 0.7, cites: [{source: S1, locator: "private tutors"}], how_known: "The article."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "He learned the fundamentals of engineering from his father.", certainty: 0.7, cites: [{source: S1, locator: "engineering from his father"}], how_known: "The article."}
  key_early_reading: []
  childhood_mentors:
    - {value: "His father, Immanuel Nobel, an inventor and engineer.", certainty: 0.7, cites: [{source: S1, locator: "his father"}], how_known: "The article."}
  languages_in_childhood: {value: [Swedish], certainty: 0.5, cites: [{source: S1, locator: "Swedish"}], how_known: "Inferred. The article says he later was fluent in Swedish and other languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1863-1895", certainty: 0.7, cites: [{source: S1, locator: "1863"}, {source: S1, locator: "1895"}], how_known: "From the detonator to the will that founded the prizes."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica Kids scholars article. It does not give a sentence of his on God. A later report that he became an atheist was seen in search and was not used: it is not his sentence on the page used."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "A later report. Not his sentence on the page used. Not scored."}
    - {code: AGNOS, reason: "A later report. Not scored."}
    - {code: CHRIST, reason: "Not stated on the page used."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Britannica Kids scholars article. It does not say where God is, or that there is no God. A later atheist report was not used."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is an inventor under P33. Dynamite and the blasting cap are devices. No statement on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A, B, and the code stay unknown. Dynamite is a device. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The article calls him a Swedish chemist.", certainty: 0.7, cites: [{source: S1, locator: "Swedish"}], how_known: "The article. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1863-1895", certainty: 0.7, cites: [{source: S1, locator: "1863"}, {source: S1, locator: "1895"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 30, certainty: 0.7, cites: [{source: S1, locator: "1833"}, {source: S1, locator: "1863"}], how_known: "1863 minus 1833."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The lasting work is a device and a prize foundation. No geometric construction of his was read.", certainty: 0.5, cites: [{source: S1, locator: "dynamite"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "age 16"}], how_known: "The chemistry training is late childhood and after. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. An inventor with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The devices are Lane A."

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

institutions:
  - {value: "The family factory in St. Petersburg", role: "worker, from 1852", kind: commercial, years: "from 1852", certainty: 0.7, cites: [{source: S1, locator: "1852"}], how_known: "The article."}
  - {value: "Bofors ironworks", role: "owner, from 1894", kind: commercial, years: "from 1894", certainty: 0.7, cites: [{source: S1, locator: "Bofors"}], how_known: "The article."}
collaborators:
  - {value: "Bertha von Suttner, whose friendship the article says inspired the peace prize", relation: influenced, certainty: 0.7, cites: [{source: S1, locator: "Bertha von Suttner"}], how_known: "The article. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 449"}], how_known: "The study roster."}
  controversies:
    - {value: "The article records patent fights with competitors who stole his processes.", certainty: 0.7, cites: [{source: S1, locator: "patent litigation"}], how_known: "The article."}
  data_quality_flags:
    - "Life facts rest on one Britannica scholars article."
    - "A later atheist report was not used."
    - "The main place of work is mixed, so the region is held at 0.5."
  open_questions:
    - "A sentence of his on God. That could score A."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "The Editors of Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Alfred Nobel.' Britannica Kids, Scholars. Born 21 October 1833, Stockholm. Died 10 December 1896, San Remo. Dynamite, 1867. https://kids.britannica.com/scholars/article/Alfred-Nobel/56007"
    url: "https://kids.britannica.com/scholars/article/Alfred-Nobel/56007"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. One source for the life facts, so those stay at 0.7. Used for the life and the work. Not used for a worldview score."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions, collaborators, heritage, review]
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

# Alfred Nobel

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alfred Bernhard Nobel was born on 21 October 1833 in Stockholm and died on 10 December 1896 in San Remo [S1]. He invented dynamite and founded the Nobel Prizes [S1]. No sentence of his on God was read. A is unknown. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Stockholm, St. Petersburg, and the explosives factories [S1].

## Contribution and impact

The span used runs from 1863 to 1895. The coarse band is 19c.

## Childhood and education

Private tutors, and engineering from his father [S1]. The household religion was not stated.

## Adult working worldview

No sentence of his on God was read. A is unknown. Dynamite is a device. B is unknown. He would not plot.

## Heritage (context only)

The article calls him a Swedish chemist [S1]. Context only.

## Timing

The age at the first lasting work is 30. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is a device [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God.

## Research log

- 2026-12-26: Read the Britannica Kids scholars article. A later atheist report was not used.
- 2026-12-31: Read the New Yorker quotation of the pastor letter. The letter itself was not opened. A stays UNKNOWN.
