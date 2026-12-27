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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Universalis and the Kingston Cahiers page. A 4 at 0.7 from the Athens lecture of 30 January 2008: being can be thought as the infinite without God, and there is neither God nor atoms. B UNKNOWN. mid_basin false because A is 4. Would not plot. Draft, not reviewed."}

identity:
  id: badiou-alain
  display_name: "Alain Badiou"
  roster:
    canonical_name: "Alain Badiou"
    rank: 431
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Alain Badiou", certainty: 1.0, cites: [{source: S1, locator: "Alain Badiou"}, {source: S2, locator: "Alain Badiou"}], how_known: "Universalis and the Kingston page."}
  native_name: {value: UNKNOWN, how_known: "The name is the same in French."}
  aliases: []

basics:
  birth:
    date: {value: "1937", certainty: 1.0, cites: [{source: S1, locator: "1937"}, {source: S2, locator: "1937"}], how_known: "Both sources give 1937. The day was not on the pages used."}
    place: {value: "Rabat, Morocco", modern_name: "Rabat, Morocco", polity_then: "French Morocco", certainty: 1.0, cites: [{source: S1, locator: "Rabat"}, {source: S2, locator: "Rabat"}], how_known: "Both sources."}
  death:
    date: {value: UNKNOWN, how_known: "Universalis speaks of him in the present. He is living. No death date was read."}
    place: {value: UNKNOWN, how_known: "He is living."}
  first_lasting_contribution_year: {value: 1988, certainty: 0.7, cites: [{source: S1, locator: "1988"}, {source: S2, locator: "1988"}], how_known: "Both sources date L'Être et l'événement to 1988. Earlier books are named on the Kingston page and were not used to start the year, because that page does not mark them as the lasting work."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1988"}], how_known: "1988 is in this bucket (P2)."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 1.0, cites: [{source: S1, locator: "Rabat"}, {source: S2, locator: "Morocco"}], how_known: "Morocco is Middle East and North Africa in the region list."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Paris-VIII"}], how_known: "Paris. France is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "le philosophe"}], how_known: "Universalis uses the masculine form."}
  languages_of_work: {value: [French], certainty: 0.7, cites: [{source: S3, locator: "the lecture"}], how_known: "The lecture and the books named are French."}
  occupations: {value: ["philosopher", "professor", "novelist"], certainty: 0.7, cites: [{source: S1, locator: "Romancier"}], how_known: "Universalis."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_late
  fields: {value: ["ontology", "set theory", "political philosophy"], certainty: 0.7, cites: [{source: S1, locator: "1988"}, {source: S1, locator: "2006"}], how_known: "From L'Être et l'événement in 1988 to Logiques des mondes in 2006. The Athens lecture of 2008 continues the same project. Most of the dated window 1988-2008 is 2000 or later only at the end. Counting 1988 through 2006, more years fall before 2000. The coarse band is 20c_late if the window ends in 2006. The lecture is 2008 and was not listed as a lasting contribution. The band used is 20c_late."}
  lasting_original_contributions:
    - {value: "L'Être et l'événement", year: 1988, kind: work, lasting: "Universalis says the book sets out a doctrine of truth compatible with the irreducible multiplicity of being.", certainty: 0.7, cites: [{source: S1, locator: "1988"}], how_known: "Universalis. The book was not opened. He is not a scientist under P30."}
    - {value: "Logiques des mondes", year: 2006, kind: work, lasting: "Universalis says the book continues the project with a logic of appearing.", certainty: 0.7, cites: [{source: S1, locator: "2006"}], how_known: "Universalis. The book was not opened."}
  evidence_of_impact:
    - {value: "Universalis calls the work a major oeuvre, faithful to philosophy as a system.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "œuvre majeure"}], how_known: "Elie During's Universalis article."}
  major_works:
    - {value: "L'Être et l'événement", year: 1988, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1988"}], how_known: "Universalis. Not opened."}
    - {value: "Logiques des mondes", year: 2006, kind: book, certainty: 0.7, cites: [{source: S1, locator: "2006"}], how_known: "Universalis. Not opened."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The two books are lasting original work in philosophy. Universalis marks the standing.", certainty: 0.7, cites: [{source: S1, locator: "œuvre majeure"}], how_known: "Universalis."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages read do not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Rabat is the birthplace. The household is not described on the pages used."}
  schooling:
    - {value: "École normale supérieure.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "École normale supérieure"}], how_known: "Universalis. The years differ on the Kingston page, which gives 1957-1961, and were not settled here."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1988-2006", certainty: 0.7, cites: [{source: S1, locator: "1988"}, {source: S1, locator: "2006"}], how_known: "From L'Être et l'événement to Logiques des mondes. He is living, and later work was not used to extend the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The lecture separates ontology from theology. It does not say how science stands to religion."}
  primary_system: {value: ATHE, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "sans Dieu"}, {source: S3, locator: "ni Dieu, ni atomes"}], how_known: "The Athens lecture says being can be thought as the infinite without God, and that one can say neither God nor atoms. The page is a transcription of a video, so not 1.0. The lecture is 2008, after the 1988-2006 span. No change of view is documented, so the sentences count for the span.", alternatives: [{value: BELOW_THRESHOLD, note: "If 'without God' only means that ontology does not need God as a concept, and does not deny God, the code stays below the bar. He also says there is no transcendent unity that guarantees being, and neither God nor atoms.", cites: [{source: S3, locator: "unité transcendante"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Being without God, and neither God nor atoms."}
    - {code: AGNOS, reason: "Against: he does not suspend judgment. He says without God."}
    - {code: CHRIST, reason: "Against: the lecture separates the philosophy from theology."}
  lio_axes:
    A_locus: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "sans Dieu"}, {source: S3, locator: "ni Dieu, ni atomes"}], how_known: "The lecture is a public talk, transcribed from video, so not 1.0. He says being can be thought as the infinite without God, that there is no transcendent unity that guarantees being, and neither God nor atoms.", alternatives: [{value: BELOW_THRESHOLD, note: "If the sentences only say that ontology does not need God, A stays below the bar. He says neither God nor atoms, and no transcendent unity.", cites: [{source: S3, locator: "ni Dieu, ni atomes"}]}], rationale: "At the pole of no God. Being is multiplicity without the One, and without a transcendent unity. Not a God placed in the world."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). The lecture is about being and the One. It does not say whether physical events have exceptions. L'Être et l'événement was not opened."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "The lecture does not rank revelation against observation."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S3, locator: "sans Dieu"}], how_known: "A is 4 at 0.7. The false branch uses A only (P10). The named alternative would leave A below the bar, and the value is 4.", note: "B is unknown. He would not plot. He is not a mid-basin theist."}
  statements:
    - text: "On peut penser l'être est l'infini sans Dieu, c'est-à-dire sans l'Un."
      cites: [{source: S3, locator: "sans Dieu"}]
      date: "2008-01-30"
      context: "Lecture at the National Technical University of Athens, 30 January 2008, introducing L'Être et l'événement and Logiques des mondes. He has just said that God is the name of a relation between the One and the infinite."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "A transcription of the video, by R. Lopinska, read on a web page. In English: one can think being as the infinite without God, that is, without the One."
    - text: "Donc on peut dire, ni Dieu, ni atomes."
      cites: [{source: S3, locator: "ni Dieu, ni atomes"}]
      date: "2008-01-30"
      context: "The same lecture, after he says there is no transcendent unity that guarantees being, and no irreducible units that compose multiplicity."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Same transcription. In English: so one can say, neither God nor atoms."
  changes_over_life: []
  coder_notes: "Coder's call: ATHE and A 4 at 0.7 from the Athens lecture. B stays unknown. mid_basin is false because A is 4. He would not plot. L'Être et l'événement was not opened. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1988-2006", certainty: 0.7, cites: [{source: S1, locator: "1988"}, {source: S1, locator: "2006"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 51, certainty: 0.7, cites: [{source: S1, locator: "1937"}, {source: S1, locator: "1988"}], how_known: "1988 minus 1937, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: "The Athens lecture: being without God, and neither God nor atoms.", year: 2008, certainty: 0.5, cites: [{source: S3, locator: "2008"}], how_known: "The lecture year. L'Être et l'événement was not opened for an earlier sentence. Earlier works not read."}
  lio_views_relative_to_major_work: {value: "after major work", rationale: "2008 is after the span that ends in 2006. No change of view is documented.", certainty: 0.5, cites: [{source: S3, locator: "2008"}], how_known: "The lecture date. Earlier works not read."}
  worldview_during_major_work: {value: "The lecture is 2008, after the span used. No change of view is documented.", certainty: 0.5, cites: [{source: S3, locator: "2008"}], how_known: "The lecture."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work uses set theory as ontology.", certainty: 0.7, cites: [{source: S1, locator: "théorie des ensembles"}], how_known: "Universalis. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "École normale supérieure"}], how_known: "The school is adulthood. Lane B only."}
  circle_present: {value: "no", rationale: "The lecture says being without God. It does not identify a God with the world.", certainty: 0.7, cites: [{source: S3, locator: "sans Dieu"}], how_known: "The lecture. Lane B only."}
  reading: "Lane B, as belief, not a finding. An atheist locus with B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The lecture is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "The Athens lecture says being can be thought without God, and neither God nor atoms. It does not use the word atheist."
    cites: [{source: S3, locator: "sans Dieu"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his working years."
  practice_gap:
    gap: aligned
    evidence: "The lecture separates the philosophy from God. No document read endorses a church office of his own."
    cites: [{source: S3, locator: "sans Dieu"}]

institutions:
  - {value: "École normale supérieure", role: "student", kind: university, certainty: 0.7, cites: [{source: S1, locator: "École normale supérieure"}], how_known: "Universalis."}
  - {value: "Université de Paris-VIII", role: "professor", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Paris-VIII"}], how_known: "Universalis."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 431"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth day was not on the pages used. The year is 1937."
    - "The Athens text is a transcription of a video, read on a web page."
    - "L'Être et l'événement was not opened. A search of one English PDF of that book did not find the sentence 'There is no God'."
  open_questions:
    - "Open L'Être et l'événement for a sentence on God or on physical events."
    - "A sentence of his on whether events have exceptions. That could score B."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Elie During"
    citation: "During, Elie. 'Badiou, Alain (1937- ).' Encyclopaedia Universalis. Born 1937, Rabat. École normale supérieure. Paris-VIII. L'Être et l'événement, 1988. Logiques des mondes, 2006. https://www.universalis.fr/encyclopedie/alain-badiou/"
    url: "https://www.universalis.fr/encyclopedie/alain-badiou/"
    accessed: 2026-12-26
    reliability_note: "A signed encyclopedia article. Used for the life and the two books."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
  - id: S2
    type: tertiary
    kind: "institutional page"
    author: "Cahiers pour l'Analyse, Kingston University"
    citation: "Kingston University. 'Alain Badiou (1937- ).' Cahiers pour l'Analyse. Born in Rabat, Morocco, in 1937. L'Être et l'événement, 1988. Logiques des mondes, 2006. https://cahiers.kingston.ac.uk/names/badiou.html"
    url: "https://cahiers.kingston.ac.uk/names/badiou.html"
    accessed: 2026-12-26
    reliability_note: "A university project page. Used with Universalis for the birth year, the birth place, and the book years."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution]
  - id: S3
    type: primary
    kind: other
    author: "Alain Badiou"
    year: 2008
    citation: "Badiou, Alain. 'Introduction à L'Être et l'événement et à Logiques des mondes.' Lecture, National Technical University of Athens, 30 January 2008. Transcription by R. Lopinska. http://www.entretemps.asso.fr/Badiou/Athenes.htm"
    url: "http://www.entretemps.asso.fr/Badiou/Athenes.htm"
    accessed: 2026-12-26
    reliability_note: "A transcription of his lecture, read on a web page. Used for A and the code."
    source_quality: "unofficial web copy"
    used_for: [worldview, religion_conformity, timing]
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

# Alain Badiou

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alain Badiou was born in 1937 in Rabat [S1] [S2]. He is living. L'Être et l'événement is 1988 [S1]. In a lecture at Athens on 30 January 2008 he says being can be thought as the infinite without God, and neither God nor atoms [S3]. primary_system is ATHE at 0.7. A is 4 at 0.7. B is unknown. mid_basin is false. He would not plot. The chart image was not redrawn.

## Life and work

Rabat, the École normale supérieure, and Paris [S1].

## Contribution and impact

The span used is 1988 to 2006. The coarse band is 20c_late.

## Childhood and education

The household religion was not stated. The École normale supérieure is named [S1].

## Adult working worldview

The lecture says being without God, and neither God nor atoms [S3]. A is 4. No sentence on whether physical events have exceptions was read. B is unknown. He would not plot.

## Heritage (context only)

No heritage line was taken from the pages used.

## Timing

He was 51 in 1988. The lecture is 2008, after the span used. Earlier books were not opened.

## Lane B notes (labeled belief model)

The work uses set theory [S1]. No circle was scored. Belief, not a finding.

## Open questions

L'Être et l'événement. A sentence on physical events.

## Research log

- 2026-12-26: Read Universalis, the Kingston page, and the Athens lecture transcription. Searched one English PDF of Being and Event and did not find the sentence "There is no God" in that extract. The French book was not opened.
