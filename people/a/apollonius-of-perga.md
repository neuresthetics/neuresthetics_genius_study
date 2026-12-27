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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from MacTutor and Britannica Kids. A UNKNOWN: no sentence of his on God was read. B BELOW_THRESHOLD: the listed work is mathematics. Would not plot. Draft, not reviewed."}

identity:
  id: apollonius-of-perga
  display_name: "Apollonius of Perga"
  roster:
    canonical_name: "Apollonius of Perga"
    rank: 472
    F: 1
    models: [Grok]
    band: "single-source (1)"
    status: core
    field: mathematics
    field_bucket: mathematics
  full_name: {value: "Apollonius of Perga", certainty: 1.0, cites: [{source: S1, locator: "Apollonius of Perga"}, {source: S2, locator: "Apollonius of Perga"}], how_known: "MacTutor and Britannica Kids agree."}
  native_name: {value: UNKNOWN, how_known: "The Greek printing was not opened."}
  aliases: []

basics:
  birth:
    date: {value: "-262", certainty: 0.5, cites: [{source: S1, locator: "about 262 BC"}, {source: S2, locator: "c. 240 bc"}], how_known: "MacTutor says about 262 BC. Britannica Kids says c. 240 BC. Held at 0.5.", approx: true, alternatives: [{value: "-240", cites: [{source: S2, locator: "c. 240 bc"}], note: "Britannica Kids."}]}
    place: {value: "Perga, Pamphylia", modern_name: "Antalya, Turkey", polity_then: "Pamphylia", certainty: 1.0, cites: [{source: S1, locator: "Perga"}, {source: S2, locator: "Perga"}], how_known: "MacTutor and Britannica Kids agree."}
  death:
    date: {value: "-190", certainty: 0.5, cites: [{source: S1, locator: "about 190 BC"}, {source: S2, locator: "c. 190"}], how_known: "MacTutor says about 190 BC. Britannica Kids says c. 190. Approximate.", approx: true}
    place: {value: "Alexandria, Egypt", modern_name: "Alexandria, Egypt", polity_then: "Ptolemaic Egypt", certainty: 0.5, cites: [{source: S1, locator: "Alexandria, Egypt"}, {source: S2, locator: "Alexandria, Egypt"}], how_known: "MacTutor and Britannica Kids agree on Alexandria. The death place is approximate with the year. Held at 0.5."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "P39: Conics is not dated by the pages used."}
  era_bucket: {value: "-500 to 499", certainty: 0.5, cites: [{source: S1, locator: "262 BC"}], how_known: "Every candidate adult year falls in this bucket (P2, P39)."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 1.0, cites: [{source: S1, locator: "Turkey"}, {source: S2, locator: "Anatolia"}], how_known: "Perga is in modern Turkey. Turkey is Middle East and North Africa in regions.csv."}
  region_of_work: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Alexandria"}], how_known: "The long work is at Alexandria. Egypt is Middle East and North Africa."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "MacTutor uses he."}
  languages_of_work: {value: ["Ancient Greek"], certainty: 0.5, cites: [{source: S2, locator: "original Greek"}], how_known: "Britannica Kids says the first four books survive in Greek. Held at 0.5."}
  occupations: {value: ["mathematician"], certainty: 0.7, cites: [{source: S1, locator: "mathematician"}], how_known: "MacTutor."}

