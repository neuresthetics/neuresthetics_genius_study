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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the MIT News obituary and the Science obituary. A BELOW_THRESHOLD: the Moyers interview says contemporary science does not believe in God's laws, and that sentence is about scientists, not a locus of her own. B UNKNOWN: the listed lasting contributions are history and philosophy of science, and no sentence of hers on whether events have exceptions was read. Would not plot. Draft, not reviewed."}

identity:
  id: keller-evelyn-fox
  display_name: "Evelyn Fox Keller"
  roster:
    canonical_name: "Evelyn Fox Keller"
    rank: 670
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-history
    field_bucket: history
  full_name: {value: "Evelyn Fox Keller", certainty: 0.7, cites: [{source: S1, locator: "Evelyn Fox Keller"}], how_known: "The MIT News obituary. One source. Born Evelyn Fox."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Evelyn Fox", kind: "birth name", cites: [{source: S1, locator: "born Evelyn Fox"}]}

basics:
  birth:
    date: {value: "1936-03-20", certainty: 0.7, cites: [{source: S2, locator: "20 March 1936"}], how_known: "The Science obituary. One source. MIT News gives the age at death and does not give the day."}
    place: {value: "New York City", modern_name: "New York City, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "New York City"}, {source: S2, locator: "New York City"}], how_known: "MIT News and Science agree."}
  death:
    date: {value: "2023-09-22", certainty: 1.0, cites: [{source: S1, locator: "Sept. 22"}, {source: S2, locator: "22 September"}], how_known: "MIT News and Science agree. The year is on both pages."}
    place: {value: UNKNOWN, how_known: "The obituaries do not name the place of death."}
  first_lasting_contribution_year: {value: 1983, certainty: 0.7, cites: [{source: S1, locator: "1983"}], how_known: "A Feeling for the Organism, 1983. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1983"}], how_known: "1983 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "New York City"}, {source: S2, locator: "New York City"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "MIT"}], how_known: "The later post is at MIT. The United States is North America."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S1, locator: "she"}], how_known: "The MIT obituary uses she."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "Reflections on Gender and Science"}], how_known: "The books named are in English."}
  occupations: {value: ["physicist", "historian of science", "philosopher of science"], certainty: 0.7, cites: [{source: S1, locator: "philosopher and historian of science"}], how_known: "The MIT obituary."}

contribution:
  primary_domain: history
  era_bucket: living_or_recent
  fields: {value: ["gender and science", "history of biology", "philosophy of science"], certainty: 0.7, cites: [{source: S1, locator: "1983"}, {source: S2, locator: "2017"}], how_known: "From the 1983 McClintock book to the 2017 book named by Science. The window 1983-2017 has more years from 2000 on, so the coarse band is living_or_recent."}
  lasting_original_contributions:
    - {value: "A Feeling for the Organism, a biography of Barbara McClintock", year: 1983, kind: work, lasting: "MIT News says the book examined McClintock's work on movable genetic elements, and that the Nobel Prize followed within a year of publication.", certainty: 0.7, cites: [{source: S1, locator: "1983"}], how_known: "The MIT obituary. The book was not opened."}
    - {value: "Reflections on Gender and Science, on gendered language and the ideal of objectivity", year: 1985, kind: work, lasting: "MIT News says the book looked at how the institutionalization of science generated a notion of purely objective inquiry.", certainty: 0.7, cites: [{source: S1, locator: "1985"}], how_known: "The MIT obituary. The book was not opened."}
    - {value: "The Century of the Gene, on how geneticists discussed causation", year: 2000, kind: work, lasting: "Science says the later books tracked a shift from gene action to gene activation.", certainty: 0.7, cites: [{source: S1, locator: "2000"}, {source: S2, locator: "The Century of the Gene"}], how_known: "MIT News and Science."}
  evidence_of_impact:
    - {value: "MacArthur Fellowship, 1992", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "MacArthur"}], how_known: "The MIT obituary."}
  major_works:
    - {value: "A Feeling for the Organism", year: 1983, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1983"}], how_known: "The MIT obituary."}
    - {value: "Reflections on Gender and Science", year: 1985, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1985"}], how_known: "The MIT obituary."}
    - {value: "The Century of the Gene", year: 2000, kind: book, certainty: 0.7, cites: [{source: S1, locator: "2000"}], how_known: "The MIT obituary."}
    - {value: "The Seasons Alter, with Philip Kitcher", year: 2017, kind: book, certainty: 0.7, cites: [{source: S2, locator: "2017"}], how_known: "The Science obituary."}
  honours:
    - {value: "MacArthur Fellowship", year: 1992, certainty: 0.7, cites: [{source: S1, locator: "1992"}], how_known: "The MIT obituary."}
  definition_fit: {value: "clearly meets", rationale: "The McClintock biography and the gender-and-science book are lasting original work.", certainty: 0.7, cites: [{source: S1, locator: "foundational works"}], how_known: "The MIT obituary."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Science says the parents were Russian Jewish immigrants. A household practice is not stated."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "The youngest of three children. Her brother was the biologist Maurice Fox. Her sister is Frances Fox Piven.", certainty: 0.7, cites: [{source: S2, locator: "youngest of three"}, {source: S1, locator: "Frances Fox Piven"}], how_known: "Science and MIT News."}
  household_circumstances: {value: "A New York childhood, child of Russian Jewish immigrant parents.", certainty: 0.7, cites: [{source: S2, locator: "Russian Jewish immigrant parents"}], how_known: "The Science obituary."}
  schooling:
    - {value: "Queens College, then Brandeis University, B.A. in physics, 1957.", stage: university, years: "to 1957", certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "The MIT obituary."}
    - {value: "Harvard University, Ph.D. in physics, 1963.", stage: university, years: "to 1963", certainty: 0.7, cites: [{source: S1, locator: "1963"}], how_known: "The MIT obituary."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "New York City"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1983-2017", certainty: 0.7, cites: [{source: S1, locator: "1983"}, {source: S2, locator: "2017"}], how_known: "From the McClintock book to The Seasons Alter."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the 1990 Moyers interview she says the laws of nature originally came from God's laws, and that in contemporary science we do not believe in God's laws.", certainty: 0.7, cites: [{source: S3, locator: "we don't believe in God's laws"}], how_known: "(interview) The published transcript. The sentence is about contemporary science."}
  primary_system: {value: UNKNOWN, how_known: "Checked the MIT obituary, the Science obituary, and the Moyers transcript. None quotes a confession of hers, or a denial of God in her own name."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "The Moyers sentence is about contemporary science. Not scored as her code."}
    - {code: JUDA, reason: "The parents' background is heritage. Not an adult affiliation that was stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "(interview) She says the laws of nature were originally God's laws, and that in contemporary science we do not believe in God's laws. She also agrees that scientists have inherited a biblical mantle and that we do not need God anymore because we are doing it. Those sentences describe scientists. They do not say where a God is, or that there is none. The evidence stays below the bar.", note: "The Moyers transcript was the passage checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are a biography and works of history and philosophy of science, not a theory or result about physical or natural systems (P30). The slime-mold papers named by Science were not dated on the pages used and were not listed. No sentence of hers on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "The Moyers interview is about scientific language. It does not rank revelation against observation for her own questions."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19).", note: "A stays below the bar. She would not plot."}
  statements:
    - text: "Now, in contemporary science, we don't believe in God's laws, but still, the laws are–have an existence in our imagination, somehow above the phenomena, but the phenomena must conform to the laws of nature."
      cites: [{source: S3, locator: "we don't believe in God's laws"}]
      date: "1990"
      context: "Bill Moyers, A World of Ideas. She is discussing the phrase 'laws of nature.'"
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "(interview) The published transcript. The 'we' is contemporary science. Not scored as her locus."
    - text: "And scientists have inherited that mantle, that we don't need God anymore because we are doing it."
      cites: [{source: S3, locator: "we don't need God anymore"}]
      date: "1990"
      context: "Moyers has said the wish to dominate the earth is biblical. She agrees, and she speaks of scientists."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "(interview) A sentence about scientists. Not scored as a denial of God."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The Moyers sentences are about contemporary science. Coder's call: B stays unknown, because the listed lasting work is history and philosophy of science. She would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Science says she was born to Russian Jewish immigrant parents.", certainty: 0.7, cites: [{source: S2, locator: "Russian Jewish"}], how_known: "The Science obituary. Context only."}
  religious_heritage_by_birth: {value: "Russian Jewish immigrant parents, according to Science.", certainty: 0.7, cites: [{source: S2, locator: "Jewish"}], how_known: "The Science obituary. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1983-2017", certainty: 0.7, cites: [{source: S1, locator: "1983"}, {source: S2, locator: "2017"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 47, certainty: 0.7, cites: [{source: S2, locator: "1936"}, {source: S1, locator: "1983"}], how_known: "1983 minus 1936."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. B is unknown.", certainty: 0.7, cites: [{source: S3, locator: "the transcript"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The Moyers interview is from 1990, inside the working years. It does not place God.", certainty: 0.7, cites: [{source: S3, locator: "1990"}], how_known: "The transcript."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is a biography and a history of gendered language in science.", certainty: 0.7, cites: [{source: S1, locator: "A Feeling for the Organism"}], how_known: "The MIT obituary. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the obituary"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of hers was read that identifies a God with the world, or that denies one in her own name.", certainty: 0.5, cites: [{source: S3, locator: "the transcript"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian of science with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Moyers interview is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The obituaries and the Moyers transcript do not state an adult religious affiliation of hers."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Brandeis University", role: "student", kind: university, years: "to 1957", certainty: 0.7, cites: [{source: S1, locator: "Brandeis"}], how_known: "The MIT obituary."}
  - {value: "Harvard University", role: "doctoral student", kind: university, years: "to 1963", certainty: 0.7, cites: [{source: S1, locator: "Harvard"}], how_known: "The MIT obituary."}
  - {value: "Massachusetts Institute of Technology", role: "professor, Program in Science, Technology, and Society", kind: university, years: "from 1992", certainty: 0.7, cites: [{source: S1, locator: "1992"}], how_known: "The MIT obituary."}
collaborators:
  - {value: "Philip Kitcher, coauthor of The Seasons Alter", relation: collaborator, roster_id: kitcher-philip, certainty: 0.7, cites: [{source: S2, locator: "Philip Kitcher"}], how_known: "The Science obituary. The roster id is in person_ids.csv."}
  - {value: "Barbara McClintock, subject of the 1983 biography", relation: other, roster_id: mcclintock-barbara, certainty: 0.7, cites: [{source: S1, locator: "Barbara McClintock"}], how_known: "The MIT obituary. The roster id is in person_ids.csv."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 670"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the MIT News obituary and the Science obituary."
    - "The death place was not on the pages used."
    - "The Moyers sentences were read in a published transcript."
    - "The slime-mold papers were not dated and were not listed."
  open_questions:
    - "A sentence of hers, in her own name, on God. That could score A."
    - "A dated slime-mold paper, listed, which could make her a scientist for B under P30."

sources:
  - id: S1
    type: secondary
    kind: other
    author: "Peter Dizikes"
    citation: "Dizikes, Peter. 'Professor Emerita Evelyn Fox Keller, influential philosopher and historian of science, dies at 87.' MIT News, 25 September 2023. Died 22 September. Born Evelyn Fox, New York City. https://news.mit.edu/2023/professor-emerita-evelyn-fox-keller-dies-0925"
    url: "https://news.mit.edu/2023/professor-emerita-evelyn-fox-keller-dies-0925"
    accessed: 2026-12-26
    reliability_note: "An institutional obituary. Used for the life and the work."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: secondary
    kind: "journal article"
    author: "Angela N. H. Creager"
    citation: "Creager, Angela N. H. 'Evelyn Fox Keller (1936–2023).' Science 382 (2023): 1000. Born 20 March 1936, New York City. Died 22 September. https://www.science.org/doi/10.1126/science.adl4472"
    url: "https://www.science.org/doi/10.1126/science.adl4472"
    accessed: 2026-12-26
    reliability_note: "A signed obituary in Science. Used for the birth day and the family."
    source_quality: "scholarly edition or monograph"
    used_for: [basics, childhood, heritage, contribution, collaborators]
  - id: S3
    type: primary
    kind: other
    author: "Bill Moyers, interviewer; Evelyn Fox Keller, speaker"
    citation: "Moyers, Bill. 'Evelyn Fox Keller: The Gendered Language of Science.' BillMoyers.com, from A World of Ideas, 6 May 1990. https://billmoyers.com/content/evelyn-fox-keller/"
    url: "https://billmoyers.com/content/evelyn-fox-keller/"
    accessed: 2026-12-26
    reliability_note: "A published interview transcript. Used for the sentences on God's laws."
    source_quality: "newspaper interview"
    used_for: [worldview]
  - id: S4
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

# Evelyn Fox Keller

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Evelyn Fox Keller was born on 20 March 1936 in New York City and died on 22 September 2023 [S1] [S2]. A Feeling for the Organism appeared in 1983 [S1]. In 1990 she says contemporary science does not believe in God's laws [S3]. A stays below the bar. B is unknown. She would not plot. The chart image was not redrawn.

## Life and work

New York, Brandeis, Harvard, and MIT [S1] [S2].

## Contribution and impact

The span used is 1983-2017. The coarse band is living_or_recent.

## Childhood and education

Russian Jewish immigrant parents, Brandeis, and Harvard [S1] [S2].

## Adult working worldview

The Moyers sentences describe contemporary science [S3]. A stays below the bar. B is unknown. She would not plot.

## Heritage (context only)

Science says the parents were Russian Jewish immigrants [S2]. Context only.

## Timing

The age at the first lasting work is 47. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is a biography and a history of science [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of hers, in her own name, on God. A dated slime-mold paper.

## Research log

- 2026-12-26: Read the MIT News obituary, the Science obituary, and the Moyers transcript.
