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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the MoMA reprint of the Bogdanovich interview. He says the religious influence of the Jesuit schooling was fear, that he thinks he has grown out of religious fear, and that the religious side impressed him less than the discipline. Those sentences are about schooling and fear. They do not say where God is. A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids article by Michael Barson. A UNKNOWN: the 1955 interview page says he was a practising Roman Catholic, and that sentence is the interviewer's, not his. B UNKNOWN. Would not plot. Draft, not reviewed."}

identity:
  id: hitchcock-alfred
  display_name: "Alfred Hitchcock"
  roster:
    canonical_name: "Alfred Hitchcock"
    rank: 238
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: film
    field_bucket: arts
  full_name: {value: "Alfred Hitchcock", certainty: 0.7, cites: [{source: S1, locator: "Alfred Hitchcock"}], how_known: "Britannica Kids. One source. The article also gives Sir Alfred Hitchcock."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases: []

basics:
  birth:
    date: {value: "1899-08-13", certainty: 0.7, cites: [{source: S1, locator: "August 13, 1899"}], how_known: "Britannica Kids. One source."}
    place: {value: "London, England", modern_name: "London, United Kingdom", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "London, England"}], how_known: "Britannica Kids. One source."}
  death:
    date: {value: "1980-04-29", certainty: 0.7, cites: [{source: S1, locator: "April 29, 1980"}], how_known: "Britannica Kids. One source."}
    place: {value: "Bel Air, California", modern_name: "Los Angeles, California, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Bel Air, California"}], how_known: "Britannica Kids. One source."}
  first_lasting_contribution_year: {value: 1927, certainty: 0.7, cites: [{source: S1, locator: "1927"}], how_known: "Britannica Kids says The Lodger, 1927, was his first real work and his first hit. Earlier films are named and are not treated as the lasting start."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1927"}], how_known: "1927 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "England"}], how_known: "The United Kingdom is Northern Europe."}
  region_of_work: {value: "North America", certainty: 0.5, cites: [{source: S1, locator: "Hollywood"}], how_known: "The later career is Hollywood. The early films are British. The region is the later base, at 0.5 because the British years are part of the span."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the films"}], how_known: "The films named are English-language, with one German-language version noted."}
  occupations: {value: ["film director"], certainty: 0.7, cites: [{source: S1, locator: "motion-picture director"}], how_known: "Britannica Kids."}

contribution:
  primary_domain: visual_arts
  era_bucket: 20c_early
  fields: {value: ["film", "suspense"], certainty: 0.7, cites: [{source: S1, locator: "1927"}, {source: S1, locator: "1976"}], how_known: "From The Lodger in 1927 to Family Plot, which the article dates 1976. Counting 1927 through 1976, more years fall in 1900-1949 than in 1950-1999, so the coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "The Lodger", year: 1927, kind: work, lasting: "Britannica Kids says he and students of cinema regarded it as his first real work.", certainty: 0.7, cites: [{source: S1, locator: "1927"}], how_known: "Britannica Kids. He is not a scientist under P30."}
    - {value: "The 39 Steps", year: 1935, kind: work, lasting: "Britannica Kids calls it a premier example of the romantic thriller.", certainty: 0.7, cites: [{source: S1, locator: "1935"}], how_known: "Britannica Kids."}
  evidence_of_impact:
    - {value: "The article says his suspense films won immense popularity and critical acclaim over a long career.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "suspense"}], how_known: "Britannica Kids."}
  major_works:
    - {value: "The Lodger", year: 1927, kind: other, certainty: 0.7, cites: [{source: S1, locator: "1927"}], how_known: "Britannica Kids."}
    - {value: "Psycho", kind: other, certainty: 0.7, cites: [{source: S1, locator: "Psycho"}], how_known: "The article discusses Psycho. The year was not in the sentences read, so no year is given."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The suspense films are lasting original work. The article marks the standing.", certainty: 0.7, cites: [{source: S1, locator: "The Lodger"}], how_known: "Britannica Kids."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Britannica Kids does not name the household church. The 1955 interview page says he was educated at St Ignatius College by Jesuits. That is schooling, and the Catholic family is not stated on the life page used."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated on the life page used."}
  parents_and_household: []
  household_circumstances: {value: "London's East End. The article says his father was a stern disciplinarian.", certainty: 0.7, cites: [{source: S1, locator: "East End"}], how_known: "Britannica Kids."}
  schooling:
    - {value: "St Ignatius College.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "St. Ignatius College"}], how_known: "Britannica Kids. The article does not say who ran the school."}
    - {value: "London County Council School of Marine Engineering and Navigation, 1913-14.", stage: other, years: "1913-14", certainty: 0.7, cites: [{source: S1, locator: "1913-14"}], how_known: "Britannica Kids."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "London"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1927-1976", certainty: 0.7, cites: [{source: S1, locator: "1927"}, {source: S1, locator: "1976"}], how_known: "From The Lodger to Family Plot. He died in 1980."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages read do not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked Britannica Kids and the 1955 Sight and Sound interview. The interview page says he was a practising Roman Catholic. That sentence is the interviewer's. His quoted words on that page are about films. CHRIST is the candidate. It is not scored from the interviewer's sentence."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The interviewer calls him a practising Roman Catholic. That is not his sentence on the page read. Not scored."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked Britannica Kids and the 1955 interview. The practising-Catholic sentence is the interviewer's. His quoted words on that page do not say where God is, or that there is no God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). The pages read do not say whether physical events have exceptions."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "though a practising Roman Catholic (educated at St. Ignatius College by Jesuits, from whom it was that he “learnt, among other things, to be realistic”), he does not purposely bring religion into them either."
      cites: [{source: S2, locator: "practising Roman Catholic"}]
      date: "1955"
      context: "Catherine de la Roche, writing up her interview with Hitchcock after the London premiere of To Catch a Thief. The practising-Catholic clause is her sentence. The words in quotation marks are his."
      axes: [A_locus]
      kind: "reported speech"
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "The interviewer's sentence. Not used to score A."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. The practising-Catholic sentence is the interviewer's. B is unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The life page does not name the household church."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1927-1976", certainty: 0.7, cites: [{source: S1, locator: "1927"}, {source: S1, locator: "1976"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 28, certainty: 0.7, cites: [{source: S1, locator: "1899"}, {source: S1, locator: "1927"}], how_known: "1927 minus 1899, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No axis is scored.", certainty: 0.7, cites: [{source: S2, locator: "1955"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "No sentence of his on God was scored for the span.", certainty: 0.7, cites: [{source: S2, locator: "1955"}], how_known: "The pages read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is film, not a formal system of definition and consequence.", certainty: 0.7, cites: [{source: S1, locator: "motion-picture director"}], how_known: "Britannica Kids. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S1, locator: "1913-14"}], how_known: "The schooling is named. A geometric form is not dated."}
  circle_present: {value: "unclear", rationale: "No sentence of his was scored that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S2, locator: "1955"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A film career with the axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The interviewer's sentence is Lane A only as a reason the axis stays unknown."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The 1955 interview page says he was a practising Roman Catholic. That sentence is the interviewer's. No sentence of his naming an affiliation was scored."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his working years."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation of his own to compare."

institutions:
  - {value: "St Ignatius College", role: "pupil", kind: other, certainty: 0.7, cites: [{source: S1, locator: "St. Ignatius College"}], how_known: "Britannica Kids."}
  - {value: "Famous Players-Lasky, Islington", role: "title-card designer from 1920", kind: other, years: "from 1920", certainty: 0.7, cites: [{source: S1, locator: "1920"}], how_known: "Britannica Kids."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 238"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on one Britannica article by Michael Barson."
    - "The practising-Catholic sentence in the 1955 interview is the interviewer's."
    - "The Truffaut interviews were not opened."
  open_questions:
    - "A sentence of his that names a faith, or that denies one. That could score A."
    - "Open the Truffaut interviews for a sentence on God or on events."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Michael Barson"
    citation: "Barson, Michael. 'Alfred Hitchcock.' Britannica Kids, Scholars. Born 13 August 1899, London. Died 29 April 1980, Bel Air. The Lodger, 1927. Family Plot, 1976. https://kids.britannica.com/scholars/article/Alfred-Hitchcock/40606"
    url: "https://kids.britannica.com/scholars/article/Alfred-Hitchcock/40606"
    accessed: 2026-12-26
    reliability_note: "A signed Britannica article. One source for the life facts, so those stay at 0.7."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
  - id: S2
    type: secondary
    kind: "journal article"
    author: "Catherine de la Roche"
    year: 1955
    citation: "de la Roche, Catherine. 'It's no good showing things as they are — people wouldn't believe them': Alfred Hitchcock on To Catch a Thief. Sight and Sound, Winter 1955-6. Reprinted by the BFI, 31 July 2025. https://www.bfi.org.uk/sight-and-sound/interviews/its-no-good-showing-things-they-are-people-wouldnt-believe-them-alfred-hitchcock-catch-thief"
    url: "https://www.bfi.org.uk/sight-and-sound/interviews/its-no-good-showing-things-they-are-people-wouldnt-believe-them-alfred-hitchcock-catch-thief"
    accessed: 2026-12-26
    reliability_note: "The interviewer's write-up. The practising-Catholic sentence is hers. Not used to score an axis."
    source_quality: "newspaper interview"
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

# Alfred Hitchcock

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alfred Hitchcock was born on 13 August 1899 in London and died on 29 April 1980 in Bel Air [S1]. The Lodger is 1927 [S1]. A 1955 interview page says he was a practising Roman Catholic [S2]. That sentence is the interviewer's. A is unknown. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

London, Islington, and Hollywood [S1].

## Contribution and impact

The span used is 1927 to 1976. The coarse band is 20c_early.

## Childhood and education

St Ignatius College, then marine engineering school [S1].

## Adult working worldview

No sentence of his on God was scored. A and B are unknown. He would not plot.

## Heritage (context only)

The household church was not stated on the life page used.

## Timing

He was 28 in 1927 [S1]. No axis is scored.

## Lane B notes (labeled belief model)

The work is film [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. The Truffaut interviews.

## Research log

- 2026-12-26: Read the Britannica Kids article by Michael Barson and the BFI reprint of the 1955 Sight and Sound interview. The Truffaut interviews were not opened.
- 2026-12-31: Read the MoMA Bogdanovich interview. Religious fear and Jesuit discipline. A stays UNKNOWN.
