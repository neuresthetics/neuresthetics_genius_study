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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the National Academy memoir, the Encyclopedia.com article, and the American Antiquity memoir. A BELOW_THRESHOLD: a friend reports that he called confused thinking about religion a bar to progress. That is reported speech. B UNKNOWN. Would not plot. Draft, not reviewed."}

identity:
  id: kroeber-alfred
  display_name: "Alfred Kroeber"
  roster:
    canonical_name: "Alfred Kroeber"
    rank: 448
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: anthropology
    field_bucket: social science
  full_name: {value: "Alfred Louis Kroeber", certainty: 1.0, cites: [{source: S1, locator: "Alfred Kroeber"}, {source: S2, locator: "Alfred Louis Kroeber"}], how_known: "The National Academy memoir and Encyclopedia.com agree on the name. The Academy title uses Alfred Kroeber."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases: []

basics:
  birth:
    date: {value: "1876-06-11", certainty: 1.0, cites: [{source: S1, locator: "June 11, 1876"}, {source: S3, locator: "June 11, 1876"}], how_known: "The National Academy memoir and the American Antiquity memoir agree."}
    place: {value: "Hoboken, New Jersey", modern_name: "Hoboken, New Jersey, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "Hoboken"}, {source: S3, locator: "Hoboken"}], how_known: "The two memoirs agree."}
  death:
    date: {value: "1960-10-05", certainty: 1.0, cites: [{source: S1, locator: "October 5, 1960"}, {source: S3, locator: "October 5, 1960"}], how_known: "The two memoirs agree."}
    place: {value: "Paris", modern_name: "Paris, France", certainty: 1.0, cites: [{source: S2, locator: "Paris"}, {source: S3, locator: "Paris"}], how_known: "Encyclopedia.com and the American Antiquity memoir agree."}
  first_lasting_contribution_year: {value: 1925, certainty: 0.7, cites: [{source: S1, locator: "1925"}], how_known: "Handbook of the Indians of California, 1925. The National Academy memoir. One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1925"}], how_known: "1925 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "New Jersey"}, {source: S3, locator: "New Jersey"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Berkeley"}], how_known: "The long post is at Berkeley. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S3, locator: "He"}], how_known: "The American Antiquity memoir uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S2, locator: "Handbook of the Indians of California"}], how_known: "The books named are in English."}
  occupations: {value: ["anthropologist"], certainty: 0.7, cites: [{source: S2, locator: "anthropology"}], how_known: "Encyclopedia.com."}

