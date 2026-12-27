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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the British Academy memoir. A Humanists UK page quotes him on evolutionary humanism. A BELOW_THRESHOLD: the quoted sentence does not say where God is, or that there is no God. B UNKNOWN. Would not plot. Draft, not reviewed."}

identity:
  id: leach-edmund
  display_name: "Edmund Leach"
  roster:
    canonical_name: "Edmund Leach"
    rank: 621
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: anthropology
    field_bucket: social science
  full_name: {value: "Edmund Ronald Leach", certainty: 0.7, cites: [{source: S1, locator: "Edmund Ronald Leach"}], how_known: "The British Academy memoir. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Sir Edmund Leach", kind: "title or honorific", cites: [{source: S2, locator: "Sir Edmund Leach"}]}

basics:
  birth:
    date: {value: "1910-11-07", certainty: 0.7, cites: [{source: S1, locator: "7 November 1910"}], how_known: "The British Academy memoir. One source."}
    place: {value: "Lancashire, England", modern_name: "Lancashire, United Kingdom", polity_then: "United Kingdom", certainty: 0.5, cites: [{source: S1, locator: "Lancashire"}], how_known: "The British Academy memoir says Lancashire. Other summaries say Sidmouth. Those pages were not opened. Held at 0.5."}
  death:
    date: {value: "1989-01-06", certainty: 0.7, cites: [{source: S1, locator: "6 January 1989"}], how_known: "The British Academy memoir. One source."}
    place: {value: "Cambridge", modern_name: "Cambridge, United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "Cambridge"}], how_known: "The British Academy memoir. One source."}
  first_lasting_contribution_year: {value: 1954, certainty: 0.7, cites: [{source: S1, locator: "1954"}], how_known: "Political Systems of Highland Burma, 1954. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1954"}], how_known: "1954 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.5, cites: [{source: S1, locator: "England"}], how_known: "The United Kingdom is Northern Europe. Certainty follows the disputed birthplace."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Cambridge"}], how_known: "Cambridge. The United Kingdom is Northern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He"}], how_known: "The memoir uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "Political Systems of Highland Burma"}], how_known: "The books named are in English."}
  occupations: {value: ["anthropologist"], certainty: 0.7, cites: [{source: S1, locator: "Social Anthropology"}], how_known: "The British Academy memoir."}

