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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the Nobel autobiographical note. It still has no sentence on God. A 21 January 2005 email to Gennady Gorelik says thank God he is not a historian of physics, and that people are trying to make a god out of Einstein. Those are an idiom and a complaint about fame. They do not place or deny God. A stays unknown. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel autobiographical note. A UNKNOWN: no sentence of his on God was read. B 3 at 0.5 from the vortex lattice (P35). Would not plot. Draft, not reviewed."}

identity:
  id: abrikosov-alexei
  display_name: "Alexei Abrikosov"
  roster:
    canonical_name: "Alexei Abrikosov"
    rank: 446
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: physics
    field_bucket: physics
  full_name: {value: "Alexei Abrikosov", certainty: 0.7, cites: [{source: S1, locator: "Alexei Abrikosov"}], how_known: "The Nobel autobiographical note. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1928-06-25", certainty: 0.7, cites: [{source: S1, locator: "June 25"}], how_known: "The Nobel note. One source."}
    place: {value: "Moscow", modern_name: "Moscow, Russia", polity_then: "USSR", certainty: 0.7, cites: [{source: S1, locator: "Moscow"}], how_known: "The Nobel note. One source."}
  death:
    date: {value: "2017-03-29", certainty: 0.7, cites: [{source: S1, locator: "29 March 2017"}], how_known: "The Nobel page note. One source."}
    place: {value: UNKNOWN, how_known: "The page does not name the place of death."}
  first_lasting_contribution_year: {value: 1957, certainty: 0.7, cites: [{source: S1, locator: "published in 1957"}], how_known: "The Nobel note. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "1957 is in this bucket (P2)."}
  region_of_birth: {value: "Eastern Europe", certainty: 0.7, cites: [{source: S1, locator: "Moscow"}], how_known: "Russia is Eastern Europe."}
  region_of_work: {value: "Eastern Europe", certainty: 0.7, cites: [{source: S1, locator: "Moscow"}], how_known: "Most of the career named is in Moscow. The later Argonne years are noted."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "I"}], how_known: "The Nobel note is in his voice."}
  languages_of_work: {value: [Russian, English], certainty: 0.5, cites: [{source: S1, locator: "written in Russian"}], how_known: "The 1961 book was written in Russian. Held at 0.5."}
  occupations: {value: ["physicist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "Professor"}], how_known: "The Nobel note."}

contribution:
  primary_domain: physics
  era_bucket: 20c_late
  fields: {value: ["type II superconductors", "vortex lattice", "condensed matter"], certainty: 0.7, cites: [{source: S1, locator: "1957"}, {source: S1, locator: "1998"}], how_known: "From the 1957 paper to the 1998 magnetoresistance work. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The vortex lattice of type II superconductors", year: 1957, kind: theory, lasting: "The Nobel note says the array of quantum vortices forms a regular structure now called the Abrikosov vortex lattice, and that decoration experiments later demonstrated it.", certainty: 0.7, cites: [{source: S1, locator: "Abrikosov vortex lattice"}], how_known: "The Nobel note. The paper was not opened."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physics, 2003, with V. Ginzburg and A. Leggett", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Nobel Prize in Physics"}], how_known: "The Nobel note."}
  major_works:
    - {value: "The 1957 paper on the magnetic properties of type II superconductors", year: 1957, kind: "paper or paper series", certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "The Nobel note."}
  honours:
    - {value: "Nobel Prize in Physics", year: 2003, certainty: 0.7, cites: [{source: S1, locator: "2003"}], how_known: "The Nobel note."}
    - {value: "Lenin Prize", year: 1966, certainty: 0.7, cites: [{source: S1, locator: "1966"}], how_known: "The Nobel note."}
  definition_fit: {value: "clearly meets", rationale: "The vortex lattice is lasting original work. The Nobel award marks the later recognition.", certainty: 0.7, cites: [{source: S1, locator: "vortex lattice"}], how_known: "The Nobel note."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Nobel note says his parents were physicians. It does not name a household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Both parents were physicians.", certainty: 0.7, cites: [{source: S1, locator: "physicians"}], how_known: "The Nobel note."}
  household_circumstances: {value: UNKNOWN, how_known: "The Nobel note does not describe the household further."}
  schooling:
    - {value: "Moscow State University, physics diploma, 1948.", stage: university, years: "to 1948", certainty: 0.7, cites: [{source: S1, locator: "1948"}], how_known: "The Nobel note."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1957-1998", certainty: 0.7, cites: [{source: S1, locator: "1957"}, {source: S1, locator: "1998"}], how_known: "From the 1957 paper to the 1998 magnetoresistance work."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The Nobel note does not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Re-read the Nobel autobiographical note. It does not give a sentence of his on God or a religion. A 2005 email uses thank God as an idiom and objects to making a god out of Einstein. Neither is a confession."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: JUDA, reason: "Not stated on the page used."}
    - {code: ATHE, reason: "Not stated."}
    - {code: CHRIST, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Re-read the Nobel autobiographical note. It does not say where God is, or that there is no God. The 2005 email says thank God he is not a historian of physics, and that people are trying to make a god out of Einstein. The first is an idiom. The second is about fame. Neither places or denies God."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "1957"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the vortex lattice is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the vortex lattice is read as an exceptionless account of that superconductor, B is 4. The Nobel note does not say that.", cites: [{source: S1, locator: "vortex lattice"}]}], rationale: "Leans LIO, from the work alone: magnetic flux enters the superconductor in a regular array of vortices. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The vortex lattice is one physical system. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "Slava bogu, chto ya ne \"istorik fiziki\", tak chto mne ne nado etogo delat'."
      cites: [{source: S3, locator: "21 Jan 2005"}]
      date: "2005-01-21"
      context: "Email to Gennady Gorelik, printed in transliteration. He has said he is an enemy of jubilees and of absolute truths."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Thank God is an idiom here. It does not place God."
    - text: "Sejchas v \"god fiziki\" lyudi stremyatsya sdelat' boga iz Einsteina. Mne eto ochen' ne nravitsya"
      cites: [{source: S3, locator: "21 Jan 2005"}]
      date: "2005-01-21"
      context: "The same email, on the World Year of Physics."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "A complaint about fame. It does not deny God."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. The 2005 email does not place or deny God. Coder's call: B 3 at 0.5 from the vortex lattice. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The Nobel note does not state a heritage label."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated on the page used."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1957-1998", certainty: 0.7, cites: [{source: S1, locator: "1957"}, {source: S1, locator: "1998"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 29, certainty: 0.7, cites: [{source: S1, locator: "1928"}, {source: S1, locator: "1957"}], how_known: "1957 minus 1928."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown. The B score is inferred from the work.", certainty: 0.7, cites: [{source: S1, locator: "the note"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the note"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work describes a regular lattice of vortices.", certainty: 0.7, cites: [{source: S1, locator: "regular structure"}], how_known: "The Nobel note. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "Landau"}], how_known: "The graduate work is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the note"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A vortex lattice with A unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The lattice is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Nobel autobiographical note does not state an adult religious affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The Nobel note does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Moscow State University", role: "student, then professor", kind: university, years: "1945-1969", certainty: 0.7, cites: [{source: S1, locator: "Moscow State University"}], how_known: "The Nobel note."}
  - {value: "Institute for Physical Problems", role: "graduate student, then junior scientist", kind: "research institute", years: "from 1948", certainty: 0.7, cites: [{source: S1, locator: "Institute for Physical Problems"}], how_known: "The Nobel note."}
  - {value: "Argonne National Laboratory", role: "Distinguished Argonne Scientist", kind: "research institute", years: "from 1991", certainty: 0.7, cites: [{source: S1, locator: "Argonne"}], how_known: "The Nobel note."}
