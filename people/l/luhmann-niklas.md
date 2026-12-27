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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Encyclopedia.com and the Trier honorary-doctorate page. A UNKNOWN: no sentence of his on God was opened. B UNKNOWN: the listed work is sociology. Would not plot. Draft, not reviewed."}

identity:
  id: luhmann-niklas
  display_name: "Niklas Luhmann"
  roster:
    canonical_name: "Niklas Luhmann"
    rank: 1071
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: sociology
    field_bucket: social science
  full_name: {value: "Niklas Luhmann", certainty: 0.7, cites: [{source: S1, locator: "Niklas Luhmann"}], how_known: "Encyclopedia.com. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the German name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1927-12-08", certainty: 1.0, cites: [{source: S1, locator: "December 8, 1927"}, {source: S2, locator: "8 December 1927"}], how_known: "Encyclopedia.com and the Trier page agree."}
    place: {value: "Lüneburg, Germany", modern_name: "Lüneburg, Germany", polity_then: "Weimar Republic", certainty: 1.0, cites: [{source: S1, locator: "Lüneburg"}, {source: S2, locator: "Lüneburg"}], how_known: "Encyclopedia.com and the Trier page agree."}
  death:
    date: {value: "1998-11-06", certainty: 0.7, cites: [{source: S2, locator: "6 November 1998"}], how_known: "The Trier page. One source. Other summaries give 11 November. Those pages were not used."}
    place: {value: "Oerlinghausen", modern_name: "Oerlinghausen, Germany", certainty: 0.7, cites: [{source: S2, locator: "Oerlinghausen"}], how_known: "The Trier page. One source."}
  first_lasting_contribution_year: {value: 1964, certainty: 0.7, cites: [{source: S2, locator: "1964"}], how_known: "Funktionen und Folgen formaler Organisation, published 1964. The Trier page. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1964"}], how_known: "1964 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "Germany"}, {source: S2, locator: "Lüneburg"}], how_known: "Germany is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S2, locator: "Bielefeld"}], how_known: "The long post is at Bielefeld. Germany is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He"}], how_known: "Encyclopedia.com uses he."}
  languages_of_work: {value: [German], certainty: 0.5, cites: [{source: S1, locator: "German sociologist"}], how_known: "The books named were written in German. Held at 0.5 because the page does not name the language of each book."}
  occupations: {value: ["sociologist"], certainty: 0.7, cites: [{source: S1, locator: "German sociologist"}], how_known: "Encyclopedia.com."}