contribution:
  primary_domain: mathematics
  era_bucket: ancient
  fields: {value: ["geometry", "conic sections"], certainty: 0.7, cites: [{source: S1, locator: "Conics"}, {source: S2, locator: "Conics"}], how_known: "The Conics. The coarse band is ancient. No dated window was available."}
  lasting_original_contributions:
    - {value: "Conics", year: UNKNOWN, kind: work, lasting: "MacTutor and Britannica Kids treat Conics as the lasting work. It introduced the names parabola, ellipse, and hyperbola.", certainty: 1.0, cites: [{source: S1, locator: "Conics"}, {source: S2, locator: "Conics"}], how_known: "MacTutor and Britannica Kids. The book was not opened. No composition year was used."}
  evidence_of_impact:
    - {value: "Britannica Kids calls Conics one of the greatest scientific works from the ancient world.", kind: other, certainty: 0.7, cites: [{source: S2, locator: "greatest scientific works"}], how_known: "Britannica Kids."}
  major_works:
    - {value: "Conics", year: UNKNOWN, kind: book, certainty: 1.0, cites: [{source: S1, locator: "Conics"}, {source: S2, locator: "Conics"}], how_known: "MacTutor and Britannica Kids."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Conics is lasting original work in mathematics.", certainty: 0.7, cites: [{source: S1, locator: "Great Geometer"}], how_known: "MacTutor."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion. MacTutor says Perga was a place of worship of Artemis. That is the city's cult, not a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe the childhood household."}
  schooling:
    - {value: "Study in Alexandria under the followers of Euclid, then teaching there.", stage: other, certainty: 1.0, cites: [{source: S1, locator: "followers of Euclid"}, {source: S2, locator: "pupils of Euclid"}], how_known: "MacTutor and Britannica Kids."}
  early_mathematics: {value: "advanced mathematics", certainty: 0.7, cites: [{source: S1, locator: "Alexandria"}], how_known: "The Alexandrian study. The childhood syllabus is not described."}
  early_geometric_style_reasoning: {value: "Study in the Euclidean tradition.", certainty: 0.7, cites: [{source: S1, locator: "Euclid"}], how_known: "MacTutor."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "P39: the lasting book is undated, so the span stays UNKNOWN."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how mathematics stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened. The prefaces quoted by MacTutor are about the book, not about God."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: PLATO, reason: "Not stated. A view about mathematical objects would not by itself score B (P16)."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). He is a mathematician, not a scientist under P30. P16: mathematics alone does not score B. The lost work on the burning mirror is optics. It was not listed as a lasting contribution, and no sentence of his on whether physical events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A stays unknown. B stays below the bar because the work is mathematics. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Greek, of Perga.", certainty: 0.7, cites: [{source: S1, locator: "Greek"}], how_known: "MacTutor. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "P39: undated lasting book."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The first lasting year is unknown."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown. B is below the bar.", certainty: 0.7, cites: [{source: S1, locator: "Apollonius"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "Conics is a geometric treatise.", certainty: 0.7, cites: [{source: S1, locator: "Conics"}], how_known: "MacTutor. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "Alexandria"}], how_known: "The Alexandrian study is adulthood or late youth. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Apollonius"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A mathematician with A unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The mathematics is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Alexandria", role: "student and teacher", kind: other, certainty: 1.0, cites: [{source: S1, locator: "Alexandria"}, {source: S2, locator: "Alexandria"}], how_known: "MacTutor and Britannica Kids."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 472"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth year differs between MacTutor and Britannica Kids."
    - "Conics was not opened."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."

sources:
  - id: S1
    type: secondary
    kind: other
    author: "J. J. O'Connor and E. F. Robertson, MacTutor"
    citation: "O'Connor, J. J., and Robertson, E. F. Apollonius of Perga. MacTutor History of Mathematics. Born about 262 BC, Perga. Died about 190 BC, Alexandria. Conics. Prefaces quoted in translation. https://mathshistory.st-andrews.ac.uk/Biographies/Apollonius/"
    url: "https://mathshistory.st-andrews.ac.uk/Biographies/Apollonius/"
    accessed: 2026-12-26
    reliability_note: "A signed MacTutor biography. Used for the life and Conics. The preface quotations were not used to score A."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions, heritage]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Britannica Kids. Apollonius of Perga. Born c. 240 BC, Perga, Pamphylia. Died c. 190, Alexandria. Conics. https://kids.britannica.com/scholars/article/Apollonius-of-Perga/8024"
    url: "https://kids.britannica.com/scholars/article/Apollonius-of-Perga/8024"
    accessed: 2026-12-26
    reliability_note: "An unsigned Britannica Kids entry. Used where it agrees with MacTutor, and named as the alternative on the birth year."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood]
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

# Apollonius of Perga

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Apollonius of Perga was born at Perga. MacTutor says about 262 BC, and Britannica Kids says about 240 BC [S1][S2]. He died about 190 BC at Alexandria [S1][S2]. Conics is the lasting work [S1][S2]. A is unknown. B stays below the bar. He would not plot. The chart image was not redrawn.

## Life and work

Perga, Alexandria, Pergamum, and Ephesus [S1][S2].

## Contribution and impact

The lasting book is undated on the pages used.

## Childhood and education

Study under the followers of Euclid at Alexandria [S1][S2].

## Adult working worldview

No sentence of his on God was opened. A is unknown. B stays below the bar. He would not plot.

## Heritage (context only)

Greek, of Perga [S1].

## Timing

The first lasting year and the age are unknown.

## Lane B notes (labeled belief model)

Conics is a geometric treatise [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God.

## Research log

- 2026-12-26: Read MacTutor and Britannica Kids.
