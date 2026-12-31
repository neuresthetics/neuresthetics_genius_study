---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the 2014 Horgan interview. Asked whether he is religious, he says scientific explanations are more interesting and illuminating. That still does not place or deny God. A German Wikipedia sentence about the truth-content of religious traditions was not found in an opened English transcript. A stays below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from MacTutor and his IAS vita. In the 2014 Horgan interview he says scientific explanations are more interesting and illuminating. That is not a locus. A stays below the bar. B 3 at 0.5 from the positive-energy proof and the string-theory work. Would not plot. Draft, not reviewed."}

identity:
  id: witten-edward
  display_name: "Edward Witten"
  roster:
    canonical_name: "Edward Witten"
    rank: 279
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: physics
    field_bucket: physics
  full_name: {value: "Edward Witten", certainty: 1.0, cites: [{source: S1, locator: "Edward Witten"}, {source: S2, locator: "Edward Witten"}], how_known: "MacTutor and the vita."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1951-08-26", certainty: 0.7, cites: [{source: S1, locator: "26 August 1951"}, {source: S2, locator: "August, 1951"}], how_known: "MacTutor gives the day. The vita gives August 1951. The day rests on one source, so 0.7."}
    place: {value: "Baltimore, Maryland, USA", modern_name: "Baltimore, Maryland, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Baltimore, Maryland, USA"}], how_known: "MacTutor. One source."}
  death:
    date: {value: UNKNOWN, how_known: "The vita and the 2014 interview treat him as living. No death date was in the pages read."}
    place: {value: UNKNOWN, how_known: "No death place was in the pages read."}
  first_lasting_contribution_year: {value: 1981, certainty: 0.7, cites: [{source: S1, locator: "appeared in 1981"}], how_known: "MacTutor says the positive-energy proof appeared in 1981. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1981"}], how_known: "1981 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Maryland, USA"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Institute for Advanced Study"}], how_known: "Princeton and the Institute for Advanced Study. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He"}], how_known: "MacTutor uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S2, locator: "Superstring Theory"}], how_known: "The book named on the vita is in English."}
  occupations: {value: ["physicist", "professor"], certainty: 0.7, cites: [{source: S2, locator: "Professor, School of Natural Sciences"}], how_known: "The vita."}