contribution:
  primary_domain: sociology
  era_bucket: 20c_late
  fields: {value: ["systems theory", "sociology of law", "functional differentiation"], certainty: 0.7, cites: [{source: S2, locator: "1964"}, {source: S2, locator: "1984"}], how_known: "From the 1964 organization book to Social Systems, 1984. The window sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Funktionen und Folgen formaler Organisation", year: 1964, kind: work, lasting: "The Trier page says the doctorate thesis was already published in 1964.", certainty: 0.7, cites: [{source: S2, locator: "1964"}], how_known: "The Trier page. The book was not opened."}
    - {value: "Soziale Systeme", year: 1984, kind: work, lasting: "The Trier page calls Social Systems his main work.", certainty: 0.7, cites: [{source: S2, locator: "1984"}], how_known: "The Trier page. The book was not opened."}
  evidence_of_impact:
    - {value: "Hegel Prize of the City of Stuttgart, 1988.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1988"}], how_known: "Encyclopedia.com."}
  major_works:
    - {value: "Funktionen und Folgen formaler Organisation", year: 1964, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1964"}], how_known: "The Trier page."}
    - {value: "Soziale Systeme", year: 1984, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1984"}], how_known: "The Trier page."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The organization book and Social Systems are lasting original work in sociology.", certainty: 0.7, cites: [{source: S2, locator: "main work"}], how_known: "The Trier page."}

childhood:
  family_religion: {value: "Rudolf Stichweh writes that by birth and by education Luhmann was a Lutheran Protestant.", certainty: 0.5, cites: [{source: S3, locator: "Lutheran protestant"}], how_known: "A scholarly essay. Held at 0.5. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe the household beyond the birthplace."}
  schooling:
    - {value: "Law at the University of Freiburg, 1946-1949.", stage: university, years: "1946-1949", certainty: 0.7, cites: [{source: S1, locator: "1946-1949"}], how_known: "Encyclopedia.com."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [German], certainty: 0.5, cites: [{source: S1, locator: "Lüneburg"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1964-1984", certainty: 0.7, cites: [{source: S2, locator: "1964"}, {source: S2, locator: "1984"}], how_known: "From the organization book to Social Systems."}
  nominal_affiliations:
    - {value: "Stichweh writes that by birth and by education he was a Lutheran Protestant, and that there are no indicators of a personal religious belief.", certainty: 0.5, cites: [{source: S3, locator: "Lutheran protestant"}], how_known: "A scholar's reconstruction. Not his own sentence."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how sociology stands to religion. The 1990 interview PDF was opened only as a search extract, and a first-person locus sentence was not taken from it."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened. The Lutheran line is a scholar's note on birth and education.", note: "The 1991 religion interview and Der Gott der Atheisten were not opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The Lutheran birth and education. Not the adult code without a sentence of his."}
    - {code: ATHE, reason: "Stichweh finds no indicators of personal religious belief. That is not a denial of God."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God. Stichweh's note is a scholar's reconstruction.", note: "The religion interview and the 1991 broadcast were not opened."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of sociology, not a theory or result about physical or natural systems (P30). No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. The religion interview was not opened. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not settle a heritage label."}
  religious_heritage_by_birth: {value: "Stichweh writes that by birth and by education he was a Lutheran Protestant.", certainty: 0.5, cites: [{source: S3, locator: "Lutheran protestant"}], how_known: "The scholarly essay. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1964-1984", certainty: 0.7, cites: [{source: S2, locator: "1964"}, {source: S2, locator: "1984"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 36, certainty: 0.7, cites: [{source: S1, locator: "1927"}, {source: S2, locator: "1964"}], how_known: "1964 minus 1927."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "the page"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is sociology.", certainty: 0.7, cites: [{source: S1, locator: "sociologist"}], how_known: "Encyclopedia.com. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the page"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S3, locator: "the page"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A sociologist with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Lutheran line is heritage, not a Lane A score."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not give an adult affiliation in his own words. The Lutheran line is a scholar's note on birth and education."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "University of Freiburg", role: "student", kind: university, years: "1946-1949", certainty: 0.7, cites: [{source: S1, locator: "Freiburg"}], how_known: "Encyclopedia.com."}
  - {value: "University of Bielefeld", role: "professor", kind: university, years: "from 1968", certainty: 0.7, cites: [{source: S2, locator: "1968"}], how_known: "The Trier page."}
collaborators:
  - {value: "Talcott Parsons, teacher at Harvard", relation: teacher, certainty: 0.7, cites: [{source: S1, locator: "Talcott Parsons"}], how_known: "Encyclopedia.com. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 1071"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Trier page gives the death as 6 November 1998 in Oerlinghausen. Other summaries give 11 November. Those pages were not used."
    - "The 1991 religion interview and Der Gott der Atheisten were not opened."
  open_questions:
    - "A sentence of his that places or denies God, opened in the 1991 interview or the 1991 broadcast. That could score A."
    - "The death date, settled between 6 and 11 November 1998."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopedia.com"
    citation: "Encyclopedia.com. 'Niklas Luhmann.' Born 8 December 1927, Lüneburg. Studied law at Freiburg, 1946-1949. Hegel Prize, 1988. https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/niklas-luhmann"
    url: "https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/niklas-luhmann"
    accessed: 2026-12-26
    reliability_note: "A reference article. Used for the life. The death date is taken from the Trier page."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions, collaborators]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "Universität Trier"
    citation: "Universität Trier. 'Niklas Luhmann.' Born 8 December 1927, Lüneburg. Died 6 November 1998, Oerlinghausen. Funktionen und Folgen formaler Organisation, 1964. Social Systems, 1984. https://www.uni-trier.de/en/university/faculties-and-departments/faculty-iv/general-information/translate-to-englisch-ehrendoktoren/translate-to-englisch-niklas-luhmann"
    url: "https://www.uni-trier.de/en/university/faculties-and-departments/faculty-iv/general-information/translate-to-englisch-ehrendoktoren/translate-to-englisch-niklas-luhmann"
    accessed: 2026-12-26
    reliability_note: "A university honorary-doctorate page. Used for the death and the books."
    source_quality: "other"
    used_for: [basics, contribution, timing, institutions]
  - id: S3
    type: secondary
    kind: "scholarly book"
    author: "Rudolf Stichweh"
    citation: "Rudolf Stichweh. 'Niklas Luhmann.' Blackwell Companion to Major Social Theorists. Writes that by birth and by education he was a Lutheran Protestant, and that there are no indicators of a personal religious belief. https://www.fiw.uni-bonn.de/de/forschung/demokratieforschung/team/prof-dr-rudolf-stichweh/papers/pdfs/81_stw_niklas-luhmann-blackwell-companion-to-major-social-theorists.pdf"
    url: "https://www.fiw.uni-bonn.de/de/forschung/demokratieforschung/team/prof-dr-rudolf-stichweh/papers/pdfs/81_stw_niklas-luhmann-blackwell-companion-to-major-social-theorists.pdf"
    accessed: 2026-12-26
    reliability_note: "A scholarly essay. Used for the Lutheran heritage line. Not used as his own words."
    source_quality: "scholarly reconstruction"
    used_for: [childhood, worldview, heritage]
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

# Niklas Luhmann

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Niklas Luhmann was born on 8 December 1927 in Lüneburg [S1][S2]. The Trier page gives his death as 6 November 1998 in Oerlinghausen [S2]. Social Systems appeared in 1984 [S2]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Freiburg, public administration, Harvard, and Bielefeld from 1968 [S1][S2].

## Contribution and impact

The span used is 1964-1984. The coarse band is 20c_late.

## Childhood and education

Law at Freiburg [S1]. Stichweh writes that by birth and by education he was a Lutheran Protestant [S3].

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

The Lutheran line is the heritage line [S3]. Context only.

## Timing

The age at the first lasting work is 36. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is sociology [S1]. No circle was scored. Belief, not a finding.

## Open questions

The 1991 religion interview. The death date.

## Research log

- 2026-12-26: Read Encyclopedia.com, the Trier page, and Stichweh's essay. The 1991 religion interview and Der Gott der Atheisten were not opened.
