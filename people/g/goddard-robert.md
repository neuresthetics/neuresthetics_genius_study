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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Wikipedia personal-life paragraph and Richard Rhodes's American Heritage essay. Wikipedia says he was raised Episcopalian and was not outwardly religious. That is the article's sentence, not his. The Rhodes essay quotes diary lines about work and Newton's laws, and the title's God phrase is the magazine's. A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids students article. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the rocket is a device (P33), and no statement on whether events have exceptions was read. Would not plot. Draft, not reviewed."}

identity:
  id: goddard-robert
  display_name: "Robert Goddard"
  roster:
    canonical_name: "Robert Goddard"
    rank: 381
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: engineering
    field_bucket: invention / engineering
  full_name: {value: "Robert Hutchings Goddard", certainty: 0.7, cites: [{source: S1, locator: "Robert Hutchings Goddard"}], how_known: "The Britannica Kids students article. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1882-10-05", certainty: 0.7, cites: [{source: S1, locator: "Oct. 5, 1882"}], how_known: "The Britannica Kids article. One source."}
    place: {value: "Worcester, Massachusetts", modern_name: "Worcester, Massachusetts, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Worcester, Mass."}], how_known: "The article. One source."}
  death:
    date: {value: "1945-08-10", certainty: 0.7, cites: [{source: S1, locator: "Aug. 10, 1945"}], how_known: "The article. One source."}
    place: {value: UNKNOWN, how_known: "The article gives the death date and does not give the place."}
  first_lasting_contribution_year: {value: 1919, certainty: 0.7, cites: [{source: S1, locator: "1919"}], how_known: "The article says the space age was ushered in by A Method of Reaching Extreme Altitudes in 1919. The liquid-fuel flight is 1926."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1919"}], how_known: "1919 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Massachusetts"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Worcester"}, {source: S1, locator: "Roswell"}], how_known: "Worcester and Roswell. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he, and says he became the first man to shoot a liquid-fueled rocket faster than sound."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "A Method of Reaching Extreme Altitudes"}], how_known: "The publication named is English."}
  occupations: {value: ["physicist", "inventor", "professor"], certainty: 0.7, cites: [{source: S1, locator: "physicist"}], how_known: "The article."}

