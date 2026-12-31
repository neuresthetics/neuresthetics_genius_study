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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the 6 December 2015 Nobel interview transcript. He speaks of the most fundamental laws of physics and of how the universe works. He does not mention God, and he does not say those laws have no exceptions. A stays unknown. B stays 3 at 0.5. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel autobiographical note. A UNKNOWN: no sentence of his on God was read. B 3 at 0.5 from the SNO neutrino results (P35). Would not plot. Draft, not reviewed."}

identity:
  id: mcdonald-arthur
  display_name: "Arthur McDonald"
  roster:
    canonical_name: "Arthur McDonald"
    rank: 484
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: physics
    field_bucket: physics
  full_name: {value: "Arthur B. McDonald", certainty: 0.7, cites: [{source: S1, locator: "Arthur B. McDonald"}], how_known: "The Nobel autobiographical note. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1943", certainty: 0.7, cites: [{source: S1, locator: "1943"}], how_known: "The Nobel note. One source. The day is not given."}
    place: {value: "Sydney, Nova Scotia", modern_name: "Sydney, Nova Scotia, Canada", polity_then: "Canada", certainty: 0.7, cites: [{source: S1, locator: "Sydney, Nova Scotia"}], how_known: "The Nobel note. One source."}
  death:
    date: {value: UNKNOWN, how_known: "Living. The Nobel note does not record a death."}
    place: {value: UNKNOWN, how_known: "Living."}
  first_lasting_contribution_year: {value: 2001, certainty: 0.7, cites: [{source: S1, locator: "2001 and 2002"}], how_known: "The Nobel note. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "2001"}], how_known: "2001 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Canada"}], how_known: "Canada is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Queen's University"}], how_known: "Canada. The United States years are also North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "I"}], how_known: "The Nobel note is in his voice."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "published"}], how_known: "Inferred. Held at 0.5."}
  occupations: {value: ["physicist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "physics"}], how_known: "The Nobel note."}

contribution:
  primary_domain: physics
  era_bucket: living_or_recent
  fields: {value: ["solar neutrinos", "neutrino oscillations", "SNO"], certainty: 0.7, cites: [{source: S1, locator: "2001"}, {source: S1, locator: "2002"}], how_known: "The 2001 and 2002 results. The coarse band is living_or_recent."}
  lasting_original_contributions:
    - {value: "The SNO measurement that solar electron neutrinos change flavor, showing that neutrinos have mass", year: 2001, kind: discovery, lasting: "The Nobel note says the 2001 and 2002 results showed that about two thirds of the solar electron neutrinos had changed into other active flavors, and that those flavor changes could not occur unless neutrinos have a non-zero mass.", certainty: 0.7, cites: [{source: S1, locator: "non-zero mass"}], how_known: "The Nobel note. The papers were not opened."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physics, 2015", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page that carries the autobiographical note."}
  major_works:
    - {value: "The 2001 and 2002 SNO papers", year: 2001, kind: "paper or paper series", certainty: 0.7, cites: [{source: S1, locator: "2001 and 2002"}], how_known: "The Nobel note."}
  honours:
    - {value: "Nobel Prize in Physics", year: 2015, certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page."}
  definition_fit: {value: "clearly meets", rationale: "The SNO result is lasting original work. The Nobel award marks the later recognition.", certainty: 0.7, cites: [{source: S1, locator: "neutrino"}], how_known: "The Nobel note."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Nobel note does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "His father was a lieutenant in the Canadian Army. His parents encouraged his education.", certainty: 0.7, cites: [{source: S1, locator: "Canadian Army"}], how_known: "The Nobel note."}
  household_circumstances: {value: "Grew up in Sydney, Nova Scotia.", certainty: 0.7, cites: [{source: S1, locator: "Sydney"}], how_known: "The Nobel note."}
  schooling:
    - {value: "Dalhousie University, science, then a master's degree.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "Dalhousie"}], how_known: "The Nobel note."}
  early_mathematics: {value: UNKNOWN, how_known: "He says a high-school mathematics teacher engaged the class. The level reached before about 18 is not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "He says he had an interest in science in high school, and a stronger interest in mathematics.", certainty: 0.7, cites: [{source: S1, locator: "high school"}], how_known: "The Nobel note."}
  key_early_reading: []
  childhood_mentors:
    - {value: "Mr. Bob Chafe, high-school mathematics teacher.", certainty: 0.7, cites: [{source: S1, locator: "Bob Chafe"}], how_known: "The Nobel note."}
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Nova Scotia"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "2001-2002", certainty: 0.7, cites: [{source: S1, locator: "2001 and 2002"}], how_known: "The dated SNO results."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The Nobel note does not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Nobel autobiographical note and the 2015 Nobel interview transcript. Neither gives a sentence of his on God or a religion."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated on the page used."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Nobel autobiographical note and the 6 December 2015 Nobel interview transcript. Neither says where God is, or that there is no God."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "2001 and 2002"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30). The 2015 interview says calculations show how the universe works, and that the SNO result required a change to the most fundamental laws of physics. He does not say the order of nature has no exceptions or names one exception. P35: the SNO results are B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the flavor-change result, or the talk of fundamental laws, is read as an exceptionless account, B is 4. The interview does not say that.", cites: [{source: S3, locator: "fundamental laws of physics"}]}], rationale: "Leans LIO, from the work alone: the solar neutrinos change flavor, and that requires a non-zero mass. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The neutrino result is one physical system. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. The 2015 interview does not mention God. Coder's call: B 3 at 0.5 from the SNO results. The interview's talk of fundamental laws is not a no-exception sentence. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "He says his mother's and father's families were Scottish and French settlers in Atlantic Canada.", certainty: 0.7, cites: [{source: S1, locator: "Scottish and French"}], how_known: "The Nobel note. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "2001-2002", certainty: 0.7, cites: [{source: S1, locator: "2001 and 2002"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 58, certainty: 0.7, cites: [{source: S1, locator: "1943"}, {source: S1, locator: "2001"}], how_known: "2001 minus 1943."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown. The B score is inferred from the work.", certainty: 0.7, cites: [{source: S1, locator: "the note"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the note"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work compares two measured neutrino rates.", certainty: 0.7, cites: [{source: S1, locator: "electron flavor"}], how_known: "The Nobel note. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "Dalhousie"}], how_known: "The university training is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the note"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A neutrino result with A unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The measurement is Lane A."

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
  - {value: "Dalhousie University", role: "student", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Dalhousie University"}], how_known: "The Nobel note."}
  - {value: "Queen's University", role: "faculty, from a 1988-89 sabbatical", kind: university, years: "from 1988", certainty: 0.7, cites: [{source: S1, locator: "Queen's University"}], how_known: "The Nobel note."}
  - {value: "Sudbury Neutrino Observatory", role: "US spokesman, then team member", kind: "research institute", years: "from 1987", certainty: 0.7, cites: [{source: S1, locator: "SNO"}], how_known: "The Nobel note."}
collaborators:
  - {value: "The SNO team, named as a joint effort", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "SNO team"}], how_known: "The Nobel note."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 484"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Nobel autobiographical note."
    - "The birth day is not given."
    - "The SNO papers were not opened."
  open_questions:
    - "A sentence of his on God. That could score A."

sources:
  - id: S1
    type: primary
    kind: "institutional page"
    author: "Arthur B. McDonald"
    citation: "McDonald, Arthur B. Biographical. NobelPrize.org. Born Sydney, Nova Scotia, 1943. SNO results, 2001 and 2002. https://www.nobelprize.org/prizes/physics/2015/mcdonald/biographical/"
    url: "https://www.nobelprize.org/prizes/physics/2015/mcdonald/biographical/"
    accessed: 2026-12-26
    reliability_note: "His Nobel autobiographical note. Used for the life and the work. Not used for a worldview score on A."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions, collaborators, heritage]
  - id: S3
    type: primary
    kind: other
    author: "Arthur B. McDonald"
    year: 2015
    citation: "Transcript from an interview with Arthur B. McDonald. NobelPrize.org. Interview of 6 December 2015. 'the most fundamental laws of physics.' https://www.nobelprize.org/prizes/physics/2015/mcdonald/159426-arthur-mcdonald-interview-transcript/"
    url: "https://www.nobelprize.org/prizes/physics/2015/mcdonald/159426-arthur-mcdonald-interview-transcript/"
    accessed: 2026-12-31
    reliability_note: "The Nobel transcript of his interview. The recording was not heard. Used to check for a sentence on God and on exceptions."
    source_quality: "primary / own words"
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

# Arthur McDonald

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Arthur B. McDonald was born in Sydney, Nova Scotia, in 1943 [S1]. With the SNO team he showed that solar electron neutrinos change flavor [S1]. The 2015 Nobel interview does not mention God [S3]. A is unknown. B is 3 at 0.5 from the SNO results. He would not plot. The chart image was not redrawn.

## Life and work

Sydney, Dalhousie, and the SNO project [S1].

## Contribution and impact

The span used runs from 2001 to 2002. The coarse band is living_or_recent.

## Childhood and education

Sydney and Dalhousie [S1]. The household religion was not stated.

## Adult working worldview

The 2015 interview does not mention God [S3]. A is unknown. B is 3 at 0.5 from the SNO results. He would not plot.

## Heritage (context only)

He says his families were Scottish and French settlers [S1]. Context only.

## Timing

The age at the first lasting work is 58. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work compares two neutrino rates [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God.

## Research log

- 2026-12-31: Read the 6 December 2015 Nobel interview transcript. No sentence on God. The talk of fundamental laws does not say there are no exceptions.
- 2026-12-26: Read the Nobel autobiographical note. The SNO papers were not opened.
