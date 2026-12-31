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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the 2000-2001 interview printed in Voprosy istorii estestvoznaniia i tekhniki and Gubarev's last interview. Neither gives a sentence of his on God. A 2014 Pravoslavie.ru interview is with a different Aleksandr Prokhorov, born 1984, and was not used. A stays unknown. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel biographical note. A UNKNOWN: no sentence of his on God was read. B 3 at 0.5 from the maser and laser work (P35). Would not plot. Draft, not reviewed."}

identity:
  id: prokhorov-aleksandr
  display_name: "Aleksandr Prokhorov"
  roster:
    canonical_name: "Aleksandr Prokhorov"
    rank: 442
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: physics
    field_bucket: physics
  full_name: {value: "Aleksandr Mikhailovich Prokhorov", certainty: 0.7, cites: [{source: S1, locator: "Aleksandr Mikhailovich Prokhorov"}], how_known: "The Nobel biographical note. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases:
    - {name: "Alexander Prochorov", kind: transliteration, cites: [{source: S1, locator: "Alexander Prochorov"}]}

basics:
  birth:
    date: {value: "1916-07-11", certainty: 0.7, cites: [{source: S1, locator: "July 11th, 1916"}], how_known: "The Nobel note. One source."}
    place: {value: "Australia", modern_name: "Australia", polity_then: "Australia", certainty: 0.7, cites: [{source: S1, locator: "Australia"}], how_known: "The Nobel note names Australia and does not name the town. One source."}
  death:
    date: {value: "2002-01-08", certainty: 0.7, cites: [{source: S1, locator: "January 8, 2002"}], how_known: "The Nobel page note. One source."}
    place: {value: UNKNOWN, how_known: "The page does not name the place of death."}
  first_lasting_contribution_year: {value: 1954, certainty: 0.5, cites: [{source: S1, locator: "molecular oscillator"}], how_known: "The Nobel note describes the molecular oscillator with Basov and does not date the first publication on the page read. The year 1954 is the year he became head of the laboratory, held at 0.5 as a bound for the lasting work."}
  era_bucket: {value: "1950 on", certainty: 0.5, cites: [{source: S1, locator: "1954"}], how_known: "1954 is in this bucket if that year is right. Held at 0.5 with the year."}
  region_of_birth: {value: "Oceania", certainty: 0.7, cites: [{source: S1, locator: "Australia"}], how_known: "Australia is Oceania."}
  region_of_work: {value: "Eastern Europe", certainty: 0.7, cites: [{source: S1, locator: "Moscow"}], how_known: "Moscow. Russia is Eastern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The Nobel note uses he."}
  languages_of_work: {value: [Russian], certainty: 0.5, cites: [{source: S1, locator: "Soviet Union"}], how_known: "Inferred. Held at 0.5."}
  occupations: {value: ["physicist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "Professor"}], how_known: "The Nobel note."}

contribution:
  primary_domain: physics
  era_bucket: 20c_late
  fields: {value: ["maser", "laser", "quantum electronics"], certainty: 0.5, cites: [{source: S1, locator: "1954"}, {source: S1, locator: "1963"}], how_known: "From the laboratory headship used as the start to the 1963 two-quantum laser. The start year is held at 0.5. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The molecular oscillator and the pumping method, with Nikolay Basov", year: 1955, kind: theory, lasting: "The Nobel note says the microwave spectroscopy work resulted in the idea of a molecular oscillator, and that in 1955 Basov and Prokhorov proposed the pumping method.", certainty: 0.7, cites: [{source: S1, locator: "pumping method"}], how_known: "The Nobel note."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physics, 1964, shared with Charles Townes and Nikolay Basov", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page."}
  major_works:
    - {value: "The molecular oscillator and the 1955 pumping method", year: 1955, kind: "paper or paper series", certainty: 0.7, cites: [{source: S1, locator: "1955"}], how_known: "The Nobel note. The papers were not opened."}
  honours:
    - {value: "Nobel Prize in Physics", year: 1964, certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page."}
  definition_fit: {value: "clearly meets", rationale: "The maser and laser work is lasting original work. The Nobel award marks the later recognition.", certainty: 0.7, cites: [{source: S1, locator: "molecular oscillator"}], how_known: "The Nobel note."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Nobel note does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: "In 1923 he went with his parents to the Soviet Union.", certainty: 0.7, cites: [{source: S1, locator: "1923"}], how_known: "The Nobel note."}
  schooling:
    - {value: "Leningrad State University, physics, 1934-1939.", stage: university, years: "1934-1939", certainty: 0.7, cites: [{source: S1, locator: "1934"}], how_known: "The Nobel note."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1954-1963", certainty: 0.5, cites: [{source: S1, locator: "1954"}, {source: S1, locator: "1963"}], how_known: "From the laboratory headship used as the start to the 1963 two-quantum laser. The start year is held at 0.5."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The Nobel note does not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Nobel biographical note. It does not give a sentence of his on God or a religion."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Not stated on the page used."}
    - {code: CHRIST, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Nobel biographical note, the 2000-2001 interview, and Gubarev's last interview. None says where God is, or that there is no God. A 2014 interview on Pravoslavie.ru is with a different man of the same name.", cites: [{source: S3, locator: "the interview"}, {source: S4, locator: "the interview"}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "pumping method"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30): the note describes microwave spectroscopy, the molecular oscillator, and the pumping method. No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the maser work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the oscillator work is read as an exceptionless account of that radiation, B is 4. The Nobel note does not say that.", cites: [{source: S1, locator: "molecular oscillator"}]}], rationale: "Leans LIO, from the work alone: the oscillator is given a pumping method and a molecular mechanism. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The maser work is one physical system. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. Coder's call: B 3 at 0.5 from the maser work. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The Nobel note does not state a heritage label."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1954-1963", certainty: 0.5, cites: [{source: S1, locator: "1954"}, {source: S1, locator: "1963"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 38, certainty: 0.5, cites: [{source: S1, locator: "1916"}, {source: S1, locator: "1954"}], how_known: "1954 minus 1916, if the year is 1954. Held at 0.5."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown. The B score is inferred from the work.", certainty: 0.7, cites: [{source: S1, locator: "the note"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the note"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work uses an open cavity that the note compares to an interferometer.", certainty: 0.7, cites: [{source: S1, locator: "open type"}], how_known: "The Nobel note. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1939"}], how_known: "The physics degree is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the note"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A maser with A unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The oscillator is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Nobel biographical note does not state an adult religious affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The Nobel note does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Leningrad State University", role: "student, 1934-1939", kind: university, years: "1934-1939", certainty: 0.7, cites: [{source: S1, locator: "Leningrad State University"}], how_known: "The Nobel note."}
  - {value: "P. N. Lebedev Physical Institute", role: "researcher, then head of the laboratory of oscillations", kind: "research institute", years: "from 1939", certainty: 0.7, cites: [{source: S1, locator: "Lebedev"}], how_known: "The Nobel note."}
collaborators:
  - {value: "Nikolay Basov, collaborator on the molecular oscillator", relation: collaborator, roster_id: basov-nikolay, certainty: 0.7, cites: [{source: S1, locator: "Basov"}], how_known: "The Nobel note. The roster id is in person_ids.csv."}
  - {value: "Charles Townes, named by the Nobel award as a co-laureate", relation: collaborator, roster_id: townes-charles, certainty: 0.5, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page. The biographical note does not name Townes. Held at 0.5."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 442"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Nobel biographical note."
    - "The birth town is not named."
    - "The first lasting year is held at 0.5."
    - "The papers were not opened."
  open_questions:
    - "A sentence of his on God. That could score A."
    - "A dated first publication of the molecular oscillator."

sources:
  - id: S1
    type: secondary
    kind: "institutional page"
    author: "Nobel Foundation"
    citation: "NobelPrize.org. 'Aleksandr M. Prokhorov.' Biographical. Born Australia, 11 July 1916. Died 8 January 2002. Molecular oscillator and pumping method. https://www.nobelprize.org/prizes/physics/1964/prokhorov/biographical/"
    url: "https://www.nobelprize.org/prizes/physics/1964/prokhorov/biographical/"
    accessed: 2026-12-26
    reliability_note: "The Nobel biographical note, with a later death line. Used for the life and the work. Not used for a worldview score on A."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions, collaborators]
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
    type: primary
    kind: other
    author: "Aleksandr M. Prokhorov"
    citation: "Prokhorov, A. M. Interview with A. B. Kozhevnikov and M. V. Mokrova. Voprosy istorii estestvoznaniia i tekhniki, 2003, no. 4. PDF copy. https://history.ubc.ca/wp-content/uploads/sites/23/2020/01/2003_Prokhorov.pdf"
    url: "https://history.ubc.ca/wp-content/uploads/sites/23/2020/01/2003_Prokhorov.pdf"
    accessed: 2026-12-31
    reliability_note: "His interview, in Russian. Searched for a sentence on God or religion. None found."
    source_quality: "unofficial web copy"
    used_for: [worldview]
  - id: S4
    type: primary
    kind: other
    author: "Aleksandr M. Prokhorov"
    citation: "Gubarev, Vladimir. Interview with Academician Aleksandr Prokhorov. 'Samoe interesnoe v zhizni - nauka!' https://www.teachmen-csu.ru/work/Laser_lec/gubarev.html"
    url: "https://www.teachmen-csu.ru/work/Laser_lec/gubarev.html"
    accessed: 2026-12-31
    reliability_note: "A printed interview. Searched for a sentence on God or religion. None found."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Aleksandr Prokhorov

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Aleksandr Mikhailovich Prokhorov was born on 11 July 1916 in Australia and died on 8 January 2002 [S1]. With Nikolay Basov he worked on the molecular oscillator and the pumping method [S1]. No sentence of his on God was read. A is unknown. B is 3 at 0.5 from the maser work. He would not plot. The chart image was not redrawn.

## Life and work

Australia, the Soviet Union, Leningrad, and the Lebedev Institute [S1].

## Contribution and impact

The span used runs from 1954 to 1963. The start year is held at 0.5. The coarse band is 20c_late.

## Childhood and education

The move to the Soviet Union in 1923, and Leningrad University [S1]. The household religion was not stated.

## Adult working worldview

No sentence of his on God was read. A is unknown. B is 3 at 0.5 from the maser work. He would not plot.

## Heritage (context only)

No heritage line was taken from the page used.

## Timing

The age at the first lasting work is held at 0.5. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work uses an open cavity [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. A dated first publication of the molecular oscillator.

## Research log

- 2026-12-31: Read the 2003 interview and Gubarev's interview. No sentence on God. A stays unknown. A 2014 interview is with a different Aleksandr Prokhorov.
- 2026-12-26: Read the Nobel biographical note. The papers were not opened.
