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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Guardian obituary and the Universalis article. A BELOW_THRESHOLD: the Guardian says he understood Catholicism and was attracted by his father's republican virtues. That is a journalist's sentence, not a locus. B UNKNOWN. Would not plot. Draft, not reviewed."}

identity:
  id: le-goff-jacques
  display_name: "Jacques Le Goff"
  roster:
    canonical_name: "Jacques Le Goff"
    rank: 834
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: history
    field_bucket: history
  full_name: {value: "Jacques Louis Le Goff", certainty: 0.7, cites: [{source: S1, locator: "Jacques Louis Le Goff"}], how_known: "The Guardian obituary. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the French name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1924-01-01", certainty: 1.0, cites: [{source: S1, locator: "1 January 1924"}, {source: S2, locator: "1er janvier 1924"}], how_known: "The Guardian and Universalis agree."}
    place: {value: "Toulon", modern_name: "Toulon, France", polity_then: "France", certainty: 1.0, cites: [{source: S1, locator: "Toulon"}, {source: S2, locator: "Toulon"}], how_known: "The Guardian and Universalis agree."}
  death:
    date: {value: "2014-04-01", certainty: 1.0, cites: [{source: S1, locator: "1 April 2014"}, {source: S2, locator: "1er avril 2014"}], how_known: "The Guardian and Universalis agree."}
    place: {value: "Paris", modern_name: "Paris, France", certainty: 0.7, cites: [{source: S2, locator: "Paris"}], how_known: "Universalis. One source."}
  first_lasting_contribution_year: {value: 1957, certainty: 0.7, cites: [{source: S2, locator: "1957"}], how_known: "Les intellectuels au Moyen Age, 1957. Universalis. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1957"}], how_known: "1957 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "Toulon"}, {source: S2, locator: "Toulon"}], how_known: "France is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S2, locator: "Paris"}], how_known: "The later posts are in Paris. France is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He"}], how_known: "The Guardian uses he."}
  languages_of_work: {value: [French], certainty: 0.5, cites: [{source: S2, locator: "Les intellectuels au Moyen Age"}], how_known: "The books named are in French. Held at 0.5."}
  occupations: {value: ["historian"], certainty: 0.7, cites: [{source: S1, locator: "historian"}], how_known: "The Guardian."}

