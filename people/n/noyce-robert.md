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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Leslie Berlin's biography in a web PDF. Ann Bowers says neither of them could decide about God, and she reports him saying that some people who believe in God are good and some are not. That is her recollection, not a published sentence of his. A stays UNKNOWN. Scores unchanged. Would not plot. The printed book was not opened."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids students article. A UNKNOWN: no sentence of his on God was read. A later report that he became an agnostic was not used. B UNKNOWN: the integrated circuit is a device (P33). Would not plot. Draft, not reviewed."}

identity:
  id: noyce-robert
  display_name: "Robert Noyce"
  roster:
    canonical_name: "Robert Noyce"
    rank: 383
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: technology
    field_bucket: invention / engineering
  full_name: {value: "Robert Norton Noyce", certainty: 0.7, cites: [{source: S1, locator: "Robert Norton Noyce"}], how_known: "The Britannica Kids students article. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1927-12-12", certainty: 0.7, cites: [{source: S1, locator: "December 12, 1927"}], how_known: "The article. One source."}
    place: {value: "Burlington, Iowa", modern_name: "Burlington, Iowa, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Burlington, Iowa"}], how_known: "The article. One source."}
  death:
    date: {value: "1990-06-03", certainty: 0.7, cites: [{source: S1, locator: "June 3, 1990"}], how_known: "The article. One source."}
    place: {value: "Austin, Texas", modern_name: "Austin, Texas, United States", certainty: 0.7, cites: [{source: S1, locator: "Austin, Texas"}], how_known: "The article. One source."}
  first_lasting_contribution_year: {value: 1959, certainty: 0.5, cites: [{source: S1, locator: "integrated circuit"}], how_known: "The article describes the integrated circuit and does not date Noyce's invention on the page read. A search summary dated it 1959. The year is held at 0.5, and the article itself is the source for the invention.", alternatives: [{value: 1958, note: "The article dates Hoerni's oxide process to 1958. Noyce's circuit followed that process. The year 1958 is not stated for his circuit.", cites: [{source: S1, locator: "1958"}]}]}
  era_bucket: {value: "1950 on", certainty: 0.5, cites: [{source: S1, locator: "integrated circuit"}], how_known: "1959 is in this bucket if that year is right. Held at 0.5 with the year."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Iowa"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Santa Clara"}], how_known: "Santa Clara. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "integrated circuit"}], how_known: "The work described is in English."}
  occupations: {value: ["engineer", "inventor", "executive"], certainty: 0.7, cites: [{source: S1, locator: "engineer"}], how_known: "The article."}

