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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Deutsche Biographie, Baltic Worlds, and the Munck interview. A BELOW_THRESHOLD: he says he revolted against Catholicism and did not share ardent Catholicism. That is a departure from a church, not a locus. B UNKNOWN: the listed work is political science. Would not plot. Draft, not reviewed."}

identity:
  id: przeworski-adam
  display_name: "Adam Przeworski"
  roster:
    canonical_name: "Adam Przeworski"
    rank: 419
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: political science
    field_bucket: social science
  full_name: {value: "Adam Przeworski", certainty: 1.0, cites: [{source: S1, locator: "Adam Przeworski"}, {source: S2, locator: "Adam Przeworski"}], how_known: "Deutsche Biographie and Baltic Worlds agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1940-05-05", certainty: 0.7, cites: [{source: S1, locator: "1940-05-05"}], how_known: "Deutsche Biographie. One source. The Munck interview says May of 1940."}
    place: {value: "Warsaw, Poland", modern_name: "Warsaw, Poland", polity_then: "German-occupied Poland", certainty: 1.0, cites: [{source: S1, locator: "Warschau"}, {source: S2, locator: "Warsaw"}], how_known: "Deutsche Biographie and Baltic Worlds agree."}
  death:
    date: {value: UNKNOWN, how_known: "Deutsche Biographie gives no death date. Baltic Worlds describes a living professor. Living as of 2026-12-26."}
    place: {value: UNKNOWN, how_known: "Not applicable while living, on the pages used."}
  first_lasting_contribution_year: {value: 1970, certainty: 0.7, cites: [{source: S3, locator: "1970"}], how_known: "The Logic of Comparative Social Inquiry, with Henry Teune, 1970. The Munck interview footnote. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S3, locator: "1970"}], how_known: "1970 is in this bucket (P2)."}
  region_of_birth: {value: "Eastern Europe", certainty: 1.0, cites: [{source: S1, locator: "Warschau"}, {source: S2, locator: "Poland"}], how_known: "Poland is Eastern Europe."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "New York University"}], how_known: "The later post is at NYU. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "He"}], how_known: "Baltic Worlds uses he."}
  languages_of_work: {value: [English, Polish], certainty: 0.5, cites: [{source: S3, locator: "Polish is my native language"}], how_known: "The interview. The books named are in English. Held at 0.5."}
  occupations: {value: ["political scientist"], certainty: 0.7, cites: [{source: S2, locator: "professor"}], how_known: "Baltic Worlds."}

