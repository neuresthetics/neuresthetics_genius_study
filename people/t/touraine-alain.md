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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the ENS notice and the EHESS page. A BELOW_THRESHOLD: a daughter's memoir says he rejected the Church, and that is reported speech. B UNKNOWN: the listed work is sociology. Would not plot. Draft, not reviewed."}

identity:
  id: touraine-alain
  display_name: "Alain Touraine"
  roster:
    canonical_name: "Alain Touraine"
    rank: 432
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: sociology
    field_bucket: social science
  full_name: {value: "Alain Touraine", certainty: 0.7, cites: [{source: S1, locator: "Alain Touraine"}], how_known: "The ENS notice. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the French name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1925-08-03", certainty: 0.7, cites: [{source: S1, locator: "3 août 1925"}], how_known: "The ENS notice. One source."}
    place: {value: "Hermanville-sur-Mer, Calvados", modern_name: "Hermanville-sur-Mer, France", polity_then: "France", certainty: 0.7, cites: [{source: S1, locator: "Hermanville-sur-Mer"}], how_known: "The ENS notice. One source."}
  death:
    date: {value: "2023-06-09", certainty: 0.7, cites: [{source: S1, locator: "9 juin 2023"}], how_known: "The ENS notice. One source."}
    place: {value: "Paris", modern_name: "Paris, France", certainty: 0.7, cites: [{source: S1, locator: "Paris"}], how_known: "The ENS notice. One source."}
  first_lasting_contribution_year: {value: 1955, certainty: 0.7, cites: [{source: S2, locator: "1955"}], how_known: "L'evolution du travail ouvrier aux usines Renault, 1955. The EHESS page. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1955"}], how_known: "1955 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Calvados"}], how_known: "France is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Paris"}], how_known: "The long posts are in Paris. France is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "il"}], how_known: "The ENS notice uses il."}
  languages_of_work: {value: [French], certainty: 0.5, cites: [{source: S2, locator: "Sociologie de l'action"}], how_known: "The books named are in French. Held at 0.5 because the page does not name the language."}
  occupations: {value: ["sociologist"], certainty: 0.7, cites: [{source: S2, locator: "Sociologie des mouvements sociaux"}], how_known: "The EHESS page."}

