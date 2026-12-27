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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the College de France biography and Larousse. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the listed work is history. Would not plot. Draft, not reviewed."}

identity:
  id: febvre-lucien
  display_name: "Lucien Febvre"
  roster:
    canonical_name: "Lucien Febvre"
    rank: 986
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: history
    field_bucket: history
  full_name: {value: "Lucien Febvre", certainty: 1.0, cites: [{source: S1, locator: "Lucien Febvre"}, {source: S2, locator: "Lucien Febvre"}], how_known: "The College de France page and Larousse agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the French name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1878-07-22", certainty: 0.7, cites: [{source: S1, locator: "July 22 1878"}], how_known: "The College de France page. One source. Larousse gives the year 1878."}
    place: {value: "Nancy", modern_name: "Nancy, France", polity_then: "France", certainty: 1.0, cites: [{source: S1, locator: "Nancy"}, {source: S2, locator: "Nancy"}], how_known: "The College de France page and Larousse agree."}
  death:
    date: {value: "1956-09-25", certainty: 0.7, cites: [{source: S1, locator: "September 25 1956"}], how_known: "The College de France page. One source. Larousse gives the year 1956."}
    place: {value: "Saint-Amour", modern_name: "Saint-Amour, France", certainty: 1.0, cites: [{source: S1, locator: "Saint-Amour"}, {source: S2, locator: "Saint-Amour"}], how_known: "The College de France page and Larousse agree."}
  first_lasting_contribution_year: {value: 1928, certainty: 0.7, cites: [{source: S2, locator: "1928"}], how_known: "Un destin: Martin Luther, 1928. Larousse. One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S2, locator: "1928"}], how_known: "1928 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "Nancy"}, {source: S2, locator: "Nancy"}], how_known: "France is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Strasbourg"}], how_known: "The long posts are in Strasbourg and Paris. France is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.5, cites: [{source: S2, locator: "Historien francais"}], how_known: "Larousse uses the masculine form. Held at 0.5."}
  languages_of_work: {value: [French], certainty: 0.5, cites: [{source: S2, locator: "Annales"}], how_known: "The books named are in French. Held at 0.5."}
  occupations: {value: ["historian"], certainty: 0.7, cites: [{source: S2, locator: "Historien"}], how_known: "Larousse."}