contribution:
  primary_domain: history
  era_bucket: 20c_late
  fields: {value: ["medieval history", "history of mentalities", "Annales"], certainty: 0.7, cites: [{source: S2, locator: "1957"}, {source: S2, locator: "1981"}], how_known: "From Les intellectuels au Moyen Age to La naissance du purgatoire. The window sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Les intellectuels au Moyen Age", year: 1957, kind: work, lasting: "Universalis says the book treats medieval university masters as intellectuals.", certainty: 0.7, cites: [{source: S2, locator: "1957"}], how_known: "Universalis. The book was not opened."}
    - {value: "La naissance du purgatoire", year: 1981, kind: work, lasting: "Universalis says the book traces the invention of purgatory.", certainty: 0.7, cites: [{source: S2, locator: "1981"}], how_known: "Universalis. The book was not opened."}
  evidence_of_impact:
    - {value: "Gold medal of the CNRS, 1991.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1991"}], how_known: "The Guardian."}
  major_works:
    - {value: "Les intellectuels au Moyen Age", year: 1957, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1957"}], how_known: "Universalis."}
    - {value: "La civilisation de l'Occident medieval", year: 1964, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1964"}], how_known: "Universalis."}
    - {value: "La naissance du purgatoire", year: 1981, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1981"}], how_known: "Universalis."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The medieval books are lasting original work in history.", certainty: 0.7, cites: [{source: S2, locator: "histoire medievale"}], how_known: "Universalis."}

childhood:
  family_religion: {value: "The Guardian says his father was an anti-clerical schoolteacher and his mother a left-leaning Roman Catholic piano teacher.", certainty: 0.7, cites: [{source: S1, locator: "anti-clerical"}], how_known: "The Guardian. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated beyond the parents' lines."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The pages do not describe the household beyond the parents' occupations."}
  schooling:
    - {value: "Ecole normale superieure, after the war.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "Ecole Normale Superieure"}], how_known: "The Guardian."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading:
    - {value: "Walter Scott's Ivanhoe.", certainty: 0.7, cites: [{source: S1, locator: "Ivanhoe"}], how_known: "The Guardian."}
  childhood_mentors: []
  languages_in_childhood: {value: [French], certainty: 0.5, cites: [{source: S1, locator: "Toulon"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1957-1981", certainty: 0.7, cites: [{source: S2, locator: "1957"}, {source: S2, locator: "1981"}], how_known: "From Les intellectuels au Moyen Age to La naissance du purgatoire."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not quote a sentence of his on how history stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The Guardian says he understood Catholicism and was attracted by his father's republican virtues. That is a journalist's sentence. No sentence of his that places or denies God was opened. The code stays below the bar.", note: "CHRIST was considered. The purgatory book is a historical study."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The mother's Catholicism and the Guardian sentence. Not scored."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The Guardian says Jacques understood Catholicism but was attracted by his father's republican virtues. That sentence is the obituarist's, and it does not say where God is. The evidence stays below the bar.", note: "The Guardian sentence was the passage checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of history. The purgatory book is a study of a medieval doctrine, not his own account of nature. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "The purgatory book is about a medieval ledger. His own view of reward or punishment was not scored from that subject."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19).", note: "A stays below the bar. He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The Guardian sentence is not his own locus. Coder's call: B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages do not settle a heritage label."}
  religious_heritage_by_birth: {value: "The Guardian says the mother was a left-leaning Roman Catholic and the father anti-clerical.", certainty: 0.7, cites: [{source: S1, locator: "Roman Catholic"}], how_known: "The Guardian. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1957-1981", certainty: 0.7, cites: [{source: S2, locator: "1957"}, {source: S2, locator: "1981"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 33, certainty: 0.7, cites: [{source: S1, locator: "1924"}, {source: S2, locator: "1957"}], how_known: "1957 minus 1924."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. B is unknown.", certainty: 0.7, cites: [{source: S1, locator: "the page"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history.", certainty: 0.7, cites: [{source: S1, locator: "historian"}], how_known: "The Guardian. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the page"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the page"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Guardian sentence is Lane A context."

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
  - {value: "Ecole normale superieure", role: "student", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Ecole Normale Superieure"}], how_known: "The Guardian."}
  - {value: "Ecole des hautes etudes en sciences sociales", role: "professor, then president", kind: university, years: "from 1960", certainty: 0.7, cites: [{source: S1, locator: "1960"}], how_known: "The Guardian."}
collaborators:
  - {value: "Fernand Braudel, encountered at the ENS", relation: teacher, certainty: 0.7, cites: [{source: S1, locator: "Braudel"}], how_known: "The Guardian. Braudel is on the roster as braudel-fernand, and the id was not added until checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 834"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Guardian sentence about Catholicism is the obituarist's, not a quotation of Le Goff."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."

sources:
  - id: S1
    type: secondary
    kind: other
    author: "Christopher Dyer"
    citation: "The Guardian. 'Jacques Le Goff obituary.' 24 April 2014. Born 1 January 1924, Toulon. Died 1 April 2014. https://www.theguardian.com/books/2014/apr/24/jacques-le-goff"
    url: "https://www.theguardian.com/books/2014/apr/24/jacques-le-goff"
    accessed: 2026-12-26
    reliability_note: "A signed newspaper obituary. Used for the life and the family religion."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, worldview, heritage, institutions, collaborators]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Etienne Anheim"
    citation: "Encyclopaedia Universalis. 'Jacques Le Goff (1924-2014).' Born 1 January 1924, Toulon. Died 1 April 2014, Paris. Les intellectuels au Moyen Age, 1957. La naissance du purgatoire, 1981. https://www.universalis.fr/encyclopedie/jacques-le-goff/"
    url: "https://www.universalis.fr/encyclopedie/jacques-le-goff/"
    accessed: 2026-12-26
    reliability_note: "A signed encyclopedia article. Used for the death place and the books."
    source_quality: "reference entry"
    used_for: [basics, contribution, timing]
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

# Jacques Le Goff

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Jacques Louis Le Goff was born on 1 January 1924 in Toulon and died on 1 April 2014 [S1][S2]. Les intellectuels au Moyen Age appeared in 1957 [S2]. The Guardian says he understood Catholicism [S1]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

The ENS, Lille, and the EHESS [S1][S2].

## Contribution and impact

The span used is 1957-1981. The coarse band is 20c_late.

## Childhood and education

The ENS [S1]. The Guardian says the father was anti-clerical and the mother Catholic [S1].

## Adult working worldview

The Guardian sentence is not his own locus [S1]. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

The parents' religious lines are the heritage line [S1]. Context only.

## Timing

The age at the first lasting work is 33. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God.

## Research log

- 2026-12-26: Read the Guardian obituary and the Universalis article.