contribution:
  primary_domain: physics
  era_bucket: 20c_late
  fields: {value: ["mathematical physics", "string theory"], certainty: 0.7, cites: [{source: S1, locator: "mathematical physicist"}, {source: S2, locator: "Superstring Theory"}], how_known: "MacTutor and the vita. The dated window used is 1981 to 1987. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "A proof of the positive-energy theorem in general relativity", year: 1981, kind: theory, lasting: "MacTutor says this was the first major contribution that led to the Fields Medal.", certainty: 0.7, cites: [{source: S1, locator: "1981"}], how_known: "MacTutor."}
    - {value: "Supersymmetry and Morse theory", year: 1984, kind: theory, lasting: "MacTutor, quoting Atiyah, says the paper is obligatory reading for geometers interested in modern quantum field theory, and that it contains a proof of the Morse inequalities.", certainty: 0.7, cites: [{source: S1, locator: "1984"}], how_known: "MacTutor."}
    - {value: "Superstring Theory, with Michael B. Green and John H. Schwarz", year: 1987, kind: work, lasting: "The vita lists the two volumes. MacTutor says he has greatly contributed to the modern interest in superstrings.", certainty: 0.7, cites: [{source: S2, locator: "1987"}], how_known: "The vita. This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "Fields Medal, 1990", kind: "honours in lifetime", certainty: 1.0, cites: [{source: S1, locator: "Fields Medal"}, {source: S2, locator: "Fields Medal, International Union of Mathematicians 1990"}], how_known: "MacTutor and the vita."}
  major_works:
    - {value: "Superstring Theory, volumes 1 and 2", year: 1987, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1987"}], how_known: "The vita."}
  honours:
    - {value: "Fields Medal", year: 1990, certainty: 1.0, cites: [{source: S1, locator: "1990"}, {source: S2, locator: "1990"}], how_known: "Two sources."}
  definition_fit: {value: "clearly meets", rationale: "The positive-energy proof, the Morse-theory paper, and the string-theory work are lasting original work. The Fields Medal marks the recognition.", certainty: 0.7, cites: [{source: S1, locator: "profound impact on contemporary mathematics"}], how_known: "MacTutor, quoting Atiyah."}

childhood:
  family_religion: {value: "MacTutor says he was born into a Jewish family.", certainty: 0.7, cites: [{source: S1, locator: "Jewish family"}], how_known: "MacTutor. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Mother Lorraine W. Witten. Father Louis Witten, a theoretical physicist.", certainty: 0.7, cites: [{source: S1, locator: "Louis Witten"}], how_known: "MacTutor."}
  household_circumstances: {value: UNKNOWN, how_known: "Not stated."}
  schooling:
    - {value: "Brandeis University, B.A., 1971.", stage: university, years: "to 1971", certainty: 1.0, cites: [{source: S1, locator: "B.A. in 1971"}, {source: S2, locator: "BA Brandeis University 1971"}], how_known: "MacTutor and the vita."}
    - {value: "Princeton University, M.A. 1974, Ph.D. 1976.", stage: university, years: "to 1976", certainty: 1.0, cites: [{source: S1, locator: "Ph.D. in 1976"}, {source: S2, locator: "PhD Princeton University 1976"}], how_known: "MacTutor and the vita."}
  early_mathematics: {value: UNKNOWN, how_known: "The pages read do not state the level before about 18."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "His father was a theoretical physicist.", certainty: 0.7, cites: [{source: S1, locator: "theoretical physicist"}], how_known: "MacTutor."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1981-1987", certainty: 0.7, cites: [{source: S1, locator: "1981"}, {source: S2, locator: "1987"}], how_known: "From the positive-energy proof to Superstring Theory."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "Asked whether he is religious, and whether science and religion are compatible, he says he considers scientific explanations to be more interesting and illuminating.", certainty: 0.7, cites: [{source: S3, locator: "more interesting and illuminating"}], how_known: "The 2014 email interview, printed by Scientific American."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "He says scientific explanations are more interesting and illuminating. He does not say atheist, and he does not say there is no God. He does not suspend judgment in so many words. ATHE and AGNOS were considered and not coded.", note: "A preference for scientific explanations is not a code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Against: he does not deny God. He ranks scientific explanations as more interesting."}
    - {code: AGNOS, reason: "Against: he does not say he suspends judgment."}
    - {code: JUDA, reason: "The family origin. Not an adult confession in the pages read."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The 2014 answer does not place a God and does not deny one. P20: an unsettled locus stays below the bar.", note: "The religion answer was the passage checked.", alternatives: [{value: 4, note: "If preferring scientific explanations is a denial of God, A is 4. He does not say there is no God.", cites: [{source: S3, locator: "Are you religious"}]}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, support: corroborated, cites: [{source: S1, locator: "positive mass"}, {source: S2, locator: "Superstring Theory"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30): the 1981 proof is a result about general relativity, and the 1987 book is string theory. No sentence of his was read that says the order of nature has no exceptions. The 2014 interview says experiments that disprove theories are part of science. That is a method, not a no-exception claim. P35: the work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the string-theory work is read as an exceptionless account, B is 4. The pages do not say that.", cites: [{source: S2, locator: "Superstring Theory"}]}], rationale: "Leans LIO, from the work alone: a theorem in general relativity and a candidate unified theory of interactions. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "He says scientific explanations are more interesting. He does not rank revelation against observation."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "He would not plot."}
  statements:
    - text: "I consider scientific explanations to be more interesting and illuminating."
      cites: [{source: S3, locator: "more interesting and illuminating"}]
      date: "2014-09-22"
      context: "Email answers to John Horgan, printed in Scientific American. The question was: Are you religious? Do you think science and religion are compatible?"
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "The magazine page. The emails were not seen separately from that page."
    - text: "Experiments that disprove theories are an important part of the scientific process."
      cites: [{source: S3, locator: "disprove theories"}]
      date: "2014-09-22"
      context: "The same interview, answering a question about falsifiability."
      axes: [B_cause]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "Used as a method sentence. It does not say nature has no exceptions."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The 2014 answer prefers scientific explanations and does not deny God. B is 3 at 0.5 from the work. He would not plot."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born into a Jewish family in Baltimore.", certainty: 0.7, cites: [{source: S1, locator: "Jewish family"}], how_known: "MacTutor. Context only."}
  religious_heritage_by_birth: {value: "Jewish family.", certainty: 0.7, cites: [{source: S1, locator: "Jewish family"}], how_known: "MacTutor. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1981-1987", certainty: 0.7, cites: [{source: S1, locator: "1981"}, {source: S2, locator: "1987"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 30, certainty: 0.5, cites: [{source: S1, locator: "1951"}, {source: S1, locator: "1981"}], how_known: "1981 minus 1951. The birth day is 0.7, and the month of the 1981 paper was not used, so the age is held at 0.5."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work, which is not an LIO-type view. A is below the bar."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The 2014 answer is not scored at 3 or 4, and the physics is an inference.", certainty: 0.7, cites: [{source: S3, locator: "more interesting and illuminating"}, {source: S1, locator: "1981"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The 2014 interview is after the 1981-1987 span. No change of view is documented, so it counts for the span (P31), and it still does not settle A.", certainty: 0.5, cites: [{source: S3, locator: "more interesting and illuminating"}], how_known: "No earlier own-voice statement on God was read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The Morse-theory paper and the string-theory work are mathematical.", certainty: 0.7, cites: [{source: S1, locator: "Morse inequalities"}], how_known: "MacTutor. Lane B only."}
  form_acquired: {value: "adulthood, before major work", certainty: 0.5, cites: [{source: S2, locator: "PhD Princeton University 1976"}], how_known: "The doctorate is 1976, before 1981. Lane B only."}
  circle_present: {value: "no", rationale: "No sentence identifies God with nature.", certainty: 0.7, cites: [{source: S3, locator: "more interesting and illuminating"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A preference for scientific explanations, with no scored locus, is not the mid-basin shape."
  notes: "The interview is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "Asked whether he is religious, he says scientific explanations are more interesting and illuminating. He does not say atheist, agnostic, or no religion."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "No adult stated affiliation was settled, so there is nothing to compare."

institutions:
  - {value: "Institute for Advanced Study", role: "professor, later emeritus", years: "from 1987", kind: "research institute", certainty: 0.7, cites: [{source: S2, locator: "Sept. 1987"}], how_known: "The vita."}
  - {value: "Princeton University", role: "professor of physics", years: "1980-1987", kind: university, certainty: 1.0, cites: [{source: S1, locator: "September 1980"}, {source: S2, locator: "Sept. 1980-Aug. 1987"}], how_known: "MacTutor and the vita."}
collaborators:
  - {value: "Michael B. Green", relation: collaborator, note: "Superstring Theory, 1987", certainty: 0.7, cites: [{source: S2, locator: "M. B. Green"}], how_known: "The vita. Green is not checked here against the roster."}
  - {value: "John H. Schwarz", relation: collaborator, note: "Superstring Theory, 1987", certainty: 0.7, cites: [{source: S2, locator: "J. H. Schwarz"}], how_known: "The vita. Schwarz is not checked here against the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 279"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth day is on MacTutor only. The vita gives August 1951."
    - "The 2003 Odifreddi interview was seen only as a later web copy and was not used."
  open_questions:
    - "A sentence that says there is no God, or that he suspends judgment."
    - "A sentence that says the laws have no exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "J. J. O'Connor and E. F. Robertson"
    citation: "O'Connor, J. J., and E. F. Robertson. 'Edward Witten.' MacTutor History of Mathematics. Last update September 2009. Born 26 August 1951, Baltimore. Positive-energy proof, 1981. Supersymmetry and Morse theory, 1984. Fields Medal, 1990. https://mathshistory.st-andrews.ac.uk/Biographies/Witten/"
    url: "https://mathshistory.st-andrews.ac.uk/Biographies/Witten/"
    accessed: 2026-12-26
    reliability_note: "The MacTutor biography."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions]
  - id: S2
    type: primary
    kind: "institutional page"
    author: "Edward Witten"
    citation: "Witten, Edward. Vita. Institute for Advanced Study. Born August 1951. Ph.D. Princeton 1976. Professor at the Institute from September 1987. Superstring Theory, with Green and Schwarz, 1987. Fields Medal 1990. https://www.sns.ias.edu/~witten/vita.html"
    url: "https://www.sns.ias.edu/~witten/vita.html"
    accessed: 2026-12-26
    reliability_note: "His vita on the Institute site."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S3
    type: primary
    kind: other
    author: "Edward Witten, interviewed by John Horgan"
    year: 2014
    citation: "Horgan, John. 'Physics Titan Still Thinks String Theory Is On the Right Track.' Scientific American, 22 September 2014. Witten's email answers. 'I consider scientific explanations to be more interesting and illuminating.' https://www.scientificamerican.com/blog/cross-check/physics-titan-still-thinks-string-theory-is-on-the-right-track/"
    url: "https://www.scientificamerican.com/blog/cross-check/physics-titan-still-thinks-string-theory-is-on-the-right-track/"
    accessed: 2026-12-26
    reliability_note: "His email answers, printed by the interviewer. The emails were not seen apart from the page."
    source_quality: "primary / own words"
    used_for: [worldview, timing]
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

# Edward Witten

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Edward Witten was born on 26 August 1951 in Baltimore [S1]. He proved a positive-energy theorem and worked on string theory [S1] [S2]. In 2014 he said scientific explanations are more interesting and illuminating [S3]. A stays below the bar. B is 3 at 0.5 from the work. He would not plot. The chart image was not redrawn.

## Life and work

Brandeis, Princeton, and the Institute for Advanced Study [S1] [S2]. The pages read treat him as living.

## Contribution and impact

The span used is 1981 to 1987. The coarse band is 20c_late. The Fields Medal is 1990 [S1].

## Childhood and education

A Jewish family. The father was a theoretical physicist [S1]. Brandeis, then Princeton [S2].

## Adult working worldview

He prefers scientific explanations [S3]. He does not deny God in that answer. A stays below the bar. B is 3 at 0.5. He would not plot.

## Heritage (context only)

Born into a Jewish family [S1]. Context only.

## Timing

The first lasting year is 1981 [S1]. The 2014 interview is after the span and does not settle A.

## Lane B notes (labeled belief model)

The Morse-theory paper is mathematical [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that denies God, or that says the laws have no exceptions.

## Research log

- 2026-12-31: Re-read the 2014 Horgan interview. A stays below the bar. The Newton Medal interview video was not transcribed in this pass.
- 2026-12-26: Read MacTutor, the IAS vita, and the 2014 Horgan interview. A stays below the bar. B is 3 at 0.5. The chart image was not redrawn.