contribution:
  primary_domain: history
  era_bucket: 20c_early
  fields: {value: ["sixteenth-century history", "history of mentalities", "Annales"], certainty: 0.7, cites: [{source: S2, locator: "1928"}, {source: S2, locator: "1942"}], how_known: "From the Luther book to the Rabelais book. The window 1928-1942 sits in 20c_early."}
  lasting_original_contributions:
    - {value: "Un destin: Martin Luther", year: 1928, kind: work, lasting: "Larousse lists the book among his works on sixteenth-century religious mentality.", certainty: 0.7, cites: [{source: S2, locator: "1928"}], how_known: "Larousse. The book was not opened."}
    - {value: "Le probleme de l'incroyance au XVIe siecle: la religion de Rabelais", year: 1942, kind: work, lasting: "Larousse lists the book as La religion de Rabelais.", certainty: 0.7, cites: [{source: S2, locator: "1942"}], how_known: "Larousse. The book was not opened."}
    - {value: "The founding of Annales, with Marc Bloch", year: 1929, kind: institution, lasting: "The College de France page says he founded Annales with Bloch in 1929.", certainty: 0.7, cites: [{source: S1, locator: "1929"}], how_known: "The College de France page."}
  evidence_of_impact: []
  major_works:
    - {value: "Un destin: Martin Luther", year: 1928, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1928"}], how_known: "Larousse."}
    - {value: "La religion de Rabelais", year: 1942, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1942"}], how_known: "Larousse."}
  honours:
    - {value: "Member of the Academie des sciences morales et politiques, 1949.", certainty: 0.7, cites: [{source: S1, locator: "1949"}], how_known: "The College de France page."}
  definition_fit: {value: "clearly meets", rationale: "The Luther and Rabelais books, and the founding of Annales, are lasting original work in history.", certainty: 0.7, cites: [{source: S1, locator: "Annales"}], how_known: "The College de France page."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The pages do not describe the household."}
  schooling:
    - {value: "Ecole normale superieure, 1898.", stage: university, years: "from 1898", certainty: 0.7, cites: [{source: S1, locator: "1898"}], how_known: "The College de France page."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [French], certainty: 0.5, cites: [{source: S1, locator: "Nancy"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1928-1942", certainty: 0.7, cites: [{source: S2, locator: "1928"}, {source: S2, locator: "1942"}], how_known: "From the Luther book to the Rabelais book."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not quote a sentence of his on how history stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened.", note: "The Rabelais book is a study of sixteenth-century unbelief, not his own creed. The book was not opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of history. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages do not settle a heritage label."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1928-1942", certainty: 0.7, cites: [{source: S2, locator: "1928"}, {source: S2, locator: "1942"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 50, certainty: 0.7, cites: [{source: S1, locator: "1878"}, {source: S2, locator: "1928"}], how_known: "1928 minus 1878."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "the page"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history.", certainty: 0.7, cites: [{source: S2, locator: "Historien"}], how_known: "Larousse. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the page"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the page"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The pages are Lane A."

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
  - {value: "Ecole normale superieure", role: "student", kind: university, years: "from 1898", certainty: 0.7, cites: [{source: S1, locator: "1898"}], how_known: "The College de France page."}
  - {value: "University of Strasbourg", role: "professor", kind: university, years: "1919-1938", certainty: 0.7, cites: [{source: S1, locator: "1919"}], how_known: "The College de France page."}
  - {value: "College de France", role: "professor", kind: university, years: "from 1933", certainty: 0.7, cites: [{source: S2, locator: "1933"}], how_known: "Larousse."}
collaborators:
  - {value: "Marc Bloch, co-founder of Annales", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Bloch"}], how_known: "The College de France page. Bloch is on the roster as bloch-marc, and the id was not added until checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 986"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Rabelais book was not opened."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."

sources:
  - id: S1
    type: secondary
    kind: "institutional page"
    author: "College de France"
    citation: "College de France. 'Lucien Febvre.' Born 22 July 1878, Nancy. Died 25 September 1956, Saint-Amour. Founder, with Bloch, of Annales, 1929. https://www.college-de-france.fr/en/chair/lucien-febvre-history-of-modern-civilization-statutory-chair/biography"
    url: "https://www.college-de-france.fr/en/chair/lucien-febvre-history-of-modern-civilization-statutory-chair/biography"
    accessed: 2026-12-26
    reliability_note: "An institutional biography. Used for the life."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Larousse"
    citation: "Larousse. 'Lucien Febvre.' Nancy 1878-Saint-Amour 1956. Un destin: Martin Luther, 1928. La religion de Rabelais, 1942. https://www.larousse.fr/encyclopedie/personnage/Lucien_Febvre/119185"
    url: "https://www.larousse.fr/encyclopedie/personnage/Lucien_Febvre/119185"
    accessed: 2026-12-26
    reliability_note: "A reference article. Used for the books."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing, institutions]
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

# Lucien Febvre

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Lucien Febvre was born on 22 July 1878 in Nancy and died on 25 September 1956 at Saint-Amour [S1]. Un destin: Martin Luther appeared in 1928 [S2]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

The ENS, Strasbourg, and the College de France [S1][S2].

## Contribution and impact

The span used is 1928-1942. The coarse band is 20c_early.

## Childhood and education

The ENS from 1898 [S1].

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

The pages used do not settle a heritage line.

## Timing

The age at the first lasting work is 50. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God.

## Research log

- 2026-12-26: Read the College de France biography and Larousse. The Rabelais book was not opened.
