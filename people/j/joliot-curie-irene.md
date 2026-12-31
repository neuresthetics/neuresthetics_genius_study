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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Francis Perrin's Dictionary of Scientific Biography entry on Encyclopedia.com. He says she owed her atheism to her grandfather, a freethinker. That is his word, not a sentence of hers. A moves from unknown to below the bar. She would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel biographical note and the Nobel facts page. No sentence of hers on God was read. A stays unknown. B 3 at 0.5 from the artificial-radioactivity work. Would not plot. Draft, not reviewed."}

identity:
  id: joliot-curie-irene
  display_name: "Irène Joliot-Curie"
  roster:
    canonical_name: "Irene Joliot-Curie"
    rank: 319
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: chemistry
    field_bucket: chemistry
  full_name: {value: "Irène Joliot-Curie", certainty: 1.0, cites: [{source: S1, locator: "Irène Joliot-Curie"}, {source: S2, locator: "Irène Joliot-Curie"}], how_known: "The Nobel biographical note and the facts page. The roster spelling drops the accent."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases:
    - {name: "Irène Curie", kind: "birth name"}

basics:
  birth:
    date: {value: "1897-09-12", certainty: 1.0, cites: [{source: S1, locator: "September 12, 1897"}, {source: S2, locator: "12 September 1897"}], how_known: "The Nobel note and the facts page."}
    place: {value: "Paris, France", modern_name: "Paris, France", polity_then: "France", certainty: 1.0, cites: [{source: S1, locator: "Paris"}, {source: S2, locator: "Paris, France"}], how_known: "Two Nobel pages."}
  death:
    date: {value: "1956-03-17", certainty: 1.0, cites: [{source: S1, locator: "March 17, 1956"}, {source: S2, locator: "17 March 1956"}], how_known: "The Nobel note death line and the facts page."}
    place: {value: "Paris, France", certainty: 1.0, cites: [{source: S1, locator: "Paris"}, {source: S2, locator: "Paris, France"}], how_known: "Two Nobel pages."}
  first_lasting_contribution_year: {value: 1934, certainty: 1.0, cites: [{source: S1, locator: "1934"}, {source: S2, locator: "1934"}], how_known: "Both Nobel pages date the artificial-radioactivity work to 1934."}
  era_bucket: {value: "1850 to 1949", certainty: 1.0, cites: [{source: S1, locator: "1934"}], how_known: "1934 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "Paris"}, {source: S2, locator: "France"}], how_known: "France is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S2, locator: "Institut du Radium, Paris"}], how_known: "Paris. France is Western Europe."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S2, locator: "her mother"}], how_known: "The facts page uses her."}
  languages_of_work: {value: [French], certainty: 0.7, cites: [{source: S1, locator: "Production artificielle"}], how_known: "The joint paper named is in French."}
  occupations: {value: ["chemist", "physicist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "Professor in the Faculty of Science"}], how_known: "The Nobel note."}

contribution:
  primary_domain: chemistry
  era_bucket: 20c_early
  fields: {value: ["radiochemistry", "nuclear physics"], certainty: 0.7, cites: [{source: S1, locator: "artificial radioactivity"}, {source: S2, locator: "radioactive isotope of phosphorus"}], how_known: "The Nobel pages. The dated window used is 1934 to 1938. The coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "Artificial radioactivity, with Frédéric Joliot", year: 1934, kind: discovery, lasting: "The facts page says that, for the first time, a radioactive element had been created artificially.", certainty: 1.0, cites: [{source: S1, locator: "1934"}, {source: S2, locator: "1934"}], how_known: "Two Nobel pages."}
    - {value: "The action of neutrons on the heavy elements", year: 1938, kind: discovery, lasting: "The Nobel note says this research was an important step in the discovery of uranium fission.", certainty: 0.7, cites: [{source: S1, locator: "1938"}], how_known: "The Nobel note. This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "Nobel Prize in Chemistry, 1935", kind: "honours in lifetime", certainty: 1.0, cites: [{source: S1, locator: "Nobel Prize"}, {source: S2, locator: "Nobel Prize in Chemistry 1935"}], how_known: "Two Nobel pages."}
  major_works:
    - {value: "Production artificielle d'éléments radioactifs", year: 1934, kind: "paper or paper series", certainty: 0.7, cites: [{source: S1, locator: "1934"}], how_known: "The Nobel note."}
  honours:
    - {value: "Nobel Prize in Chemistry", year: 1935, certainty: 1.0, cites: [{source: S1, locator: "1935"}, {source: S2, locator: "1935"}], how_known: "Two Nobel pages."}
  definition_fit: {value: "clearly meets", rationale: "Artificial radioactivity is lasting original work. The Nobel award marks the recognition.", certainty: 0.7, cites: [{source: S2, locator: "synthesis of new radioactive elements"}], how_known: "The Nobel facts page."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Nobel pages do not state the family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated on the Nobel pages."}
  parents_and_household:
    - {value: "Daughter of Pierre and Marie Curie.", certainty: 1.0, cites: [{source: S1, locator: "Pierre and Marie Curie"}, {source: S2, locator: "Pierre and Marie Curie"}], how_known: "Two Nobel pages."}
  household_circumstances: {value: UNKNOWN, how_known: "The Nobel pages do not describe the household."}
  schooling:
    - {value: "Faculty of Science in Paris. Doctor of Science, 1925, thesis on the alpha rays of polonium.", stage: university, years: "to 1925", certainty: 0.7, cites: [{source: S1, locator: "1925"}], how_known: "The Nobel note."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "Nurse radiographer during the First World War.", certainty: 0.7, cites: [{source: S1, locator: "nurse radiographer"}], how_known: "The Nobel note. This is adolescence and early adulthood."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1934-1938", certainty: 0.7, cites: [{source: S1, locator: "1934"}, {source: S1, locator: "1938"}], how_known: "From artificial radioactivity to the neutron work on heavy elements."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The Nobel pages do not state a science-and-religion relation in her voice."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Perrin says she owed her atheism to her grandfather. That is the biographer's word. No sentence of hers was read that says there is no God. ATHE is the candidate and is not coded from this page alone."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Perrin says she owed her atheism to her grandfather. No sentence of hers was read. Not coded."}
    - {code: CHRIST, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "Perrin says she owed her atheism to her grandfather, a convinced freethinker, and that it was later expressed as anticlericalism. That is his report. No sentence of hers was read that says where God is, or that there is no God.", note: "The biographer's word is the evidence, and it is not her sentence."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, support: corroborated, cites: [{source: S1, locator: "synthesis of new radioactive elements"}, {source: S2, locator: "created artificially"}], how_known: "Scored on the account of nature (P6). She is a scientist (P30): artificial radioactivity is a result about a natural process. No sentence of hers was read that says the order of nature has no exceptions. P35: the work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the radioactivity work is read as an exceptionless account, B is 4. The Nobel pages do not say that.", cites: [{source: S2, locator: "1934"}]}], rationale: "Leans LIO, from the work alone: artificial production of a radioactive element is a result about nuclear change. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "The pages read do not rank revelation against observation."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). She does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "She would not plot."}
  statements:
    - text: "It was to her grandfather, a convinced freethinker, that Irène owed her atheism, later politically expressed as anticlericalism."
      cites: [{source: S4, locator: "owed her atheism"}]
      context: "Francis Perrin, Complete Dictionary of Scientific Biography, hosted by Encyclopedia.com. He is describing her, not quoting her."
      axes: [A_locus]
      kind: "reported speech"
      verified_against: "secondary quotation"
      verified_on: 2026-12-31
      note: "A biographer's report. It cannot score A on its own."
  changes_over_life: []
  coder_notes: "Coder's call: A moves from unknown to below the bar. Perrin's atheism line is not her sentence. B is 3 at 0.5 from the radioactivity work. She would not plot."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born in Paris, daughter of Pierre and Marie Curie.", certainty: 1.0, cites: [{source: S1, locator: "Paris"}, {source: S2, locator: "Paris"}], how_known: "Two Nobel pages. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The Nobel pages do not state it."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated on the Nobel pages."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1934-1938", certainty: 0.7, cites: [{source: S1, locator: "1934"}, {source: S1, locator: "1938"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 37, certainty: 1.0, cites: [{source: S1, locator: "1897"}, {source: S1, locator: "1934"}], how_known: "1934 minus 1897 (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work. A is unknown."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No statement was scored at 3 or 4.", certainty: 0.7, cites: [{source: S1, locator: "radioactivity"}], how_known: "The Nobel pages."}
  worldview_during_major_work: {value: "The Nobel pages give the work and do not state a worldview.", certainty: 0.7, cites: [{source: S1, locator: "1934"}], how_known: "The pages read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The discovery is experimental radiochemistry, not a formal system.", certainty: 0.5, cites: [{source: S2, locator: "cloud chamber"}], how_known: "The facts page. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "Radium Institute"}], how_known: "Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence on God was read.", certainty: 0.5, cites: [{source: S1, locator: "Paris"}], how_known: "Lane B only."}
  reading: "Lane B, as belief, not a finding. A radioactivity discovery, with no scored locus, is not the mid-basin shape."
  notes: "The Nobel pages are Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Nobel pages do not state an adult religious affiliation. No sentence of hers on religion was read."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in her setting."
  practice_gap:
    gap: unknown
    evidence: "No adult stated affiliation was settled, so there is nothing to compare."

institutions:
  - {value: "Institut du Radium, Paris", role: "researcher, later director", years: "director from 1946", kind: "research institute", certainty: 1.0, cites: [{source: S1, locator: "Radium Institute"}, {source: S2, locator: "Institut du Radium"}], how_known: "The Nobel note and the facts page."}
collaborators:
  - {value: "Frédéric Joliot", relation: collaborator, note: "artificial radioactivity, 1934; husband from 1926", certainty: 1.0, cites: [{source: S1, locator: "Frédéric Joliot"}, {source: S2, locator: "Frédéric Joliot"}], how_known: "Two Nobel pages. Joliot is not checked here against the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 319"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The roster spelling is Irene Joliot-Curie. The Nobel pages use Irène."
    - "A Musée Curie blog was read for the upbringing. It was not used as her confession."
  open_questions:
    - "A sentence of hers that denies God, or that places God. Perrin's report does not score A."
    - "A sentence of hers on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: "institutional page"
    author: "NobelPrize.org"
    citation: "Irène Joliot-Curie – Biographical. NobelPrize.org. Born 12 September 1897, Paris. Artificial radioactivity, 1934. Nobel Prize in Chemistry 1935. Died 17 March 1956. https://www.nobelprize.org/prizes/chemistry/1935/joliot-curie/biographical/"
    url: "https://www.nobelprize.org/prizes/chemistry/1935/joliot-curie/biographical/"
    accessed: 2026-12-26
    reliability_note: "The Nobel biographical note, plus the later death line."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: tertiary
    kind: "institutional page"
    author: "NobelPrize.org"
    citation: "Irène Joliot-Curie – Facts. NobelPrize.org. Born 12 September 1897, Paris. Died 17 March 1956, Paris. In 1934 a radioactive element was created artificially. https://www.nobelprize.org/prizes/chemistry/1935/joliot-curie/facts/"
    url: "https://www.nobelprize.org/prizes/chemistry/1935/joliot-curie/facts/"
    accessed: 2026-12-26
    reliability_note: "The Nobel facts page."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing, institutions, collaborators]
  - id: S4
    type: secondary
    kind: encyclopedia
    author: "Francis Perrin"
    citation: "Perrin, Francis. 'Joliot-Curie, Irène.' Complete Dictionary of Scientific Biography. Encyclopedia.com. 'It was to her grandfather, a convinced freethinker, that Irène owed her atheism, later politically expressed as anticlericalism.' https://www.encyclopedia.com/people/history/middle-eastern-history-biographies/irene-joliot-curie"
    url: "https://www.encyclopedia.com/people/history/middle-eastern-history-biographies/irene-joliot-curie"
    accessed: 2026-12-31
    reliability_note: "A signed dictionary entry. The atheism line is Perrin's report. Not used to score A."
    source_quality: "reference entry"
    used_for: [worldview]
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

# Irène Joliot-Curie

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Irène Joliot-Curie was born on 12 September 1897 in Paris and died there on 17 March 1956 [S1] [S2]. With Frédéric Joliot she produced artificial radioactivity [S1] [S2]. Perrin says she owed her atheism to her grandfather [S4]. That is not her sentence. A stays below the bar. B is 3 at 0.5 from the work. She would not plot. The chart image was not redrawn.

## Life and work

Paris, the Radium Institute, and the Nobel Prize of 1935 [S1] [S2].

## Contribution and impact

The span used is 1934 to 1938. The coarse band is 20c_early.

## Childhood and education

Daughter of Pierre and Marie Curie [S1]. Doctor of Science in 1925 [S1].

## Adult working worldview

Perrin reports atheism [S4]. No sentence of hers was read. A stays below the bar. B is 3 at 0.5. She would not plot.

## Heritage (context only)

The Nobel pages do not state a religious heritage.

## Timing

She was 37 in 1934 [S1].

## Lane B notes (labeled belief model)

The discovery is experimental [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of hers on God.

## Research log

- 2026-12-31: Read Perrin's Dictionary of Scientific Biography entry on Encyclopedia.com. The atheism line is his report. A moves to below the bar.
- 2026-12-26: Read the Nobel biographical note and the facts page. A Musée Curie blog was read and not used as her confession. A stays unknown. B is 3 at 0.5. The chart image was not redrawn.
