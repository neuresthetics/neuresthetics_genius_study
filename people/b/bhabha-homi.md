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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Encyclopedia.com entry by Dietmar Rothermund. A UNKNOWN: the Parsi family is heritage, and no sentence of his on God was read. B 3 at 0.5 from the cascade theory (P35). Would not plot. Draft, not reviewed."}

identity:
  id: bhabha-homi
  display_name: "Homi Bhabha"
  roster:
    canonical_name: "Homi Bhabha"
    rank: 316
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: physics
    field_bucket: physics
  full_name: {value: "Homi Jehangir Bhabha", certainty: 0.7, cites: [{source: S1, locator: "Homi Jehangir Bhabha"}], how_known: "The Encyclopedia.com entry. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1909", certainty: 0.7, cites: [{source: S1, locator: "1909"}], how_known: "The entry gives 1909 and does not give the day."}
    place: {value: "Mumbai (Bombay)", modern_name: "Mumbai, India", polity_then: "British India", certainty: 0.7, cites: [{source: S1, locator: "Mumbai (Bombay)"}], how_known: "The entry. One source."}
  death:
    date: {value: "1966", certainty: 0.7, cites: [{source: S1, locator: "1966"}], how_known: "The entry says he was killed in an air crash in 1966 and does not give the day."}
    place: {value: "Mont Blanc", modern_name: "Mont Blanc, on the France-Italy border", certainty: 0.5, cites: [{source: S1, locator: "Mont Blanc, Switzerland"}], how_known: "The entry says Mont Blanc, Switzerland. Mont Blanc is on the France-Italy border. The place is held at 0.5 because the country named does not match the mountain's usual placing.", alternatives: [{value: "Mont Blanc, France", note: "The crash is often placed on the French side. The entry prints Switzerland.", cites: [{source: S1, locator: "Switzerland"}]}]}
  first_lasting_contribution_year: {value: 1937, certainty: 0.7, cites: [{source: S1, locator: "1937"}], how_known: "The entry dates the Bhabha-Heitler cascade theory to 1937."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1937"}], how_known: "1937 is in this bucket (P2)."}
  region_of_birth: {value: "South Asia", certainty: 0.7, cites: [{source: S1, locator: "Bombay"}], how_known: "India is South Asia."}
  region_of_work: {value: "South Asia", certainty: 0.5, cites: [{source: S1, locator: "Cambridge"}, {source: S1, locator: "Bangalore"}], how_known: "The cascade theory is 1937, during the Cambridge years. The later work is in India. The region is held at 0.5 because the first lasting year falls in the Cambridge period.", alternatives: [{value: "Northern Europe", note: "If the Cambridge years carry the region of work, the value is Northern Europe. The later institutes are in India.", cites: [{source: S1, locator: "Cambridge University"}]}]}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The entry uses he, in the sense of the physicist's career described."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "cascade theory"}], how_known: "The papers named were published in English."}
  occupations: {value: ["physicist", "administrator"], certainty: 0.7, cites: [{source: S1, locator: "physicist"}], how_known: "The entry."}

contribution:
  primary_domain: physics
  era_bucket: 20c_late
  fields: {value: ["cosmic rays", "particle scattering", "nuclear energy administration"], certainty: 0.7, cites: [{source: S1, locator: "1937"}, {source: S1, locator: "1955"}], how_known: "From the 1937 cascade theory to the death in 1966. Counting 1937 through 1966, more years fall in 1950-1999 than in 1900-1949, so the coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The Bhabha-Heitler cascade theory of electron showers", year: 1937, kind: theory, lasting: "The entry says he became known for this theory of cosmic-ray showers.", certainty: 0.7, cites: [{source: S1, locator: "1937"}], how_known: "The entry. He is a scientist under P30: the lasting work is a theory of physical processes."}
    - {value: "The Tata Institute of Fundamental Research, founded 1945", year: 1945, kind: institution, lasting: "The entry says the institute was established in Mumbai in 1945.", certainty: 0.7, cites: [{source: S1, locator: "1945"}], how_known: "The entry."}
  evidence_of_impact:
    - {value: "The entry says he became known for the cascade theory and for the classical theory of spinning particles.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "became known"}], how_known: "The entry."}
  major_works:
    - {value: "The cascade theory with Walter Heitler", year: 1937, kind: paper or paper series, certainty: 0.7, cites: [{source: S1, locator: "1937"}], how_known: "The entry. The paper was not opened."}
  honours:
    - {value: "Fellow of the Royal Society", year: 1940, certainty: 0.7, cites: [{source: S1, locator: "1940"}], how_known: "The entry."}
  definition_fit: {value: "clearly meets", rationale: "The cascade theory is lasting original work in physics. The entry marks the standing.", certainty: 0.7, cites: [{source: S1, locator: "cascade theory"}], how_known: "The entry."}

childhood:
  family_religion: {value: "Born into a distinguished Parsi family.", certainty: 0.7, cites: [{source: S1, locator: "Parsi family"}], how_known: "The entry. Childhood and heritage, not the adult code."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: "Born in Bombay as the son of a distinguished Parsi family.", certainty: 0.7, cites: [{source: S1, locator: "distinguished Parsi family"}], how_known: "The entry."}
  schooling:
    - {value: "Cambridge University: mechanical sciences in 1930, then physics.", stage: university, years: "to 1930 and after", certainty: 0.7, cites: [{source: S1, locator: "Cambridge University"}], how_known: "The entry."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "The entry says he read Einstein's theory of relativity at the age of fifteen.", age: 15, certainty: 0.7, cites: [{source: S1, locator: "age of fifteen"}], how_known: "The entry."}
  key_early_reading:
    - {value: "Einstein's theory of relativity, at fifteen.", certainty: 0.7, cites: [{source: S1, locator: "relativity"}], how_known: "The entry."}
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1937-1966", certainty: 0.7, cites: [{source: S1, locator: "1937"}, {source: S1, locator: "1966"}], how_known: "From the cascade theory to his death."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The entry does not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Encyclopedia.com entry. It names a Parsi family of birth and does not give a sentence of his on God."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ZORO, reason: "The Parsi family. The entry does not give an adult confession. Not scored."}
    - {code: ATHE, reason: "Not stated."}
    - {code: HINDU, reason: "Against: the entry names a Parsi family, not a Hindu confession."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Encyclopedia.com entry. It does not say where God is, or that there is no God."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "cascade theory"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the cascade theory is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the cascade theory is read as an exceptionless account of those showers, B is 4. The entry does not say that.", cites: [{source: S1, locator: "1937"}]}], rationale: "Leans LIO, from the work alone: the cascade theory accounts for electron showers from cosmic rays. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. The Parsi birth is heritage. Coder's call: B 3 at 0.5 from the work. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "A distinguished Parsi family in Bombay.", certainty: 0.7, cites: [{source: S1, locator: "Parsi family"}], how_known: "The entry. Context only."}
  religious_heritage_by_birth: {value: "Parsi", certainty: 0.7, cites: [{source: S1, locator: "Parsi family"}], how_known: "The entry. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1937-1966", certainty: 0.7, cites: [{source: S1, locator: "1937"}, {source: S1, locator: "1966"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 28, certainty: 0.7, cites: [{source: S1, locator: "1909"}, {source: S1, locator: "1937"}], how_known: "1937 minus 1909, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work. No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored B is an inference. A is unknown.", certainty: 0.7, cites: [{source: S1, locator: "the entry"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the entry"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work is a physical theory of particle showers.", certainty: 0.7, cites: [{source: S1, locator: "cascade theory"}], how_known: "The entry. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "age of fifteen"}], how_known: "The relativity reading is before 18. The cascade theory is adulthood. Held at 0.5. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the entry"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A cascade theory with the locus unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Parsi birth is heritage."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Encyclopedia.com entry names a Parsi family of birth. It does not give an adult affiliation in his own words."
  conformity_pressure:
    level: unknown
    evidence: "The entry does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation of his own to compare."

institutions:
  - {value: "Cambridge University", role: "student, then researcher", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Cambridge University"}], how_known: "The entry."}
  - {value: "Indian Institute of Science, Bangalore", role: "professor of cosmic ray research", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Bangalore"}], how_known: "The entry."}
  - {value: "Tata Institute of Fundamental Research", role: "founder, 1945", kind: "research institute", years: "from 1945", certainty: 0.7, cites: [{source: S1, locator: "1945"}], how_known: "The entry."}
collaborators:
  - {value: "Walter Heitler, coauthor of the cascade theory", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Bhabha-Heitler"}], how_known: "The entry. No roster id."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 316"}], how_known: "The study roster. The roster note records a field tie: one model listed literature, and the physics identification is the one used here."}
  controversies:
    - {value: "The entry records the exchange with Nehru on renouncing atom bombs. That is not a worldview score.", certainty: 0.7, cites: [{source: S1, locator: "atom bomb"}], how_known: "The entry."}
  data_quality_flags:
    - "Life facts rest on one Encyclopedia.com entry by Dietmar Rothermund."
    - "The birth day and the death day were not on the page."
    - "The crash place is printed as Mont Blanc, Switzerland, and is held at 0.5."
    - "The cascade paper was not opened."
  open_questions:
    - "A sentence of his on God. That could score A."
    - "Open the 1937 paper for a sentence on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Dietmar Rothermund"
    citation: "Rothermund, Dietmar. 'Bhabha, Homi.' Encyclopedia.com. Born Mumbai, 1909. Died in an air crash, 1966, Mont Blanc. Bhabha-Heitler cascade theory, 1937. Tata Institute, 1945. https://www.encyclopedia.com/international/encyclopedias-almanacs-transcripts-and-maps/bhabha-homi"
    url: "https://www.encyclopedia.com/international/encyclopedias-almanacs-transcripts-and-maps/bhabha-homi"
    accessed: 2026-12-26
    reliability_note: "A signed reference entry. One source for the life facts, so those stay at 0.7. Used for the life and the work. Not used for a worldview score."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions, collaborators]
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

# Homi Bhabha

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Homi Jehangir Bhabha was born in 1909 in Bombay and died in 1966 in an air crash at Mont Blanc [S1]. The cascade theory is 1937 [S1]. No sentence of his on God was read. A is unknown. B is 3 at 0.5 from the work. He would not plot. The chart image was not redrawn.

## Life and work

Bombay, Cambridge, Bangalore, and the Tata Institute [S1].

## Contribution and impact

The span used is 1937 to 1966. The coarse band is 20c_late.

## Childhood and education

A Parsi family in Bombay [S1]. That does not set the adult code.

## Adult working worldview

No sentence of his on God was read. A is unknown. The cascade theory supports B 3 at 0.5. He would not plot.

## Heritage (context only)

The Parsi family of birth is context only [S1].

## Timing

He was 28 in 1937 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is a physical theory [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. The 1937 paper.

## Research log

- 2026-12-26: Read the Encyclopedia.com entry by Dietmar Rothermund. The cascade paper was not opened.