contribution:
  primary_domain: engineering
  era_bucket: 20c_early
  fields: {value: ["rocketry", "liquid fuels", "high-altitude flight"], certainty: 0.7, cites: [{source: S1, locator: "1919"}, {source: S1, locator: "1935"}], how_known: "From the 1919 publication to the 1935 flight faster than sound. The coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "A Method of Reaching Extreme Altitudes", year: 1919, kind: work, lasting: "The article says this publication quietly ushered in the age of space exploration.", certainty: 0.7, cites: [{source: S1, locator: "1919"}], how_known: "The article. The paper was not opened."}
    - {value: "The first flight of a liquid-fueled rocket, 16 March 1926, near Auburn, Massachusetts", year: 1926, kind: invention, lasting: "The article says the world's first flight of a liquid-fueled rocket took place on that date.", certainty: 0.7, cites: [{source: S1, locator: "March 16, 1926"}], how_known: "The article. Coder's call: a rocket is a device (P33). The flight is not scored as a theory of a physical system."}
    - {value: "A liquid-fueled rocket flown faster than the speed of sound, 1935", year: 1935, kind: invention, lasting: "The article says that in 1935 he became the first man to shoot a liquid-fueled rocket faster than the speed of sound.", certainty: 0.7, cites: [{source: S1, locator: "1935"}], how_known: "The article."}
  evidence_of_impact:
    - {value: "The article says that since his death he has been acknowledged as the father of modern rocketry.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "father of modern rocketry"}], how_known: "The article."}
  major_works:
    - {value: "A Method of Reaching Extreme Altitudes", year: 1919, kind: paper or paper series, certainty: 0.7, cites: [{source: S1, locator: "1919"}], how_known: "The article. Not opened."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The liquid-fuel rocket flights are lasting original work. The article marks the later acknowledgment.", certainty: 0.7, cites: [{source: S1, locator: "father of modern rocketry"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Britannica article does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Worcester is the birthplace. The household is not described on the page used."}
  schooling:
    - {value: "Worcester Polytechnic Institute. Doctorate and teaching at Clark University from 1908.", stage: university, years: "to 1908 and after", certainty: 0.7, cites: [{source: S1, locator: "Worcester Polytechnic Institute"}, {source: S1, locator: "Clark University"}], how_known: "The article. The doctorate year is not separately dated on the page."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "The article says a childhood interest in things mechanical was heightened in 1898 by H. G. Wells's The War of the Worlds.", year: 1898, certainty: 0.7, cites: [{source: S1, locator: "1898"}], how_known: "The article."}
  key_early_reading:
    - {value: "H. G. Wells, The War of the Worlds, 1898.", certainty: 0.7, cites: [{source: S1, locator: "War of the Worlds"}], how_known: "The article."}
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Worcester"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1919-1935", certainty: 0.7, cites: [{source: S1, locator: "1919"}, {source: S1, locator: "1935"}], how_known: "From the 1919 publication to the 1935 flight faster than sound. The article says the Roswell experiments continued until the mid-1940s, and those later flights were not dated on the page, so the end year may be early. He died in 1945."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica Kids article. It does not give a sentence of his on God. A search of the Clark autobiography extract did not turn up the word God."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated on the pages used."}
    - {code: ATHE, reason: "Not stated."}
    - {code: DEISM, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Britannica Kids article and searched the Clark autobiography extract for God. No sentence of his on God was read. Wikipedia says he was raised Episcopalian and was not outwardly religious. That is not his sentence.", cites: [{source: S3, locator: "not outwardly religious"}]}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). Coder's call: he is an inventor under P33. The rocket is a device, and the listed flights are not scored as a theory of a physical system. No statement of his on whether events have exceptions was read. Alternative: if the 1919 paper is a result about rocket flight in the atmosphere, B would be 3 at 0.5 under P35. The paper was not opened, and the device rule was followed."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A, B, and the code stay unknown. The rocket was treated as a device under P33. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated on the page used."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1919-1935", certainty: 0.7, cites: [{source: S1, locator: "1919"}, {source: S1, locator: "1935"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 37, certainty: 0.7, cites: [{source: S1, locator: "1882"}, {source: S1, locator: "1919"}], how_known: "1919 minus 1882, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work is a machine whose flight depends on measured thrust and fuel.", certainty: 0.7, cites: [{source: S1, locator: "liquid-fueled rocket"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "Clark University"}], how_known: "The doctorate and the teaching are adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A rocket with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Wells novel is childhood reading. It is not a worldview score."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Britannica Kids article does not state an adult religious affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The article records ridicule of the rocket work. That is not a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Worcester Polytechnic Institute", role: "student", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Worcester Polytechnic Institute"}], how_known: "The article."}
  - {value: "Clark University", role: "doctorate, teaching, and rocket experiments from 1908", kind: university, years: "from 1908", certainty: 0.7, cites: [{source: S1, locator: "Clark University"}], how_known: "The article."}
  - {value: "Smithsonian Institution", role: "support for the experiments", kind: "patron or funder", certainty: 0.7, cites: [{source: S1, locator: "Smithsonian Institution"}], how_known: "The article."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 381"}], how_known: "The study roster."}
  controversies:
    - {value: "The article says he was ridiculed by the public and the press in his lifetime. That is not a worldview score.", certainty: 0.7, cites: [{source: S1, locator: "ridiculed"}], how_known: "The article."}
  data_quality_flags:
    - "Life facts rest on one Britannica students article."
    - "The death place was not on the page."
    - "The 1919 paper was not opened."
    - "The Clark autobiography extract was searched for God and was not used as a life source."
  open_questions:
    - "A sentence of his on God. That could score A."
    - "Open A Method of Reaching Extreme Altitudes. A result about flight might bear on the P33 call, and a sentence on exceptions could score B."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Robert H. Goddard.' Britannica Kids, Students. Born 5 October 1882, Worcester. Died 10 August 1945. A Method of Reaching Extreme Altitudes, 1919. Liquid-fuel flight, 16 March 1926. https://kids.britannica.com/students/article/Robert-H-Goddard/274583"
    url: "https://kids.britannica.com/students/article/Robert-H-Goddard/274583"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. One source for the life facts, so those stay at 0.7. Used for the life and the work. Not used for a worldview score."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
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
    type: tertiary
    kind: encyclopedia
    author: "Wikipedia contributors"
    citation: "Wikipedia. 'A Method of Reaching Extreme Altitudes,' personal life paragraph on Goddard, citing Lehman and Oliver. https://en.wikipedia.org/wiki/A_Method_of_Reaching_Extreme_Altitudes"
    url: "https://en.wikipedia.org/wiki/A_Method_of_Reaching_Extreme_Altitudes"
    accessed: 2026-12-31
    reliability_note: "A reference paragraph. The religious-view sentences are the article's. Not used to score an axis."
    source_quality: "reference entry"
    used_for: [worldview]
---

# Robert Goddard

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Robert Goddard was born on 5 October 1882 in Worcester and died on 10 August 1945 [S1]. A Method of Reaching Extreme Altitudes is 1919, and the first liquid-fuel flight is 1926 [S1]. No sentence of his on God was read. A is unknown. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Worcester, Clark University, Auburn, and Roswell [S1].

## Contribution and impact

The span used is 1919 to 1935. The coarse band is 20c_early.

## Childhood and education

Worcester Polytechnic Institute and Clark University [S1]. The household religion was not stated.

## Adult working worldview

No sentence of his on God was read. A is unknown. The rocket was treated as a device. B is unknown. He would not plot.

## Heritage (context only)

No heritage line was taken from the page used.

## Timing

He was 37 in 1919 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is a rocket [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. The 1919 paper.

## Research log

- 2026-12-26: Read the Britannica Kids students article. Searched the Clark autobiography extract for God and did not find the word. The 1919 paper was not opened.
- 2026-12-31: Read the Wikipedia personal-life paragraph and Rhodes's essay. No sentence of his on God. A stays UNKNOWN.
