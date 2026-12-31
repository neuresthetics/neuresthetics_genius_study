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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Eli Whitney Museum text of Olmsted's memoir. The deathbed words, 'I am a sinner. But God is merciful,' sit inside President Day's funeral eulogy, which Olmsted prints. That is reported speech (P42). A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article by Jeannette Mirsky. A UNKNOWN: the article does not give a sentence of his on God. A deathbed sentence in a later memoir was not used, because it was not opened as his own text in this run. B UNKNOWN: the gin is a device (P33). Would not plot. Draft, not reviewed."}

identity:
  id: whitney-eli
  display_name: "Eli Whitney"
  roster:
    canonical_name: "Eli Whitney"
    rank: 280
    F: 2
    models: [Gemini, Grok]
    band: "extended (2)"
    status: core
    field: invention
    field_bucket: invention / engineering
  full_name: {value: "Eli Whitney", certainty: 0.7, cites: [{source: S1, locator: "Eli Whitney"}], how_known: "The Britannica Kids article. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1765-12-08", certainty: 0.7, cites: [{source: S1, locator: "December 8, 1765"}], how_known: "The Britannica Kids article. One source."}
    place: {value: "Westboro, Massachusetts", modern_name: "Westborough, Massachusetts, United States", polity_then: "Province of Massachusetts Bay", certainty: 0.7, cites: [{source: S1, locator: "Westboro, Massachusetts"}], how_known: "The article. One source."}
  death:
    date: {value: "1825-01-08", certainty: 0.7, cites: [{source: S1, locator: "January 8, 1825"}], how_known: "The article. One source."}
    place: {value: "New Haven, Connecticut", modern_name: "New Haven, Connecticut, United States", certainty: 0.7, cites: [{source: S1, locator: "New Haven, Connecticut"}], how_known: "The article. One source."}
  first_lasting_contribution_year: {value: 1794, certainty: 0.7, cites: [{source: S1, locator: "1794"}], how_known: "The article says he secured a patent on the cotton gin in 1794."}
  era_bucket: {value: "1750 to 1849", certainty: 0.7, cites: [{source: S1, locator: "1794"}], how_known: "1794 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Massachusetts"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Georgia"}, {source: S1, locator: "New Haven"}], how_known: "Georgia and Connecticut. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "patent"}], how_known: "The quoted sentence on invention is English."}
  occupations: {value: ["inventor", "manufacturer"], certainty: 0.7, cites: [{source: S1, locator: "inventor"}], how_known: "The article."}