contribution:
  primary_domain: anthropology
  era_bucket: 20c_early
  fields: {value: ["California ethnology", "culture", "linguistics"], certainty: 0.7, cites: [{source: S1, locator: "1925"}, {source: S2, locator: "1939"}], how_known: "From the Handbook to Cultural and Natural Areas of Native North America. The window 1925-1939 sits in 20c_early."}
  lasting_original_contributions:
    - {value: "Handbook of the Indians of California", year: 1925, kind: work, lasting: "The National Academy memoir calls it one of his greatest works.", certainty: 0.7, cites: [{source: S1, locator: "1925"}], how_known: "The memoir. The book was not opened."}
    - {value: "Cultural and Natural Areas of Native North America", year: 1939, kind: work, lasting: "Encyclopedia.com says the book develops the culture area concept.", certainty: 0.7, cites: [{source: S2, locator: "1939"}], how_known: "Encyclopedia.com. The book was not opened."}
  evidence_of_impact: []
  major_works:
    - {value: "Handbook of the Indians of California", year: 1925, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1925"}], how_known: "The National Academy memoir."}
    - {value: "Cultural and Natural Areas of Native North America", year: 1939, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1939"}], how_known: "Encyclopedia.com."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Handbook and the culture-area book are lasting original work in anthropology.", certainty: 0.7, cites: [{source: S1, locator: "greatest works"}], how_known: "The National Academy memoir."}

childhood:
  family_religion: {value: "The American Antiquity memoir says the religious background of the family was Protestant but strongly rationalist, so that religion was not an important influence on the children.", certainty: 0.7, cites: [{source: S3, locator: "strongly rationalist"}], how_known: "The memoir. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated beyond the memoir sentence."}
  parents_and_household: []
  household_circumstances: {value: "The memoir says the father was in the importing business and the household language was German.", certainty: 0.7, cites: [{source: S3, locator: "importing business"}], how_known: "The American Antiquity memoir."}
  schooling:
    - {value: "Columbia College, A.B. in English, 1896; Ph.D. in anthropology, 1901.", stage: university, years: "1892-1901", certainty: 0.7, cites: [{source: S3, locator: "1892"}, {source: S3, locator: "1901"}], how_known: "The American Antiquity memoir."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [German, English], certainty: 0.7, cites: [{source: S3, locator: "language of the home was German"}], how_known: "The American Antiquity memoir."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1925-1939", certainty: 0.7, cites: [{source: S1, locator: "1925"}, {source: S2, locator: "1939"}], how_known: "From the Handbook to Cultural and Natural Areas."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how anthropology stands to religion. The Alsberg report is reported speech."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The National Academy memoir reports, through Alsberg, that Kroeber said confused thinking about religion was a bar to progress. That is reported speech. The code stays below the bar.", note: "ATHE was considered. The sentence was not opened in his own words."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The Protestant family background. Not the adult code."}
    - {code: ATHE, reason: "The reported sentence on confused thinking about religion. Not scored from reported speech."}
    - {code: SECHUM, reason: "Encyclopedia.com says he attended the Ethical Culture School. That is schooling, not an adult code."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The National Academy memoir reports that he told Alsberg confused thinking about religion was perhaps the most important bar to man's progress and freedom. That sentence is reported speech, and it does not say where God is. The evidence stays below the bar.", note: "The memoir report was the passage checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of anthropology. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19).", note: "A stays below the bar. He would not plot."}
  statements:
    - text: "The confused thinking about religion was perhaps the most important bar to man's progress and freedom."
      cites: [{source: S1, locator: "confused thinking about religion"}]
      context: "Reported by Julian Steward in the National Academy memoir, as Kroeber's reply to Alsberg."
      axes: [A_locus]
      kind: "reported speech"
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "Reported speech. Not scored as his own locus."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The religion sentence is reported speech. Coder's call: B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The memoirs say the family was of German descent.", certainty: 0.7, cites: [{source: S3, locator: "German descent"}], how_known: "The American Antiquity memoir. Context only."}
  religious_heritage_by_birth: {value: "The American Antiquity memoir says the family background was Protestant but strongly rationalist.", certainty: 0.7, cites: [{source: S3, locator: "Protestant"}], how_known: "The memoir. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1925-1939", certainty: 0.7, cites: [{source: S1, locator: "1925"}, {source: S2, locator: "1939"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 49, certainty: 0.7, cites: [{source: S1, locator: "1876"}, {source: S1, locator: "1925"}], how_known: "1925 minus 1876."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. B is unknown.", certainty: 0.7, cites: [{source: S1, locator: "the memoir"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The reported religion sentence is not dated on the memoir page.", certainty: 0.5, cites: [{source: S1, locator: "Alsberg"}], how_known: "The memoir. Held at 0.5 because the year is not given."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is anthropology.", certainty: 0.7, cites: [{source: S2, locator: "anthropology"}], how_known: "Encyclopedia.com. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the memoir"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the memoir"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. An anthropologist with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The reported sentence is Lane A context."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation in his own words."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Columbia University", role: "student", kind: university, years: "1892-1901", certainty: 0.7, cites: [{source: S3, locator: "Columbia College"}], how_known: "The American Antiquity memoir."}
  - {value: "University of California, Berkeley", role: "professor", kind: university, certainty: 0.7, cites: [{source: S2, locator: "Berkeley"}], how_known: "Encyclopedia.com."}
collaborators:
  - {value: "Franz Boas, teacher at Columbia", relation: teacher, certainty: 0.7, cites: [{source: S3, locator: "Franz Boas"}], how_known: "The American Antiquity memoir. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 448"}], how_known: "The study roster."}
  controversies:
    - {value: "Encyclopedia.com says Kroeber's role in Ishi's last years, and the later disposition of Ishi's brain, became a controversy.", certainty: 0.7, cites: [{source: S2, locator: "Ishi"}], how_known: "Encyclopedia.com."}
  data_quality_flags:
    - "The religion sentence is reported by Julian Steward from Alsberg, not opened in Kroeber's own words."
    - "Encyclopedia.com says the family is often described as Protestant. The American Antiquity memoir says the same."
  open_questions:
    - "A sentence of his own that places or denies God. That could score A."

sources:
  - id: S1
    type: secondary
    kind: "scholarly book"
    author: "Julian H. Steward"
    citation: "National Academy of Sciences. Biographical Memoir of Alfred Kroeber, 1876-1960. Born 11 June 1876, Hoboken. Died 5 October 1960. Handbook of the Indians of California, 1925. Reports the Alsberg conversation. https://www.nasonline.org/wp-content/uploads/2024/06/kroeber-alfred.pdf"
    url: "https://www.nasonline.org/wp-content/uploads/2024/06/kroeber-alfred.pdf"
    accessed: 2026-12-26
    reliability_note: "A scholarly memoir. Used for the life, the Handbook, and the reported religion sentence."
    source_quality: "scholarly edition or monograph"
    used_for: [identity, basics, contribution, worldview, timing]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Pamela Stern"
    citation: "Encyclopedia.com. 'Kroeber, Alfred Louis 1876-1960.' Born in Hoboken. Died in Paris, 5 October 1960. Cultural and Natural Areas of Native North America, 1939. https://www.encyclopedia.com/people/social-sciences-and-law/anthropology-biographies/alfred-louis-kroeber"
    url: "https://www.encyclopedia.com/people/social-sciences-and-law/anthropology-biographies/alfred-louis-kroeber"
    accessed: 2026-12-26
    reliability_note: "A signed encyclopedia article. Used for the death place and the 1939 book."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, institutions, review]
  - id: S3
    type: secondary
    kind: "journal article"
    author: "American Antiquity"
    citation: "American Antiquity. 'Alfred Louis Kroeber, 1876-1960.' Born 11 June 1876, Hoboken. Died 5 October 1960, Paris. Family religion Protestant but strongly rationalist. https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B5232278580042FE221AD9F50B3F4400/S0002731600025373a.pdf/div-class-title-alfred-louis-kroeber-1876-1960-div.pdf"
    url: "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B5232278580042FE221AD9F50B3F4400/S0002731600025373a.pdf/div-class-title-alfred-louis-kroeber-1876-1960-div.pdf"
    accessed: 2026-12-26
    reliability_note: "A scholarly memoir. Used for the birth, the death, and the childhood religion line."
    source_quality: "scholarly edition or monograph"
    used_for: [basics, childhood, heritage, collaborators]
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

# Alfred Kroeber

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alfred Louis Kroeber was born on 11 June 1876 in Hoboken and died on 5 October 1960 in Paris [S1][S3][S2]. The Handbook of the Indians of California appeared in 1925 [S1]. A memoir reports a sentence of his on confused thinking about religion [S1]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Columbia, then Berkeley [S3][S2].

## Contribution and impact

The span used is 1925-1939. The coarse band is 20c_early.

## Childhood and education

Columbia [S3]. The memoir says the family religion was Protestant but strongly rationalist [S3].

## Adult working worldview

The religion sentence is reported speech [S1]. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

The Protestant family line is the heritage line [S3]. Context only.

## Timing

The age at the first lasting work is 49. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is anthropology [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his own that places or denies God.

## Research log

- 2026-12-26: Read the National Academy memoir, Encyclopedia.com, and the American Antiquity memoir.