collaborators:
  - {value: "L. D. Landau, scientific adviser", relation: teacher, certainty: 0.7, cites: [{source: S1, locator: "Landau"}], how_known: "The Nobel note. No roster id was checked."}
  - {value: "L. Gorkov, collaborator on superconductivity", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Gor'kov"}], how_known: "The Nobel note. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 446"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Nobel autobiographical note."
    - "The 1957 paper was not opened."
    - "The death place was not on the page."
  open_questions:
    - "A sentence of his that places God, or that denies God. The 2005 email does neither."

sources:
  - id: S1
    type: primary
    kind: "institutional page"
    author: "Alexei Abrikosov"
    citation: "Abrikosov, Alexei. Biographical. NobelPrize.org. Born Moscow, 25 June 1928. Died 29 March 2017. Vortex lattice paper, 1957. https://www.nobelprize.org/prizes/physics/2003/abrikosov/biographical/"
    url: "https://www.nobelprize.org/prizes/physics/2003/abrikosov/biographical/"
    accessed: 2026-12-26
    reliability_note: "His Nobel autobiographical note, with a later death line. Used for the life and the work. Not used for a worldview score on A."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions, collaborators]
  - id: S3
    type: primary
    kind: letter
    author: "Alexei Abrikosov"
    year: 2005
    citation: "Abrikosov, Alexei, email to Gennady Gorelik, 21 January 2005, printed in transliteration. Gorelik, Gennady. 'Alexei Abrikosov — svoimi slovami.' Sem Iskusstv, no. 8 (169), August 2024. https://7i.7iskusstv.com/y2024/nomer8/ggorelik/"
    url: "https://7i.7iskusstv.com/y2024/nomer8/ggorelik/"
    accessed: 2026-12-31
    reliability_note: "His email, printed by the correspondent on a web page. Used only to check the God wording. Not used to score A."
    source_quality: "unofficial web copy"
    used_for: [worldview]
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

# Alexei Abrikosov

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alexei Abrikosov was born on 25 June 1928 in Moscow and died on 29 March 2017 [S1]. In 1957 he published the vortex-lattice account of type II superconductors [S1]. The Nobel note has no sentence on God [S1]. A 2005 email uses thank God as an idiom and objects to making a god out of Einstein [S3]. A stays unknown. B is 3 at 0.5 from the vortex lattice. He would not plot. The chart image was not redrawn.

## Life and work

Moscow, the Kapitza Institute, and later Argonne [S1].

## Contribution and impact

The span used runs from 1957 to 1998. The coarse band is 20c_late.

## Childhood and education

Moscow State University [S1]. The household religion was not stated.

## Adult working worldview

The Nobel note has no sentence on God [S1]. The 2005 email does not place or deny God [S3]. A is unknown. B is 3 at 0.5 from the vortex lattice. He would not plot.

## Heritage (context only)

No heritage line was taken from the page used.

## Timing

The age at the first lasting work is 29. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work describes a vortex lattice [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God.

## Research log

- 2026-12-31: Re-read the Nobel autobiographical note. Read the 21 January 2005 email in Gorelik's 2024 printing. A stays unknown.
- 2026-12-26: Read the Nobel autobiographical note. The 1957 paper was not opened.