contribution:
  primary_domain: invention
  era_bucket: 18c
  fields: {value: ["cotton gin", "interchangeable parts", "arms manufacture"], certainty: 0.7, cites: [{source: S1, locator: "1794"}, {source: S1, locator: "1801"}], how_known: "From the 1794 patent to the 1801 demonstration of interchangeable musket parts. The coarse band is 18c, because both years fall before 1800 except the demonstration. Counting 1794 through 1801, more years fall in 1700-1799 than in 1800-1899, so the coarse band is 18c."}
  lasting_original_contributions:
    - {value: "The cotton gin, patented 1794", year: 1794, kind: invention, lasting: "The article says the gin made green-seed cotton a profitable cash crop throughout the South.", certainty: 0.7, cites: [{source: S1, locator: "1794"}], how_known: "The article. A gin is a device (P33)."}
    - {value: "Manufacture of muskets with interchangeable parts, demonstrated in 1801", year: 1801, kind: method, lasting: "The article says the 1801 demonstration was the inauguration of the American system of mass production.", certainty: 0.7, cites: [{source: S1, locator: "1801"}], how_known: "The article."}
  evidence_of_impact:
    - {value: "The article says the gin was a key input in the perpetuation of slavery in the United States.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "slavery"}], how_known: "The article."}
  major_works:
    - {value: "The cotton gin", year: 1794, kind: device, certainty: 0.7, cites: [{source: S1, locator: "1794"}], how_known: "The article."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The cotton gin and interchangeable parts are lasting original work. The article marks the standing.", certainty: 0.7, cites: [{source: S1, locator: "father of American technology"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The article does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father, a respected farmer who served as a justice of the peace.", role: parent, certainty: 0.7, cites: [{source: S1, locator: "justice of the peace"}], how_known: "The article. The father's name is not on the page."}
  household_circumstances: {value: "Westboro. During the Revolution he manufactured nails and later hatpins.", certainty: 0.7, cites: [{source: S1, locator: "nails"}], how_known: "The article."}
  schooling:
    - {value: "Yale College, entered May 1789, graduated fall 1792.", stage: university, years: "1789-1792", certainty: 0.7, cites: [{source: S1, locator: "Yale College"}], how_known: "The article."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "As a boy he became skilled as a mechanic in a farm workshop. The students page says this. The scholars page used here says he manufactured nails.", certainty: 0.5, cites: [{source: S1, locator: "nails"}], how_known: "The scholars article. Held at 0.5 because the workshop sentence was on the students page seen in search, and the scholars page names the nail work."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Massachusetts"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1794-1801", certainty: 0.7, cites: [{source: S1, locator: "1794"}, {source: S1, locator: "1801"}], how_known: "From the gin patent to the musket demonstration. He died in 1825. Later manufacture was not dated as a new lasting contribution on the page."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica Kids article. It does not give a sentence of his on God. The deathbed sentence in Olmsted's memoir was opened 2026-12-31. It is printed inside President Day's funeral eulogy. Reported speech is not scored (P42)."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "A later memoir reports a deathbed sentence. Not scored from that report."}
    - {code: ATHE, reason: "Not stated."}
    - {code: DEISM, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Britannica Kids article. It does not say where God is, or that there is no God. Olmsted prints Day's eulogy, which reports Whitney saying God is merciful and that acceptance is through the great Mediator. Reported speech is not scored (P42).", cites: [{source: S3, locator: "great Mediator"}]}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is an inventor under P33. The gin and the muskets are devices. No statement on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A, B, and the code stay unknown. The gin is a device. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1794-1801", certainty: 0.7, cites: [{source: S1, locator: "1794"}, {source: S1, locator: "1801"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 29, certainty: 0.7, cites: [{source: S1, locator: "1765"}, {source: S1, locator: "1794"}], how_known: "1794 minus 1765, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The gin is a machine with ordered hooks and grooves.", certainty: 0.7, cites: [{source: S1, locator: "cotton gin"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "nails"}], how_known: "The nail work is youth. The gin is adulthood. Held at 0.5. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A gin with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The gin's effect on slavery is Lane A impact. It is not a worldview score."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Britannica Kids article does not state an adult religious affiliation. It does say that in 1817 he married Henrietta Edwards, granddaughter of Jonathan Edwards."
  conformity_pressure:
    level: unknown
    evidence: "The article does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Yale College", role: "student, graduated 1792", kind: university, years: "1789-1792", certainty: 0.7, cites: [{source: S1, locator: "Yale College"}], how_known: "The article."}
collaborators:
  - {value: "Phineas Miller, partner in manufacturing the gins", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Phineas Miller"}], how_known: "The article. No roster id."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 280"}], how_known: "The study roster."}
  controversies:
    - {value: "The article says the gin helped perpetuate slavery, and that planters defeated his patent suits.", certainty: 0.7, cites: [{source: S1, locator: "slavery"}], how_known: "The article."}
  data_quality_flags:
    - "Life facts rest on one Britannica article by Jeannette Mirsky."
    - "The Olmsted memoir was seen only in a search extract and was not used for a score."
  open_questions:
    - "Open Olmsted's memoir and check whether the deathbed sentence is reported speech or a document. Reported speech cannot score A alone."
    - "A sentence of his on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Jeannette Mirsky"
    citation: "Mirsky, Jeannette. 'Eli Whitney.' Britannica Kids, Scholars. Born 8 December 1765, Westboro. Died 8 January 1825, New Haven. Cotton gin patent, 1794. Interchangeable parts demonstrated, 1801. https://kids.britannica.com/scholars/article/Eli-Whitney/76879"
    url: "https://kids.britannica.com/scholars/article/Eli-Whitney/76879"
    accessed: 2026-12-26
    reliability_note: "A signed Britannica article. One source for the life facts, so those stay at 0.7. Used for the life and the work. Not used for a worldview score."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators, religion_conformity]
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
  - id: S3
    type: secondary
    kind: "scholarly book"
    author: "Denison Olmsted"
    citation: "Olmsted, Denison. Memoir of Eli Whitney, Esq. New Haven, 1846; first published 1832. Museum text: https://www.eliwhitney.org/memoir"
    url: "https://www.eliwhitney.org/memoir"
    accessed: 2026-12-31
    reliability_note: "A museum transcription of the memoir. The deathbed words are inside Day's funeral eulogy. Reported speech. Not used to score an axis."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
---

# Eli Whitney

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Eli Whitney was born on 8 December 1765 in Westboro and died on 8 January 1825 in New Haven [S1]. The cotton gin was patented in 1794 [S1]. No sentence of his on God was read on the Britannica page. A is unknown. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Westboro, Yale, Georgia, and New Haven [S1].

## Contribution and impact

The span used is 1794 to 1801. The coarse band is 18c.

## Childhood and education

A farm household, then Yale [S1]. The household religion was not stated.

## Adult working worldview

No sentence of his on God was read on the page used. A is unknown. The gin is a device. B is unknown. He would not plot.

## Heritage (context only)

No heritage line was taken from the page used.

## Timing

He was 29 in 1794 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The gin is a machine [S1]. No circle was scored. Belief, not a finding.

## Open questions

The Olmsted memoir. A sentence on physical events.

## Research log

- 2026-12-26: Read the Britannica Kids scholars article by Jeannette Mirsky. A deathbed sentence in a search extract of Olmsted's memoir was not used.
- 2026-12-31: Opened the museum text of Olmsted. The deathbed words are inside Day's eulogy. A stays UNKNOWN.
