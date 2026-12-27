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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from two Encyclopedia.com articles. A UNKNOWN: the early books study other people's proofs of God. B UNKNOWN: the listed work is history of science. Would not plot. Draft, not reviewed."}

identity:
  id: koyre-alexander
  display_name: "Alexander Koyre"
  roster:
    canonical_name: "Alexander Koyre"
    rank: 444
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-history
    field_bucket: history
  full_name: {value: "Alexandre Koyré", certainty: 1.0, cites: [{source: S1, locator: "Koyré"}, {source: S2, locator: "Alexandre Koyré"}], how_known: "The two Encyclopedia.com articles agree on the French form. The roster uses Alexander Koyre."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases:
    - {name: "Alexandre Koyré", kind: other, cites: [{source: S2, locator: "Alexandre Koyré"}]}

basics:
  birth:
    date: {value: "1892-08-29", certainty: 0.7, cites: [{source: S1, locator: "29 August 1892"}], how_known: "The Dictionary of Scientific Biography article on Encyclopedia.com. One source. The Belaval article gives the year only."}
    place: {value: "Taganrog, Russia", modern_name: "Taganrog, Russia", polity_then: "Russian Empire", certainty: 1.0, cites: [{source: S1, locator: "Taganrog"}, {source: S2, locator: "Taganrog"}], how_known: "The two Encyclopedia.com articles agree."}
  death:
    date: {value: "1964-04-28", certainty: 0.7, cites: [{source: S1, locator: "28 April 1964"}], how_known: "The Dictionary of Scientific Biography article. One source. The Belaval article gives the year only."}
    place: {value: "Paris, France", modern_name: "Paris, France", certainty: 0.7, cites: [{source: S1, locator: "Paris"}], how_known: "The Dictionary of Scientific Biography article. One source."}
  first_lasting_contribution_year: {value: 1922, certainty: 0.7, cites: [{source: S2, locator: "1922"}], how_known: "Essai sur l'idée de Dieu et les preuves de son existence chez Descartes, 1922. Belaval. The Dictionary article also dates a Zeno essay to 1922."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S2, locator: "1922"}], how_known: "1922 is in this bucket (P2)."}
  region_of_birth: {value: "Eastern Europe", certainty: 1.0, cites: [{source: S1, locator: "Russia"}, {source: S2, locator: "Russia"}], how_known: "Taganrog is in Russia. Russia is Eastern Europe on the study table."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S2, locator: "Paris"}], how_known: "The long post is in Paris. France is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "his"}], how_known: "Belaval uses his."}
  languages_of_work: {value: [French, English], certainty: 0.5, cites: [{source: S2, locator: "Études galiléennes"}, {source: S2, locator: "From the Closed World"}], how_known: "The books named are in French and English. Held at 0.5."}
  occupations: {value: ["historian of science", "philosopher"], certainty: 0.7, cites: [{source: S2, locator: "historian of science"}], how_known: "Belaval."}