contribution:
  primary_domain: sociology
  era_bucket: 20c_late
  fields: {value: ["sociology of work", "social movements", "post-industrial society"], certainty: 0.7, cites: [{source: S2, locator: "1955"}, {source: S2, locator: "1992"}], how_known: "From the Renault study to Critique de la modernite. The window 1955-1992 sits in 20c_late."}
  lasting_original_contributions:
    - {value: "L'evolution du travail ouvrier aux usines Renault", year: 1955, kind: work, lasting: "The EHESS page lists the Renault study among his publications.", certainty: 0.7, cites: [{source: S2, locator: "1955"}], how_known: "The EHESS page. The book was not opened."}
    - {value: "Sociologie de l'action", year: 1965, kind: work, lasting: "The EHESS page lists the book.", certainty: 0.7, cites: [{source: S2, locator: "1965"}], how_known: "The EHESS page. The book was not opened."}
    - {value: "Critique de la modernite", year: 1992, kind: work, lasting: "The EHESS page lists the book.", certainty: 0.7, cites: [{source: S2, locator: "1992"}], how_known: "The EHESS page. The book was not opened."}
  evidence_of_impact: []
  major_works:
    - {value: "L'evolution du travail ouvrier aux usines Renault", year: 1955, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1955"}], how_known: "The EHESS page."}
    - {value: "Sociologie de l'action", year: 1965, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1965"}], how_known: "The EHESS page."}
    - {value: "Le retour de l'acteur", year: 1984, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1984"}], how_known: "The EHESS page."}
    - {value: "Critique de la modernite", year: 1992, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1992"}], how_known: "The EHESS page."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Renault study and the later books on action and modernity are lasting original work in sociology.", certainty: 0.7, cites: [{source: S1, locator: "sociologie"}], how_known: "The ENS notice."}

childhood:
  family_religion: {value: "A daughter's memoir on the ENS notice says he was raised in a Catholic and conservative family.", certainty: 0.5, cites: [{source: S1, locator: "famille catholique et conservatrice"}], how_known: "The daughter's memoir. Held at 0.5. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated beyond the family line."}
  parents_and_household: []
  household_circumstances: {value: "The daughter's memoir says the father was a physician.", certainty: 0.5, cites: [{source: S1, locator: "grand médecin"}], how_known: "The daughter's memoir. Held at 0.5."}
  schooling:
    - {value: "Ecole normale superieure, promotion of 1945.", stage: university, years: "from 1945", certainty: 0.7, cites: [{source: S1, locator: "Promotion de 1945"}], how_known: "The ENS notice."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [French], certainty: 0.5, cites: [{source: S1, locator: "Calvados"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1955-1992", certainty: 0.7, cites: [{source: S2, locator: "1955"}, {source: S2, locator: "1992"}], how_known: "From the Renault study to Critique de la modernite."}
  nominal_affiliations:
    - {value: "The daughter's memoir says he rejected the Church and religion, and admired the works they had inspired.", certainty: 0.5, cites: [{source: S1, locator: "Il rejeta l'Église et la religion"}], how_known: "Reported speech in a family memoir. Not his own sentence."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how sociology stands to religion. Later books on religion were not opened."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The daughter's memoir says he rejected the Church. That is reported speech. No sentence of his that places or denies God was opened. The code stays below the bar.", note: "ATHE and CHRIST are both live. The books La Fin des societes and Defense de la modernite were not opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The Catholic childhood. Not the adult code."}
    - {code: ATHE, reason: "The daughter's report that he rejected the Church. Not scored from reported speech."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The daughter's memoir says he rejected the Church and religion. That sentence is reported speech, and it does not say where God is. The evidence stays below the bar.", note: "The family memoir was the passage checked. The later books were not opened."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of sociology, not a theory or result about physical or natural systems (P30). No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19).", note: "A stays below the bar. He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The rejection of the Church is reported speech. Coder's call: B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not settle a heritage label."}
  religious_heritage_by_birth: {value: "The daughter's memoir says the family was Catholic and conservative.", certainty: 0.5, cites: [{source: S1, locator: "famille catholique et conservatrice"}], how_known: "The daughter's memoir. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1955-1992", certainty: 0.7, cites: [{source: S2, locator: "1955"}, {source: S2, locator: "1992"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 29, certainty: 0.7, cites: [{source: S1, locator: "1925"}, {source: S2, locator: "1955"}], how_known: "1955 minus 1925. The birthday is 3 August, and the book year is used without a month."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. B is unknown.", certainty: 0.7, cites: [{source: S1, locator: "the page"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is sociology.", certainty: 0.7, cites: [{source: S2, locator: "sociologie"}], how_known: "The EHESS page. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the page"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the page"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A sociologist with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The family memoir is Lane A context, not a score."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not give an adult affiliation in his own words. The daughter's memoir reports a rejection of the Church."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Ecole normale superieure", role: "student", kind: university, years: "from 1945", certainty: 0.7, cites: [{source: S1, locator: "1945"}], how_known: "The ENS notice."}
  - {value: "Ecole des hautes etudes en sciences sociales", role: "director of studies", kind: university, years: "from 1958", certainty: 0.7, cites: [{source: S2, locator: "1958"}], how_known: "The EHESS page."}
collaborators:
  - {value: "Georges Friedmann, mentor at the CNRS", relation: teacher, certainty: 0.7, cites: [{source: S1, locator: "Georges Friedmann"}], how_known: "The ENS notice. No roster id was checked."}
  - {value: "Jacques Le Goff, friend from the ENS", relation: other, certainty: 0.7, cites: [{source: S1, locator: "Jacques Le Goff"}], how_known: "The ENS notice. Le Goff is on the roster as le-goff-jacques, and the id was not added until checked against person_ids."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 432"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The rejection of the Church is a daughter's memoir, not his own sentence."
    - "La Fin des societes and Defense de la modernite were not opened."
  open_questions:
    - "A sentence of his that places or denies God, opened in the later books or an interview. That could score A."
    - "Whether Jacques Le Goff should be listed with roster_id le-goff-jacques."

sources:
  - id: S1
    type: secondary
    kind: "institutional page"
    author: "a-Ulm, with a memoir by his daughter"
    citation: "a-Ulm. 'TOURAINE Alain - 1945 l.' Born 3 August 1925, Hermanville-sur-Mer. Died 9 June 2023, Paris. Includes a daughter's memoir. https://www.archicubes.ens.fr/lassociation/mémoire-normalienne/notices/touraine-alain-1945-l"
    url: "https://www.archicubes.ens.fr/lassociation/mémoire-normalienne/notices/touraine-alain-1945-l"
    accessed: 2026-12-26
    reliability_note: "An alumni notice. The daughter's memoir is used as reported speech."
    source_quality: "other"
    used_for: [identity, basics, childhood, worldview, heritage, institutions, collaborators]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "EHESS"
    citation: "EHESS. 'Alain Touraine (1925-2023).' Publications include L'evolution du travail ouvrier aux usines Renault, 1955; Sociologie de l'action, 1965; Le retour de l'acteur, 1984; Critique de la modernite, 1992. https://www.ehess.fr/jcms/ehess_65960/en/alain-touraine-1925-2023"
    url: "https://www.ehess.fr/jcms/ehess_65960/en/alain-touraine-1925-2023"
    accessed: 2026-12-26
    reliability_note: "An institutional page. Used for the books and the EHESS post."
    source_quality: "other"
    used_for: [basics, contribution, timing, institutions]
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

# Alain Touraine

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alain Touraine was born on 3 August 1925 at Hermanville-sur-Mer and died on 9 June 2023 in Paris [S1]. The Renault study appeared in 1955 [S2]. A daughter's memoir says he rejected the Church [S1]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

The ENS, the mines, the CNRS, and the EHESS [S1][S2].

## Contribution and impact

The span used is 1955-1992. The coarse band is 20c_late.

## Childhood and education

The ENS from 1945 [S1]. The daughter's memoir says the family was Catholic and conservative [S1].

## Adult working worldview

The rejection of the Church is reported speech [S1]. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

The Catholic family line is the heritage line [S1]. Context only.

## Timing

The age at the first lasting work is 29. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is sociology [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his that places or denies God. The later books on religion.

## Research log

- 2026-12-26: Read the ENS notice and the EHESS page. La Fin des societes and Defense de la modernite were not opened.