contribution:
  primary_domain: politics_statecraft
  era_bucket: 20c_late
  fields: {value: ["comparative politics", "democracy", "social democracy"], certainty: 0.7, cites: [{source: S3, locator: "1985"}, {source: S2, locator: "Democracy and the Market"}], how_known: "From Capitalism and Social Democracy to Democracy and the Market. The window sits in 20c_late."}
  lasting_original_contributions:
    - {value: "The Logic of Comparative Social Inquiry, with Henry Teune", year: 1970, kind: work, lasting: "The Munck interview footnote names the book.", certainty: 0.7, cites: [{source: S3, locator: "1970"}], how_known: "The Munck interview. The book was not opened."}
    - {value: "Capitalism and Social Democracy", year: 1985, kind: work, lasting: "The Munck interview footnote dates the book 1985.", certainty: 0.7, cites: [{source: S3, locator: "1985"}], how_known: "The Munck interview. The book was not opened."}
    - {value: "Democracy and the Market", year: 1991, kind: work, lasting: "Cambridge University Press dates the book 26 July 1991.", certainty: 0.7, cites: [{source: S4, locator: "1991"}], how_known: "The publisher page. The book was not opened."}
  evidence_of_impact:
    - {value: "Johan Skytte Prize, 2010.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "Skytte Prize"}], how_known: "Baltic Worlds."}
  major_works:
    - {value: "Capitalism and Social Democracy", year: 1985, kind: book, certainty: 0.7, cites: [{source: S3, locator: "1985"}], how_known: "The Munck interview."}
    - {value: "Democracy and the Market", year: 1991, kind: book, certainty: 0.7, cites: [{source: S4, locator: "1991"}], how_known: "Cambridge University Press."}
  honours:
    - {value: "Johan Skytte Prize in political science, 2010.", certainty: 0.7, cites: [{source: S2, locator: "Skytte Prize"}], how_known: "Baltic Worlds."}
  definition_fit: {value: "clearly meets", rationale: "Capitalism and Social Democracy and Democracy and the Market are lasting original work in political science.", certainty: 0.7, cites: [{source: S2, locator: "major works"}], how_known: "Baltic Worlds."}

childhood:
  family_religion: {value: "He says he was brought up as a Catholic.", certainty: 0.7, cites: [{source: S3, locator: "brought up as a Catholic"}], how_known: "The Munck interview. One source."}
  family_religious_practice: {value: UNKNOWN, how_known: "The interview names the upbringing. It does not describe household practice."}
  parents_and_household:
    - {value: "Both parents were physicians. The father was killed at Katyn about the time he was born.", certainty: 0.7, cites: [{source: S3, locator: "physicians"}], how_known: "The Munck interview."}
  household_circumstances: {value: UNKNOWN, how_known: "The interview describes the wartime household only in outline."}
  schooling:
    - {value: "University of Warsaw, from 1957, philosophy, then an M.A. Baltic Worlds dates the Warsaw graduation 1961.", stage: university, years: "1957-1961", certainty: 0.5, cites: [{source: S3, locator: "1957"}, {source: S2, locator: "1961"}], how_known: "The two pages cover different ends of the Warsaw years. Held at 0.5."}
    - {value: "Northwestern University, Ph.D., 1966.", stage: university, years: "to 1966", certainty: 0.7, cites: [{source: S2, locator: "1966"}], how_known: "Baltic Worlds."}
  early_mathematics: {value: "advanced mathematics", certainty: 0.7, cites: [{source: S3, locator: "mathematical logic"}], how_known: "He says that as a seventeen-year-old student in Poland he had two years of mathematical logic. The Munck interview."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [Polish], certainty: 0.7, cites: [{source: S3, locator: "native language"}], how_known: "The Munck interview."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1970-1991", certainty: 0.7, cites: [{source: S3, locator: "1970"}, {source: S4, locator: "1991"}], how_known: "From The Logic of Comparative Social Inquiry to Democracy and the Market."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how political science stands to religion. He says he has no methodological religion. That is a figure for method."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "He says he revolted against Catholicism at a young age, and that he shared neither the ardent Catholicism nor the nationalism of his compatriots. That is a departure from a church and a culture. It does not deny God, and it does not suspend judgment in so many words. The code stays below the bar.", note: "ATHE was considered. The revolt sentence is why it was not scored."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The Catholic upbringing. He says he revolted against it. Not the adult code."}
    - {code: ATHE, reason: "The revolt against Catholicism. Not stated as a denial of God."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "He says he revolted against Catholicism, and that he did not share ardent Catholicism. He does not say where God is, or that there is no God. The evidence stays below the bar.", note: "The Munck sentence and the Baltic Worlds sentence were the passages checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of political science. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19).", note: "A stays below the bar. He would not plot."}
  statements:
    - text: "I was brought up as a Catholic, but at a very young age I revolted against both Catholicism and Polish nationalism."
      cites: [{source: S3, locator: "revolted against"}]
      date: "2003-02-24"
      context: "Interview with Gerardo Munck in New York, on growing up in Poland."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "Read in the NYU-hosted PDF of the interview. The sentence is a revolt against a church. It is why A stays below the bar."
    - text: "I shared neither the ardent Catholicism nor the nationalism of my compatriots."
      cites: [{source: S2, locator: "ardent Catholicism"}]
      date: "2011"
      context: "Baltic Worlds interview, answered by mail around the 2010 Skytte Prize."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "The sentence declines a shared Catholicism. It does not place or deny God."
  changes_over_life:
    - {value: "Brought up Catholic. He says he revolted against Catholicism at a very young age.", certainty: 0.7, cites: [{source: S3, locator: "very young age"}], how_known: "The Munck interview."}
  coder_notes: "Coder's call: A stays below the bar. A revolt against Catholicism is not a locus. Coder's call: B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born in Warsaw.", certainty: 0.7, cites: [{source: S2, locator: "Warsaw"}], how_known: "Baltic Worlds. Context only."}
  religious_heritage_by_birth: {value: "Catholic upbringing", certainty: 0.7, cites: [{source: S3, locator: "brought up as a Catholic"}], how_known: "The Munck interview. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Catholic upbringing is stated. A baptism is not."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1970-1991", certainty: 0.7, cites: [{source: S3, locator: "1970"}, {source: S4, locator: "1991"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 30, certainty: 0.7, cites: [{source: S1, locator: "1940"}, {source: S3, locator: "1970"}], how_known: "1970 minus 1940."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar and B is unknown.", certainty: 0.7, cites: [{source: S3, locator: "revolted against"}], how_known: "The pages read."}
  worldview_during_major_work: {value: BELOW_THRESHOLD, how_known: "The revolt sentences do not place or deny God."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is political science.", certainty: 0.7, cites: [{source: S2, locator: "political science"}], how_known: "Baltic Worlds. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S3, locator: "mathematical logic"}], how_known: "The logic training is stated. Lane B does not treat that as the geometric form. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S3, locator: "Catholic"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A political scientist whose locus stays below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The interviews are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: none_stated
    detail: "He says he revolted against Catholicism. The pages used do not name a later church."
    cites: [{source: S3, locator: "revolted against"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is none_stated, so there is nothing to compare."

institutions:
  - {value: "University of Warsaw", role: "student", kind: university, years: "from 1957", certainty: 0.7, cites: [{source: S3, locator: "University of Warsaw"}], how_known: "The Munck interview."}
  - {value: "Northwestern University", role: "student", kind: university, years: "to 1966", certainty: 0.7, cites: [{source: S2, locator: "Northwestern"}], how_known: "Baltic Worlds."}
  - {value: "University of Chicago", role: "professor", kind: university, certainty: 0.7, cites: [{source: S2, locator: "University of Chicago"}], how_known: "Baltic Worlds."}
  - {value: "New York University", role: "professor", kind: university, certainty: 0.7, cites: [{source: S2, locator: "New York University"}], how_known: "Baltic Worlds."}
collaborators:
  - {value: "Henry Teune", relation: collaborator, certainty: 0.7, cites: [{source: S3, locator: "Henry Teune"}], how_known: "The Munck interview footnote."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 419"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Munck interview says he entered Warsaw in 1957. Baltic Worlds says he graduated in 1961."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."
    - "A sentence of his on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Deutsche Biographie"
    citation: "Deutsche Biographie. 'Przeworski, Adam.' Dates of life 1940-05-05. Place of birth Warschau. https://www.deutsche-biographie.de/124178936.html?language=en"
    url: "https://www.deutsche-biographie.de/124178936.html?language=en"
    accessed: 2026-12-26
    reliability_note: "A biographical index entry. Used for the birth date and place."
    source_quality: "reference entry"
    used_for: [identity, basics]
  - id: S2
    type: secondary
    kind: other
    author: "Anders Mellbourn"
    citation: "Baltic Worlds. 'An Hour with Adam Przeworski.' 11 January 2011. Born 1940, Warsaw. Warsaw University, 1961. Ph.D. Northwestern, 1966. Chicago, then NYU. Skytte Prize, 2010. He says he shared neither the ardent Catholicism nor the nationalism of his compatriots. https://balticworlds.com/with-adam-przeworski/"
    url: "https://balticworlds.com/with-adam-przeworski/"
    accessed: 2026-12-26
    reliability_note: "A signed interview. Used for the career and the Catholicism sentence."
    source_quality: "newspaper interview"
    used_for: [identity, basics, contribution, childhood, worldview, institutions]
  - id: S3
    type: primary
    kind: other
    author: "Adam Przeworski, interviewed by Gerardo L. Munck"
    citation: "Gerardo L. Munck. Interview with Adam Przeworski. 24 February 2003. Born May 1940. Parents physicians. University of Warsaw, 1957. Brought up Catholic; revolted against Catholicism. The Logic of Comparative Social Inquiry, 1970. Capitalism and Social Democracy, 1985. https://as.nyu.edu/content/dam/nyu-as/faculty/documents/munck.pdf"
    url: "https://as.nyu.edu/content/dam/nyu-as/faculty/documents/munck.pdf"
    accessed: 2026-12-26
    reliability_note: "An interview PDF hosted by NYU. Used for the Catholic upbringing, the revolt sentence, and the book dates in the footnotes."
    source_quality: "primary / own words"
    used_for: [basics, contribution, childhood, worldview, timing, heritage]
  - id: S4
    type: secondary
    kind: institutional page
    author: "Cambridge University Press"
    citation: "Cambridge University Press. Democracy and the Market. Publication date 26 July 1991. Adam Przeworski, University of Chicago. https://www.cambridge.org/core/books/democracy-and-the-market/8BB2B73D2DBB302B681B61D622F9B4BB"
    url: "https://www.cambridge.org/core/books/democracy-and-the-market/8BB2B73D2DBB302B681B61D622F9B4BB"
    accessed: 2026-12-26
    reliability_note: "The publisher page. Used for the 1991 date."
    source_quality: "other"
    used_for: [contribution, timing]
  - id: S5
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

# Adam Przeworski

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Adam Przeworski was born on 5 May 1940 in Warsaw [S1][S2]. The Logic of Comparative Social Inquiry appeared in 1970 [S3]. He says he revolted against Catholicism [S3]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Warsaw, Northwestern, Chicago, and NYU [S2][S3].

## Contribution and impact

The span used is 1970-1991. The coarse band is 20c_late.

## Childhood and education

He says he was brought up as a Catholic [S3]. Warsaw, then Northwestern [S2][S3].

## Adult working worldview

He says he revolted against Catholicism [S3]. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

The Catholic upbringing is the heritage line [S3]. Context only.

## Timing

The age at the first lasting work is 30. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is political science [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. A sentence on whether events have exceptions.

## Research log

- 2026-12-26: Read Deutsche Biographie, Baltic Worlds, the Munck interview, and the Cambridge page.