contribution:
  primary_domain: history
  era_bucket: 20c_early
  fields: {value: ["history of science", "Galileo", "history of religious thought"], certainty: 0.7, cites: [{source: S2, locator: "1922"}, {source: S2, locator: "1957"}], how_known: "From the Descartes essay to From the Closed World to the Infinite Universe. The landmark Études galiléennes is 1939, so the coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "Essai sur l'idée de Dieu et les preuves de son existence chez Descartes", year: 1922, kind: work, lasting: "Belaval names the thesis. The Dictionary article calls the first books theological.", certainty: 0.7, cites: [{source: S2, locator: "1922"}], how_known: "Belaval. The book was not opened."}
    - {value: "Études galiléennes", year: 1939, kind: work, lasting: "Belaval says 1939 is a crucial date for the history of science. The Dictionary article says the book appeared in April 1940.", certainty: 0.5, cites: [{source: S2, locator: "1939"}, {source: S1, locator: "April 1940"}], how_known: "The two articles disagree on the publication year. Held at 0.5."}
    - {value: "From the Closed World to the Infinite Universe", year: 1957, kind: work, lasting: "Belaval lists the book.", certainty: 0.7, cites: [{source: S2, locator: "1957"}], how_known: "Belaval. The book was not opened."}
  evidence_of_impact: []
  major_works:
    - {value: "Études galiléennes", year: 1939, kind: book, certainty: 0.5, cites: [{source: S2, locator: "1939"}], how_known: "Belaval. The Dictionary article says April 1940."}
    - {value: "From the Closed World to the Infinite Universe", year: 1957, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1957"}], how_known: "Belaval."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Études galiléennes and From the Closed World to the Infinite Universe are lasting original work in the history of science.", certainty: 0.7, cites: [{source: S2, locator: "crucial"}], how_known: "Belaval."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father an industrialist with interests in the Baku oil fields, on Belaval. The Dictionary article says the father, Vladimir, was an importer and an investor in the Baku oil fields.", certainty: 0.5, cites: [{source: S2, locator: "industrialist"}, {source: S1, locator: "Vladimir"}], how_known: "The two articles word the father's trade differently. Held at 0.5."}
  household_circumstances: {value: "Belaval says the family was well-to-do.", certainty: 0.7, cites: [{source: S2, locator: "well-to-do"}], how_known: "Belaval."}
  schooling:
    - {value: "Secondary school at Tiflis and Rostov-on-Don.", stage: grammar or secondary school, certainty: 0.7, cites: [{source: S2, locator: "Rostov-on-Don"}], how_known: "Belaval."}
    - {value: "Göttingen, from 1908, with Husserl and Hilbert.", stage: university, years: "1908-1911", certainty: 0.7, cites: [{source: S2, locator: "Göttingen"}], how_known: "Belaval."}
    - {value: "Paris, under Bergson, Picavet, and Brunschvicg.", stage: university, certainty: 0.7, cites: [{source: S2, locator: "Paris"}], how_known: "Belaval."}
  early_mathematics: {value: "advanced mathematics", certainty: 0.7, cites: [{source: S1, locator: "Hilbert"}], how_known: "The Dictionary article says he attended Hilbert's lectures in higher mathematics."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1922-1957", certainty: 0.7, cites: [{source: S2, locator: "1922"}, {source: S2, locator: "1957"}], how_known: "From the Descartes essay to From the Closed World to the Infinite Universe."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how science stands to religion. The Dictionary article says he studied science and faith in the sixteenth century. That is his subject."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened. The early books study Descartes, Anselm, and Boehme.", note: "A book on proofs of God's existence is a study of those authors."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated as his own confession."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God. The theological books are about other writers."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of history of science. No sentence of his on whether events have exceptions was read. Belaval's Platonism is a scholar's account of his method, not a scored statement about exceptions."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. The books on God are studies of other writers. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born in Taganrog, Russia.", certainty: 0.7, cites: [{source: S2, locator: "Taganrog"}], how_known: "Belaval. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated on the pages used."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1922-1957", certainty: 0.7, cites: [{source: S2, locator: "1922"}, {source: S2, locator: "1957"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 30, certainty: 0.7, cites: [{source: S1, locator: "1892"}, {source: S2, locator: "1922"}], how_known: "1922 minus 1892."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S2, locator: "Descartes"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history of science.", certainty: 0.7, cites: [{source: S2, locator: "historian of science"}], how_known: "Belaval. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Hilbert"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S2, locator: "Dieu"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The encyclopedia articles are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "University of Göttingen", role: "student", kind: university, years: "1908-1911", certainty: 0.7, cites: [{source: S2, locator: "Göttingen"}], how_known: "Belaval."}
  - {value: "École Pratique des Hautes Études", role: "instructor, then director of studies", kind: university, certainty: 0.7, cites: [{source: S2, locator: "École Pratique"}], how_known: "Belaval."}
  - {value: "Institute for Advanced Study, Princeton", role: "member from 1956", kind: "research institute", years: "from 1956", certainty: 0.7, cites: [{source: S2, locator: "1956"}], how_known: "Belaval."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 444"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Belaval dates Études galiléennes 1939. The Dictionary article says the title page gives 1939 and the book appeared in April 1940."
    - "The father's trade is worded differently in the two articles."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."
    - "The publication year of Études galiléennes."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Dictionary of Scientific Biography, via Encyclopedia.com"
    citation: "Encyclopedia.com. 'Koyré, Alexandre.' Born Taganrog, 29 August 1892. Died Paris, 28 April 1964. Études galiléennes title page 1939, appeared April 1940. https://www.encyclopedia.com/people/social-sciences-and-law/sociology-biographies/alexandre-koyre"
    url: "https://www.encyclopedia.com/people/social-sciences-and-law/sociology-biographies/alexandre-koyre"
    accessed: 2026-12-26
    reliability_note: "A signed reference article. Used for the full dates and the publication note."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Yvon Belaval"
    citation: "International Encyclopedia of the Social Sciences, via Encyclopedia.com. 'Koyré, Alexandre.' Born Taganrog. Died 1964. Descartes essay, 1922. Études galiléennes, 1939. From the Closed World to the Infinite Universe, 1957. https://www.encyclopedia.com/index.php/social-sciences/applied-and-social-sciences-magazines/koyre-alexandre"
    url: "https://www.encyclopedia.com/index.php/social-sciences/applied-and-social-sciences-magazines/koyre-alexandre"
    accessed: 2026-12-26
    reliability_note: "A signed encyclopedia article. Used for the career and the books."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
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

# Alexander Koyre

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alexandre Koyré was born on 29 August 1892 in Taganrog and died on 28 April 1964 in Paris [S1][S2]. The Descartes essay appeared in 1922 [S2]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Göttingen, Paris, Cairo, and Princeton [S2].

## Contribution and impact

The span used is 1922-1957. The coarse band is 20c_early.

## Childhood and education

Tiflis, Rostov, Göttingen, and Paris [S1][S2].

## Adult working worldview

The early books study other people's proofs of God [S2]. A and B are unknown. He would not plot.

## Heritage (context only)

The pages used do not settle a religious heritage line.

## Timing

The age at the first lasting work is 30. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history of science [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. The year of Études galiléennes.

## Research log

- 2026-12-26: Read the two Encyclopedia.com articles.