contribution:
  primary_domain: engineering
  era_bucket: 20c_late
  fields: {value: ["integrated circuit", "semiconductors", "microprocessors"], certainty: 0.5, cites: [{source: S1, locator: "1959"}, {source: S1, locator: "1971"}], how_known: "From the integrated circuit to the 1971 microprocessor and the Intel chair. The start year is held at 0.5. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The monolithic integrated circuit, with the planar process of metal lines on the wafer", year: 1959, kind: invention, lasting: "The article says Kilby and Noyce share credit for independently inventing the integrated circuit, and that Fairchild received the patent on the planar process.", certainty: 0.5, cites: [{source: S1, locator: "integrated circuit"}], how_known: "The article. The year is held at 0.5. An integrated circuit is a device (P33)."}
  evidence_of_impact:
    - {value: "The article says the invention brought about the personal computer revolution of the 1980s.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "personal computer revolution"}], how_known: "The article."}
  major_works:
    - {value: "The integrated circuit and the planar process", year: 1959, kind: device, certainty: 0.5, cites: [{source: S1, locator: "planar process"}], how_known: "The article. The year is held at 0.5."}
  honours:
    - {value: "National Medal of Science", year: 1979, certainty: 0.7, cites: [{source: S1, locator: "1979"}], how_known: "The article."}
  definition_fit: {value: "clearly meets", rationale: "The integrated circuit is lasting original work. The article marks the later computer use.", certainty: 0.7, cites: [{source: S1, locator: "integrated circuit"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Britannica students article does not name the household religion. A Congregational ministry of the father was seen in search and was not used, because that page was not the life source."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated on the page used."}
  parents_and_household: []
  household_circumstances: {value: "Moved with his family to Grinnell, Iowa, in 1939.", certainty: 0.7, cites: [{source: S1, locator: "Grinnell"}], how_known: "The article."}
  schooling:
    - {value: "Grinnell College, bachelor's in physics, 1949.", stage: university, years: "to 1949", certainty: 0.7, cites: [{source: S1, locator: "1949"}], how_known: "The article."}
    - {value: "Massachusetts Institute of Technology, doctorate in solid state physics, 1953.", stage: university, years: "to 1953", certainty: 0.7, cites: [{source: S1, locator: "1953"}], how_known: "The article."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "In Grinnell he began to show the traits of an inventor and tinkerer.", certainty: 0.7, cites: [{source: S1, locator: "tinkerer"}], how_known: "The article."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Iowa"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1959-1978", certainty: 0.5, cites: [{source: S1, locator: "integrated circuit"}, {source: S1, locator: "1978"}], how_known: "From the integrated circuit to the year he stepped down from the Intel chair. The start year is held at 0.5. He died in 1990."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica Kids students article. It does not give a sentence of his on God. A later report that he became an agnostic was seen in search and was not used: it is not his sentence on the page used."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: AGNOS, reason: "Bowers says neither of them could decide about God. That is her recollection in Berlin's biography, not a published sentence of his. Not scored."}
    - {code: CHRIST, reason: "Not stated on the page used."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Britannica Kids students article. It does not say where God is, or that there is no God. Berlin reports Bowers saying they could not decide about God. That is reported speech.", cites: [{source: S3, locator: "could decide about God"}]}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is an inventor under P33. The integrated circuit is a device. No statement on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A, B, and the code stay unknown. The circuit is a device. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated on the page used."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1959-1978", certainty: 0.5, cites: [{source: S1, locator: "integrated circuit"}, {source: S1, locator: "1978"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 32, certainty: 0.5, cites: [{source: S1, locator: "1927"}], how_known: "1959 minus 1927, if the year is 1959. Held at 0.5."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work places a whole circuit on one wafer.", certainty: 0.7, cites: [{source: S1, locator: "silicon wafer"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1953"}], how_known: "The doctorate is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A circuit with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The circuit is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Britannica Kids students article does not state an adult religious affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The article does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Grinnell College", role: "student, bachelor's 1949", kind: university, years: "to 1949", certainty: 0.7, cites: [{source: S1, locator: "Grinnell College"}], how_known: "The article."}
  - {value: "Massachusetts Institute of Technology", role: "doctoral student, 1953", kind: university, years: "to 1953", certainty: 0.7, cites: [{source: S1, locator: "Massachusetts Institute of Technology"}], how_known: "The article."}
  - {value: "Fairchild Semiconductor", role: "cofounder and leader of the founding group", kind: commercial, years: "from 1957", certainty: 0.7, cites: [{source: S1, locator: "Fairchild"}], how_known: "The article."}
  - {value: "Intel Corporation", role: "cofounder, president until 1975, then chairman", kind: commercial, years: "1968-1978", certainty: 0.7, cites: [{source: S1, locator: "Intel"}], how_known: "The article."}
collaborators:
  - {value: "Gordon Moore, cofounder of Intel", relation: collaborator, roster_id: moore-gordon, certainty: 0.7, cites: [{source: S1, locator: "Gordon Moore"}], how_known: "The article. The roster id is in person_ids.csv."}
  - {value: "Jack Kilby, independent inventor of an integrated circuit", relation: "rival or critic", certainty: 0.7, cites: [{source: S1, locator: "Jack Kilby"}], how_known: "The article. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 383"}], how_known: "The study roster."}
  controversies:
    - {value: "The article records the patent fight with Texas Instruments over the integrated circuit.", certainty: 0.7, cites: [{source: S1, locator: "lawsuit"}], how_known: "The article."}
  data_quality_flags:
    - "Life facts rest on one Britannica students article."
    - "The year of Noyce's integrated circuit is not on the page and is held at 0.5."
    - "A later report that he became an agnostic was not used."
  open_questions:
    - "A sentence of his on God. That could score A."
    - "A dated source for the year of his integrated circuit."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Robert Noyce.' Britannica Kids, Students. Born 12 December 1927, Burlington. Died 3 June 1990, Austin. Integrated circuit. Intel, 1968. https://kids.britannica.com/students/article/Robert-Noyce/331706"
    url: "https://kids.britannica.com/students/article/Robert-Noyce/331706"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. One source for the life facts, so those stay at 0.7. Used for the life and the work. Not used for a worldview score."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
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
    author: "Leslie Berlin"
    citation: "Berlin, Leslie. The Man Behind the Microchip: Robert Noyce and the Invention of Silicon Valley. Oxford University Press, 2005. Web PDF. https://jorgerodriguessimao.com/wp-content/uploads/2009/01/The-Man-Behind-the-Microchip.pdf"
    url: "https://jorgerodriguessimao.com/wp-content/uploads/2009/01/The-Man-Behind-the-Microchip.pdf"
    accessed: 2026-12-31
    reliability_note: "A web PDF of the biography. The printed book was not opened. The God sentences are Bowers's recollection. Not used to score an axis."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
---

# Robert Noyce

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Robert Noyce was born on 12 December 1927 in Burlington and died on 3 June 1990 in Austin [S1]. He invented a monolithic integrated circuit [S1]. No sentence of his on God was read. A is unknown. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Burlington, Grinnell, MIT, Fairchild, and Intel [S1].

## Contribution and impact

The span used starts at the integrated circuit. The year is held at 0.5. The coarse band is 20c_late.

## Childhood and education

Grinnell and MIT [S1]. The household religion was not stated on the page used.

## Adult working worldview

No sentence of his on God was read. A is unknown. The circuit is a device. B is unknown. He would not plot.

## Heritage (context only)

No heritage line was taken from the page used.

## Timing

The age at the first lasting work is held at 0.5. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is a circuit [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. A dated source for the circuit year.

## Research log

- 2026-12-26: Read the Britannica Kids students article. A later agnostic report was not used.
- 2026-12-31: Read Berlin's biography in a web PDF. Bowers's recollection is reported speech. A stays UNKNOWN.
