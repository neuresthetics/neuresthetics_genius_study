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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Checked secondary pages that call him a Confucian scholar and say the Bencao follows investigation of things. Those pages do not quote a sentence of his on God. The Bencao was not opened. A stays unknown. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article. A UNKNOWN: no sentence of his on God was read. B 3 at 0.5 from the materia medica (P35). Would not plot. Draft, not reviewed."}

identity:
  id: li-shizhen
  display_name: "Li Shizhen"
  roster:
    canonical_name: "Li Shizhen"
    rank: 344
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: medicine
    field_bucket: medicine
  full_name: {value: "Li Shizhen", certainty: 0.7, cites: [{source: S1, locator: "Li Shizhen"}], how_known: "The Britannica Kids scholars article. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English. The Chinese form was not opened."}
  aliases:
    - {name: "Li Shih-chen", kind: transliteration, cites: [{source: S1, locator: "Li Shih-chen"}]}

basics:
  birth:
    date: {value: "1518", certainty: 0.7, cites: [{source: S1, locator: "born 1518"}], how_known: "The article. One source. The day is not given."}
    place: {value: "China", modern_name: "China", polity_then: "Ming dynasty", certainty: 0.7, cites: [{source: S1, locator: "China"}], how_known: "The article names China and does not name the town. One source."}
  death:
    date: {value: "1593", certainty: 0.7, cites: [{source: S1, locator: "died 1593"}], how_known: "The article. One source."}
    place: {value: UNKNOWN, how_known: "The article does not name the place of death."}
  first_lasting_contribution_year: {value: 1578, certainty: 0.7, cites: [{source: S1, locator: "Completed in 1578"}], how_known: "The article. One source. The book was published after his death; the completion year is the one used."}
  era_bucket: {value: "1400 to 1599", certainty: 0.7, cites: [{source: S1, locator: "1578"}], how_known: "1578 is in this bucket (P2)."}
  region_of_birth: {value: "East Asia", certainty: 0.7, cites: [{source: S1, locator: "China"}], how_known: "China is East Asia."}
  region_of_work: {value: "East Asia", certainty: 0.7, cites: [{source: S1, locator: "Ming dynasty"}], how_known: "The Ming work is in China. East Asia."}
  sex_as_recorded: {value: "male", certainty: 0.5, cites: [{source: S1, locator: "Li"}], how_known: "The article does not use a pronoun. The male reading is the usual one and is held at 0.5."}
  languages_of_work: {value: [Chinese], certainty: 0.5, cites: [{source: S1, locator: "Bencao gangmu"}], how_known: "The title is Chinese. Held at 0.5 because the page does not name the language."}
  occupations: {value: ["scholar", "physician"], certainty: 0.7, cites: [{source: S1, locator: "Chinese scholar"}], how_known: "The article calls him a scholar and describes a materia medica."}

