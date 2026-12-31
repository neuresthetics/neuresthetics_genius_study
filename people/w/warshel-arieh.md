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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Nobel autobiographical note, the Nobel interview transcript, the memoir chapter on the kibbutz, and the BBC Magazine note of 13 December 2013. The BBC says he answered 'Unfortunately I do not' to life after death. That is about death. It does not say where God is, or that there is no God. A moves from unknown to below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel autobiographical note. A UNKNOWN: no sentence of his on God was read. B 3 at 0.5 from the QM/MM work (P35). Would not plot. Draft, not reviewed."}

identity:
  id: warshel-arieh
  display_name: "Arieh Warshel"
  roster:
    canonical_name: "Arieh Warshel"
    rank: 476
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: chemistry
    field_bucket: chemistry
  full_name: {value: "Arieh Warshel", certainty: 0.7, cites: [{source: S1, locator: "Arieh Warshel"}], how_known: "The Nobel autobiographical note. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1940-11-20", certainty: 0.7, cites: [{source: S1, locator: "November 20, 1940"}], how_known: "The Nobel note. One source."}
    place: {value: "Kibbutz Sde Nahum", modern_name: "Sde Nahum, Israel", polity_then: "British Mandate of Palestine", certainty: 0.7, cites: [{source: S1, locator: "Kibbutz Sde Nahum"}], how_known: "The Nobel note. One source."}
  death:
    date: {value: UNKNOWN, how_known: "Living. The Nobel note does not record a death."}
    place: {value: UNKNOWN, how_known: "Living."}
  first_lasting_contribution_year: {value: 1976, certainty: 0.5, cites: [{source: S1, locator: "QM/MM"}], how_known: "The Nobel note describes the QM/MM work at the MRC after the fall of 1974, and the move to USC in February 1976. The year 1976 is held at 0.5 because the note does not date the first publication."}
  era_bucket: {value: "1950 on", certainty: 0.5, cites: [{source: S1, locator: "1976"}], how_known: "1976 is in this bucket if that year is right. Held at 0.5 with the year."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Israel"}], how_known: "Israel is Middle East and North Africa."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "University of Southern California"}], how_known: "USC from 1976. The United States is North America. The earlier Weizmann and MRC years are noted."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "I"}], how_known: "The Nobel note is in his voice."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "journals"}], how_known: "Inferred. Held at 0.5."}
  occupations: {value: ["chemist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "chemistry"}], how_known: "The Nobel note."}

contribution:
  primary_domain: chemistry
  era_bucket: 20c_late
  fields: {value: ["QM/MM", "enzyme catalysis", "computational chemistry"], certainty: 0.5, cites: [{source: S1, locator: "1976"}, {source: S1, locator: "1983"}], how_known: "From the QM/MM work to the 1983 empirical valence bond. The start year is held at 0.5. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The QM/MM approach to enzymatic reactions, with consistent coupling of the quantum and classical parts", year: 1976, kind: method, lasting: "The Nobel note says the QM/MM modeling of the lysozyme reaction paved the way for the current direction in modeling enzyme action.", certainty: 0.5, cites: [{source: S1, locator: "QM/MM approach"}], how_known: "The Nobel note. The year is held at 0.5."}
  evidence_of_impact:
    - {value: "Nobel Prize in Chemistry, 2013", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page that carries the autobiographical note."}
  major_works:
    - {value: "The QM/MM modeling of the lysozyme reaction", year: 1976, kind: "paper or paper series", certainty: 0.5, cites: [{source: S1, locator: "lysozyme"}], how_known: "The Nobel note. The year is held at 0.5. The papers were not opened."}
  honours:
    - {value: "Nobel Prize in Chemistry", year: 2013, certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page."}
  definition_fit: {value: "clearly meets", rationale: "The QM/MM method is lasting original work. The Nobel award marks the later recognition.", certainty: 0.7, cites: [{source: S1, locator: "enzyme action"}], how_known: "The Nobel note."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Nobel note describes kibbutz life and does not name a household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: "Grew up in the kibbutz kids house, where children of the same class slept together.", certainty: 0.7, cites: [{source: S1, locator: "kids house"}], how_known: "The Nobel note."}
  schooling:
    - {value: "Kibbutz school, then the unified class at Ein Harod in 1957-1958.", stage: "grammar or secondary school", years: "to 1958", certainty: 0.7, cites: [{source: S1, locator: "Ein Harod"}], how_known: "The Nobel note."}
    - {value: "Technion, chemistry, from 1962. Ph.D. at the Weizmann Institute, 1967-1969.", stage: university, years: "1962-1969", certainty: 0.7, cites: [{source: S1, locator: "1962"}], how_known: "The Nobel note."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1976-1983", certainty: 0.5, cites: [{source: S1, locator: "1976"}, {source: S1, locator: "1983"}], how_known: "From the QM/MM year used here to the 1983 empirical valence bond. The start year is held at 0.5."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The Nobel note does not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Nobel autobiographical note, the Nobel interview transcript, the memoir chapter, and the BBC note. None gives a sentence of his on God or a religion. The afterlife answer is not a system profession."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: JUDA, reason: "Not stated on the page used."}
    - {code: ATHE, reason: "Not stated."}
    - {code: SECHUM, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The BBC Magazine note of 13 December 2013 says he answered 'Unfortunately I do not' when asked whether he believes in life after death. A remark about what happens after death does not say where God is, or that there is no God. The Nobel note, the interview transcript, and the memoir chapter do not place or deny God.", note: "The afterlife answer is the evidence, and it is not a locus."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "QM/MM"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the QM/MM work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the QM/MM model is read as an exceptionless account of those reactions, B is 4. The Nobel note does not say that.", cites: [{source: S1, locator: "lysozyme"}]}], rationale: "Leans LIO, from the work alone: enzyme reactions are modeled by coupled quantum and classical parts. Not a statement, so not B 4."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "The BBC note reports that he does not believe in life after death. That is one reported answer, and it does not state a ledger of reward or punishment. C stays below the bar."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The enzyme work is one class of reactions. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "He would not plot."}
  statements:
    - text: "Unfortunately I do not"
      cites: [{source: S3, locator: "Unfortunately I do not"}]
      context: "BBC Magazine, The Loop, 13 December 2013. The magazine says this was his answer to whether he believes in life after death."
      axes: [A_locus, C_ledger]
      kind: "reported speech"
      verified_against: "secondary quotation"
      verified_on: 2026-12-31
      note: "A magazine report of a short answer. It is about afterlife, not a locus."
  changes_over_life: []
  coder_notes: "Coder's call: A moves from unknown to below the bar. The afterlife answer is not a locus. B is 3 at 0.5 from the QM/MM work. He would not plot."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The Nobel note describes a kibbutz childhood and does not state a heritage label."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1976-1983", certainty: 0.5, cites: [{source: S1, locator: "1976"}, {source: S1, locator: "1983"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 36, certainty: 0.5, cites: [{source: S1, locator: "1940"}, {source: S1, locator: "1976"}], how_known: "1976 minus 1940, if the year is 1976. Held at 0.5."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown. The B score is inferred from the work.", certainty: 0.7, cites: [{source: S1, locator: "the note"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the note"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work models molecules in Cartesian coordinates and couples quantum and classical regions.", certainty: 0.7, cites: [{source: S1, locator: "Cartesian"}], how_known: "The Nobel note. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1962"}], how_known: "The chemistry training is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the note"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A computational method with A unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The method is Lane A."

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
  - {value: "Technion", role: "student, chemistry, from 1962", kind: university, years: "from 1962", certainty: 0.7, cites: [{source: S1, locator: "Technion"}], how_known: "The Nobel note."}
  - {value: "Weizmann Institute of Science", role: "doctoral student, then researcher", kind: "research institute", years: "1967-1974", certainty: 0.7, cites: [{source: S1, locator: "Weizmann"}], how_known: "The Nobel note."}
  - {value: "University of Southern California", role: "faculty, from February 1976", kind: university, years: "from 1976", certainty: 0.7, cites: [{source: S1, locator: "1976"}], how_known: "The Nobel note."}
collaborators:
  - {value: "Michael Levitt, collaborator on the Cartesian force field", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Michael Levitt"}], how_known: "The Nobel note. No roster id was checked."}
  - {value: "Martin Karplus, postdoctoral host at Harvard", relation: "mentor or employer", roster_id: karplus-martin, certainty: 0.7, cites: [{source: S1, locator: "Martin Karplus"}], how_known: "The Nobel note. The roster id is in person_ids.csv."}
  - {value: "Shneior Lifson, doctoral supervisor", relation: teacher, certainty: 0.7, cites: [{source: S1, locator: "Lifson"}], how_known: "The Nobel note. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 476"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Nobel autobiographical note."
    - "The QM/MM year is held at 0.5 because the note does not date the first publication."
    - "The papers were not opened."
  open_questions:
    - "A sentence of his on God. The afterlife answer does not score A."
    - "A dated first publication of the QM/MM work."

sources:
  - id: S1
    type: primary
    kind: "institutional page"
    author: "Arieh Warshel"
    citation: "Warshel, Arieh. Biographical. NobelPrize.org. Born Kibbutz Sde Nahum, 20 November 1940. QM/MM. USC from 1976. https://www.nobelprize.org/prizes/chemistry/2013/warshel/biographical/"
    url: "https://www.nobelprize.org/prizes/chemistry/2013/warshel/biographical/"
    accessed: 2026-12-26
    reliability_note: "His Nobel autobiographical note. Used for the life and the work. Not used for a worldview score on A."
    source_quality: "primary / own words"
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
    type: secondary
    kind: other
    author: "BBC Magazine"
    citation: "BBC Magazine. 'The Loop: Nobel grilling.' 13 December 2013. Warshel 'said \"Unfortunately I do not\" to the matter of life after death.' https://www.bbc.com/news/blogs-magazine-monitor-25371547"
    url: "https://www.bbc.com/news/blogs-magazine-monitor-25371547"
    accessed: 2026-12-31
    reliability_note: "A magazine report of a short answer. Used for the afterlife line. Not used to score A."
    source_quality: "other"
    used_for: [worldview]
---

# Arieh Warshel

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Arieh Warshel was born on 20 November 1940 at Kibbutz Sde Nahum [S1]. He developed the QM/MM approach to enzymatic reactions [S1]. A BBC note reports that he does not believe in life after death [S3]. That is not a locus. A stays below the bar. B is 3 at 0.5 from the QM/MM work. He would not plot. The chart image was not redrawn.

## Life and work

The kibbutz, the Technion, the Weizmann Institute, and USC [S1].

## Contribution and impact

The span used runs from 1976 to 1983. The start year is held at 0.5. The coarse band is 20c_late.

## Childhood and education

The kibbutz kids house, the Technion, and the Weizmann doctorate [S1]. The household religion was not stated.

## Adult working worldview

The afterlife answer does not place or deny God [S3]. A stays below the bar. B is 3 at 0.5 from the QM/MM work. He would not plot.

## Heritage (context only)

No heritage line was taken from the page used.

## Timing

The age at the first lasting work is held at 0.5. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work uses Cartesian coordinates [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. A dated first publication of the QM/MM work.

## Research log

- 2026-12-31: Read the Nobel note, the Nobel interview transcript, the kibbutz memoir chapter, and the BBC note. The afterlife answer does not settle A. A moves to below the bar.
- 2026-12-26: Read the Nobel autobiographical note. The papers were not opened.