contribution:
  primary_domain: anthropology
  era_bucket: 20c_late
  fields: {value: ["social anthropology", "Kachin", "structuralism"], certainty: 0.7, cites: [{source: S1, locator: "1954"}, {source: S1, locator: "1961"}], how_known: "From Political Systems of Highland Burma to Pul Eliya. The window sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Political Systems of Highland Burma", year: 1954, kind: work, lasting: "The British Academy memoir says the book embodied results of his work in Burma.", certainty: 0.7, cites: [{source: S1, locator: "1954"}], how_known: "The memoir. The book was not opened."}
    - {value: "Pul Eliya, A Village in Ceylon", year: 1961, kind: work, lasting: "The memoir calls it a second work of distinction.", certainty: 0.7, cites: [{source: S1, locator: "1961"}], how_known: "The memoir. The book was not opened."}
  evidence_of_impact:
    - {value: "President of the British Humanist Association, and of the Royal Anthropological Institute.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "British Humanist"}, {source: S2, locator: "President of the British Humanist Association"}], how_known: "The memoir and the Humanists UK page."}
  major_works:
    - {value: "Political Systems of Highland Burma", year: 1954, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1954"}], how_known: "The memoir."}
    - {value: "Pul Eliya", year: 1961, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1961"}], how_known: "The memoir."}
    - {value: "A Runaway World?", year: 1968, kind: book, certainty: 0.7, cites: [{source: S2, locator: "A Runaway World"}], how_known: "The Humanists UK page. The Reith Lectures were 1967."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Burma and Ceylon books are lasting original work in social anthropology.", certainty: 0.7, cites: [{source: S1, locator: "work of distinction"}], how_known: "The memoir."}

childhood:
  family_religion: {value: "The British Academy memoir quotes him as saying he was brought up a hard-boiled Christian.", certainty: 0.5, cites: [{source: S1, locator: "hard-boiled Christian"}], how_known: "The memoir quotes an interview. The interview itself was not opened. Held at 0.5. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated beyond the quoted sentence."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The memoir does not describe the household."}
  schooling:
    - {value: "Marlborough College.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "Marlborough College"}], how_known: "The memoir."}
    - {value: "Clare College, Cambridge, mathematics and mechanical sciences, First, 1932.", stage: university, years: "to 1932", certainty: 0.7, cites: [{source: S1, locator: "1932"}], how_known: "The memoir."}
  early_mathematics: {value: UNKNOWN, how_known: "The memoir says he read mathematics for the first year at Cambridge. That is after about 18. The level before then is not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "England"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1954-1968", certainty: 0.7, cites: [{source: S1, locator: "1954"}, {source: S2, locator: "1968"}], how_known: "From Political Systems of Highland Burma to A Runaway World."}
  nominal_affiliations:
    - {value: "The British Academy memoir says he was elected President of the British Humanist Association.", certainty: 0.7, cites: [{source: S1, locator: "British Humanist"}], how_known: "The memoir."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how anthropology stands to religion, beyond the humanist postscript quoted by Humanists UK."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "He was President of the British Humanist Association, and a quoted postscript calls evolutionary humanism a total attitude to the human situation. No sentence of his that says there is no God was opened. The code stays below the bar.", note: "The humanist office is recorded. A confession was not opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: SECHUM, reason: "The humanist presidency and the quoted postscript. Not scored, because a denial of God was not opened."}
    - {code: ATHE, reason: "Not stated in a sentence of his that was opened."}
    - {code: CHRIST, reason: "The childhood sentence. Not the adult code."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The Humanists UK page quotes him: evolutionary humanism is a total attitude to the human situation, not a job lot of Christian-sounding moral precepts. That sentence does not say where God is, or that there is no God. The evidence stays below the bar.", note: "The quoted postscript was the passage checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of social anthropology. A theory of behaviour can count as science under P35 when it makes testable claims about organisms. The Burma book is a study of political systems. It was not opened, and it was not scored as working science. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19).", note: "A stays below the bar. He would not plot."}
  statements:
    - text: "Evolutionary humanism is a total attitude to the human situation; it is not just a nice job lot of Christian-sounding moral precepts."
      cites: [{source: S2, locator: "Evolutionary humanism"}]
      date: "1968"
      context: "Quoted by Humanists UK from the postscript to A Runaway World."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "The book was not opened. The quotation is used only as a check, and A stays below the bar."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The humanist sentences do not place God. Coder's call: B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The memoir does not settle a heritage label."}
  religious_heritage_by_birth: {value: "The memoir quotes him as saying he was brought up a hard-boiled Christian.", certainty: 0.5, cites: [{source: S1, locator: "hard-boiled Christian"}], how_known: "The memoir. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1954-1968", certainty: 0.7, cites: [{source: S1, locator: "1954"}, {source: S2, locator: "1968"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 44, certainty: 0.7, cites: [{source: S1, locator: "1910"}, {source: S1, locator: "1954"}], how_known: "1954 minus 1910."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. B is unknown.", certainty: 0.7, cites: [{source: S2, locator: "the page"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The humanist postscript is from 1968, at the end of the listed span.", certainty: 0.7, cites: [{source: S2, locator: "1968"}], how_known: "The Humanists UK page."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is social anthropology.", certainty: 0.7, cites: [{source: S1, locator: "Social Anthropology"}], how_known: "The memoir. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the memoir"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S2, locator: "the page"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. An anthropologist with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The humanist quotation is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "The British Academy memoir says he was President of the British Humanist Association. A quoted postscript calls evolutionary humanism a total attitude to the human situation."
    cites: [{source: S1, locator: "British Humanist"}, {source: S2, locator: "Evolutionary humanism"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The humanist office is recorded. No second document of practice was compared."

institutions:
  - {value: "Clare College, Cambridge", role: "student", kind: university, years: "to 1932", certainty: 0.7, cites: [{source: S1, locator: "Clare College"}], how_known: "The memoir."}
  - {value: "London School of Economics", role: "student, then lecturer", kind: university, years: "to 1953", certainty: 0.7, cites: [{source: S1, locator: "London School of Economics"}], how_known: "The memoir."}
  - {value: "University of Cambridge", role: "lecturer, then professor", kind: university, years: "from 1953", certainty: 0.7, cites: [{source: S1, locator: "1953"}], how_known: "The memoir."}
collaborators:
  - {value: "Bronislaw Malinowski, teacher at the London School of Economics", relation: teacher, certainty: 0.7, cites: [{source: S1, locator: "Malinowski"}], how_known: "The memoir. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 621"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the British Academy memoir."
    - "The birthplace on the memoir is Lancashire. Other summaries say Sidmouth, and those pages were not opened."
    - "The humanist postscript was read as a quotation on the Humanists UK page. The book was not opened."
  open_questions:
    - "A sentence of his that says there is no God, opened in the book or the interview. That could score A."
    - "The birthplace, settled between Lancashire and Sidmouth."

sources:
  - id: S1
    type: secondary
    kind: "scholarly book"
    author: "The British Academy"
    citation: "Proceedings of the British Academy 97 (1998). 'Edmund Ronald Leach, 1910-1989.' Born 7 November 1910. Died 6 January 1989, Cambridge. Political Systems of Highland Burma, 1954. https://www.thebritishacademy.ac.uk/documents/1417/97p293.pdf"
    url: "https://www.thebritishacademy.ac.uk/documents/1417/97p293.pdf"
    accessed: 2026-12-26
    reliability_note: "A scholarly memoir. Used for the life and the work."
    source_quality: "scholarly edition or monograph"
    used_for: [identity, basics, contribution, childhood, worldview, heritage, timing, institutions, collaborators, religion_conformity]
  - id: S2
    type: secondary
    kind: other
    author: "Humanists UK"
    citation: "Humanists UK. 'Presidents of Humanists UK.' Edmund Leach, president in 1970. Quotes the postscript to A Runaway World (1968). https://heritage.humanists.uk/presidents-of-humanists-uk/"
    url: "https://heritage.humanists.uk/presidents-of-humanists-uk/"
    accessed: 2026-12-26
    reliability_note: "A heritage page. Used for the quoted postscript and the presidency. The book was not opened."
    source_quality: "other"
    used_for: [worldview, contribution, religion_conformity, identity]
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

# Edmund Leach

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Edmund Ronald Leach was born on 7 November 1910 and died on 6 January 1989 in Cambridge [S1]. Political Systems of Highland Burma appeared in 1954 [S1]. A Humanists UK page quotes him on evolutionary humanism [S2]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Marlborough, Cambridge, China, Burma, and Cambridge again [S1].

## Contribution and impact

The span used is 1954-1968. The coarse band is 20c_late.

## Childhood and education

Marlborough and Clare College [S1]. The memoir quotes him as saying he was brought up a hard-boiled Christian [S1].

## Adult working worldview

The humanist sentences do not place God [S2]. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

The childhood Christian upbringing is the heritage line [S1]. Context only.

## Timing

The age at the first lasting work is 44. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is social anthropology [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that says there is no God. The birthplace.

## Research log

- 2026-12-26: Read the British Academy memoir and the Humanists UK presidents page. A Runaway World was not opened.