contribution:
  primary_domain: medicine
  era_bucket: early_modern
  fields: {value: ["materia medica", "pharmacology", "natural history"], certainty: 0.7, cites: [{source: S1, locator: "1578"}], how_known: "The one dated lasting work. The coarse band is early_modern."}
  lasting_original_contributions:
    - {value: "The Bencao gangmu, a materia medica of 1,892 drugs, with directions for some 11,000 prescriptions", year: 1578, kind: work, lasting: "The article calls it a highly influential materia medica, describing 1,094 herbs and 444 animal and 275 mineral substances.", certainty: 0.7, cites: [{source: S1, locator: "highly influential materia medica"}], how_known: "The article. The book was not opened."}
  evidence_of_impact:
    - {value: "The article says a revised edition in the 1600s contained more than 1,100 illustrations.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "1,100 illustrations"}], how_known: "The article."}
  major_works:
    - {value: "Bencao gangmu (Compendium of Materia Medica)", year: 1578, kind: book, certainty: 0.7, cites: [{source: S1, locator: "Bencao gangmu"}], how_known: "The article. Completed in 1578."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The materia medica is lasting original work. The article marks the later influence.", certainty: 0.7, cites: [{source: S1, locator: "highly influential"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The article does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The article does not describe the household."}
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
  working_years: {value: "1578", certainty: 0.7, cites: [{source: S1, locator: "1578"}], how_known: "The one dated lasting work."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not say how medicine stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica Kids scholars article. It does not give a sentence of his on God or a religion."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CONFUC, reason: "Not stated on the page used."}
    - {code: TAO, reason: "Not stated."}
    - {code: BUDDH, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Britannica Kids scholars article. It does not say where God is, or that there is no God."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "1,892 drugs"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30): the materia medica describes herbs, animal substances, minerals, distillation, and the uses of mercury and other drugs. No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the materia medica is B 3 at 0.5, with 4 as the alternative, never 4. The book was not opened.", alternatives: [{value: 4, note: "If the materia medica is read as an exceptionless account of those substances, B is 4. The article does not say that.", cites: [{source: S1, locator: "described 1,892 drugs"}]}], rationale: "Leans LIO, from the work alone: the drugs are described by substance and preparation. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The materia medica is one body of substances. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. Coder's call: B 3 at 0.5 from the materia medica. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The article calls him a Chinese scholar of the Ming dynasty.", certainty: 0.7, cites: [{source: S1, locator: "Chinese scholar"}], how_known: "The article. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1578", certainty: 0.7, cites: [{source: S1, locator: "1578"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 60, certainty: 0.7, cites: [{source: S1, locator: "1518"}, {source: S1, locator: "1578"}], how_known: "1578 minus 1518."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown. The B score is inferred from the work, which is not an LIO-type view (P27).", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The lasting work classifies drugs by herb, animal, and mineral.", certainty: 0.7, cites: [{source: S1, locator: "1,094 herbs"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The article does not say when the form was acquired. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A materia medica with A unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The materia medica is Lane A."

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

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 344"}], how_known: "The study roster."}
  controversies:
    - {value: "The article says the book was in part a compilation of other smaller works of the same kind.", certainty: 0.7, cites: [{source: S1, locator: "in part a compilation"}], how_known: "The article."}
  data_quality_flags:
    - "Life facts rest on one short Britannica scholars article."
    - "The birth town and the death place are not on the page."
    - "The Bencao gangmu was not opened."
  open_questions:
    - "A sentence of his on God. That could score A."
    - "A fuller life source for the birth town."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Li Shizhen.' Britannica Kids, Scholars. Born 1518, China. Died 1593. Bencao gangmu completed in 1578. https://kids.britannica.com/scholars/article/Li-Shizhen/48078"
    url: "https://kids.britannica.com/scholars/article/Li-Shizhen/48078"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. One source for the life facts, so those stay at 0.7. Used for the life and the work. Not used for a worldview score on A."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, worldview, timing, heritage, review]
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

# Li Shizhen

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Li Shizhen was born in 1518 in China and died in 1593 [S1]. He completed the Bencao gangmu in 1578 [S1]. No sentence of his on God was read. A is unknown. B is 3 at 0.5 from the materia medica. He would not plot. The chart image was not redrawn.

## Life and work

China, the Ming dynasty, and the materia medica [S1].

## Contribution and impact

The span used is the completion year 1578. The coarse band is early_modern.

## Childhood and education

The article does not describe the childhood.

## Adult working worldview

No sentence of his on God was read. A is unknown. B is 3 at 0.5 from the materia medica. He would not plot.

## Heritage (context only)

The article calls him a Chinese scholar of the Ming dynasty [S1]. Context only.

## Timing

The age at the first lasting work is 60. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work classifies drugs by substance [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. A fuller life source for the birth town.

## Research log

- 2026-12-31: Checked secondary pages on Confucian influence. No sentence of his on God was opened. The Bencao was not opened. A stays unknown.
- 2026-12-26: Read the Britannica Kids scholars article. The Bencao gangmu was not opened.
