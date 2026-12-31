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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Elkan Blout's NAS memoir, Seeman's letter excerpts, and a 1978 Harvard symposium transcript. The memoir and the letters do not give a sentence of his on God. In the symposium transcript he says 'God, why would one bother?' That is an idiom. A moves from unknown to below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article by Leo B. Slater and the Nobel biographical note. A UNKNOWN: neither page gives a sentence of his on God. B 3 at 0.5 from the syntheses (P35). Would not plot. Draft, not reviewed."}

identity:
  id: woodward-robert-burns
  display_name: "Robert Burns Woodward"
  roster:
    canonical_name: "Robert Burns Woodward"
    rank: 379
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: chemistry
    field_bucket: chemistry
  full_name: {value: "Robert Burns Woodward", certainty: 1.0, cites: [{source: S1, locator: "Robert Burns Woodward"}, {source: S2, locator: "Robert Burns Woodward"}], how_known: "Britannica Kids and the Nobel biographical note."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Robert Woodward", kind: other, cites: [{source: S1, locator: "Robert Woodward"}]}

basics:
  birth:
    date: {value: "1917-04-10", certainty: 1.0, cites: [{source: S1, locator: "April 10, 1917"}, {source: S2, locator: "April 10th, 1917"}], how_known: "Both sources."}
    place: {value: "Boston, Massachusetts", modern_name: "Boston, Massachusetts, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "Boston"}, {source: S2, locator: "Boston"}], how_known: "Both sources."}
  death:
    date: {value: "1979-07-08", certainty: 1.0, cites: [{source: S1, locator: "July 8, 1979"}, {source: S2, locator: "July 8, 1979"}], how_known: "Britannica Kids and the Nobel death note."}
    place: {value: "Cambridge, Massachusetts", modern_name: "Cambridge, Massachusetts, United States", certainty: 0.7, cites: [{source: S1, locator: "Cambridge, Mass."}], how_known: "Britannica Kids. One source."}
  first_lasting_contribution_year: {value: 1941, certainty: 0.7, cites: [{source: S1, locator: "1941-42"}], how_known: "The article dates his ultraviolet-absorption generalizations to 1941-42. The start of that range is 1941 (P12)."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1941-42"}], how_known: "1941 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "Massachusetts"}, {source: S2, locator: "Boston"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Harvard"}], how_known: "Harvard. The United States is North America. The Basel institute from 1963 is later and was not used to move the region."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "organic chemistry"}], how_known: "The work described is in English-language chemistry."}
  occupations: {value: ["chemist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "chemist"}], how_known: "The article."}

contribution:
  primary_domain: chemistry
  era_bucket: 20c_late
  fields: {value: ["organic synthesis", "structure determination", "orbital symmetry"], certainty: 0.7, cites: [{source: S1, locator: "1941-42"}, {source: S1, locator: "1971"}], how_known: "From the 1941-42 spectroscopic work to the vitamin B12 synthesis in 1971. Most years of 1941-1971 fall in 1950-1999, so the coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Generalizations relating ultraviolet absorption to organic structure, 1941-42", year: 1941, kind: theory, lasting: "The article says these generalizations created new utility for routine spectroscopic measurements.", certainty: 0.7, cites: [{source: S1, locator: "1941-42"}], how_known: "The article. He is a scientist under P30: the lasting work is a result about chemical structure and reactions."}
    - {value: "Syntheses of cholesterol and cortisone", year: 1951, kind: discovery, lasting: "The article says he completed one of the first total syntheses of these steroids in 1951.", certainty: 0.7, cites: [{source: S1, locator: "1951"}], how_known: "The article."}
    - {value: "Synthesis of vitamin B12, with Albert Eschenmoser", year: 1971, kind: discovery, lasting: "The article says the synthesis was completed in 1971 by a sequence of more than 100 reactions.", certainty: 0.7, cites: [{source: S1, locator: "1971"}], how_known: "The article."}
  evidence_of_impact:
    - {value: "Nobel Prize in Chemistry, 1965, for achievements in the art of organic synthesis. The article's wording of the citation says organic chemistry.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1965"}], how_known: "The article. The Nobel facts page, seen in search, said organic synthesis. The article wording is the one used."}
  major_works:
    - {value: "The vitamin B12 synthesis", year: 1971, kind: other, certainty: 0.7, cites: [{source: S1, locator: "1971"}], how_known: "The article. The papers were not opened."}
  honours:
    - {value: "Nobel Prize in Chemistry", year: 1965, certainty: 0.7, cites: [{source: S1, locator: "1965"}], how_known: "The article."}
  definition_fit: {value: "clearly meets", rationale: "The syntheses are lasting original work in chemistry. The Nobel Prize marks the standing.", certainty: 0.7, cites: [{source: S1, locator: "Nobel Prize"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Neither page names the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Mother Margaret Burns, a native of Glasgow. Father Arthur Woodward, who died in October 1918.", role: parents, certainty: 0.7, cites: [{source: S2, locator: "Margaret Burns"}], how_known: "The Nobel note."}
  household_circumstances: {value: "Public schools of Quincy, a suburb of Boston. The father died when the boy was about one.", certainty: 0.7, cites: [{source: S2, locator: "Quincy"}], how_known: "The Nobel note."}
  schooling:
    - {value: "Public schools of Quincy.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S2, locator: "Quincy"}], how_known: "The Nobel note."}
    - {value: "Massachusetts Institute of Technology from 1933. Bachelor's 1936, doctorate 1937.", stage: university, years: "1933-1937", certainty: 0.7, cites: [{source: S1, locator: "1933"}, {source: S2, locator: "1937"}], how_known: "Both sources."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "At 14 he bought Gattermann's Practical Methods of Organic Chemistry and asked Verlag Chemie for journal issues.", year: 1931, age: 14, certainty: 0.7, cites: [{source: S1, locator: "age 14"}], how_known: "The article. 1931 is 1917 plus 14."}
  key_early_reading:
    - {value: "Ludwig Gattermann, Practical Methods of Organic Chemistry.", certainty: 0.7, cites: [{source: S1, locator: "Gattermann"}], how_known: "The article."}
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Boston"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1941-1971", certainty: 0.7, cites: [{source: S1, locator: "1941-42"}, {source: S1, locator: "1971"}], how_known: "From the spectroscopic work to the vitamin B12 synthesis. He died in 1979. The erythromycin work at his death was not dated as a completed contribution."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages read do not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica Kids article and the Nobel biographical note. Neither gives a sentence of his on God."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Not stated on the pages used."}
    - {code: CHRIST, reason: "Not stated on the pages used."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The 1978 symposium transcript has him say 'God, why would one bother?' That is an idiom. It does not say where God is, or that there is no God. The NAS memoir and the letter excerpts do not place or deny God.", note: "The idiom is the evidence, and it is not a locus.", cites: [{source: S4, locator: "God, why would one bother"}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "organic synthesis"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the syntheses are B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the syntheses are read as an exceptionless account of those reactions, B is 4. The article does not say that.", cites: [{source: S1, locator: "1951"}]}], rationale: "Leans LIO, from the work alone: the syntheses treat complex molecules as buildable by planned sequences of reactions. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. Coder's call: B 3 at 0.5 from the work. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Mother a native of Glasgow. Father of English antecedents.", certainty: 0.7, cites: [{source: S2, locator: "Glasgow"}], how_known: "The Nobel note. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1941-1971", certainty: 0.7, cites: [{source: S1, locator: "1941-42"}, {source: S1, locator: "1971"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 24, certainty: 0.7, cites: [{source: S1, locator: "1917"}, {source: S1, locator: "1941-42"}], how_known: "1941 minus 1917, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work. No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored B is an inference. A is unknown.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the article"}, {source: S2, locator: "the note"}], how_known: "The pages read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work plans sequences of reactions from structure.", certainty: 0.7, cites: [{source: S1, locator: "organic synthesis"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "age 14"}], how_known: "The chemistry reading begins before 18. The lasting papers are adulthood. Held at 0.5. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A synthesis with the locus unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The childhood chemistry is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Britannica article and the Nobel note do not state an adult religious affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Massachusetts Institute of Technology", role: "student, doctorate 1937", kind: university, years: "1933-1937", certainty: 0.7, cites: [{source: S1, locator: "Massachusetts Institute of Technology"}], how_known: "The article."}
  - {value: "Harvard University", role: "faculty from 1937 until his death", kind: university, years: "1937-1979", certainty: 0.7, cites: [{source: S1, locator: "Harvard University"}], how_known: "The article."}
  - {value: "Woodward Research Institute, Basel", role: "director from 1963", kind: "research institute", years: "from 1963", certainty: 0.7, cites: [{source: S1, locator: "1963"}], how_known: "The article."}
collaborators:
  - {value: "William Doering, on the quinine route", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "William Doering"}], how_known: "The article. No roster id."}
  - {value: "Roald Hoffmann, on orbital symmetry", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Roald Hoffmann"}], how_known: "The article. No roster id."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 379"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Nobel citation wording differs between the Britannica article and the Nobel facts page seen in search. The article wording was used."
    - "The synthesis papers were not opened."
  open_questions:
    - "A sentence of his on God. That could score A."
    - "Open a paper for a sentence on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Leo B. Slater"
    citation: "Slater, Leo B. 'Robert Burns Woodward.' Britannica Kids, Scholars. Born 10 April 1917, Boston. Died 8 July 1979, Cambridge. Cholesterol and cortisone, 1951. Vitamin B12, 1971. Nobel Prize 1965. https://kids.britannica.com/scholars/article/Robert-Burns-Woodward/77435"
    url: "https://kids.britannica.com/scholars/article/Robert-Burns-Woodward/77435"
    accessed: 2026-12-26
    reliability_note: "A signed Britannica article. Used for the life and the work."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Robert Burns Woodward"
    year: 1965
    citation: "Woodward, Robert B. Biographical note. NobelPrize.org. Born 10 April 1917, Boston. Died 8 July 1979. https://www.nobelprize.org/prizes/chemistry/1965/woodward/biographical/"
    url: "https://www.nobelprize.org/prizes/chemistry/1965/woodward/biographical/"
    accessed: 2026-12-26
    reliability_note: "His autobiographical note, with a death note added by the Nobel site. Used for the birth, the parents, and the check for a sentence on God."
    source_quality: "primary / own words"
    used_for: [identity, basics, childhood, heritage, worldview]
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
  - id: S4
    type: primary
    kind: other
    author: "Robert Burns Woodward"
    citation: "Woodward, R. B. Remarks at the Harvard Chemistry Department Alumni Symposium, 6 March 1978. Computer transcript, Science History Institute. 'God, why would one bother?' https://digital.sciencehistory.org/download/lds1gfw/transcript_html"
    url: "https://digital.sciencehistory.org/download/lds1gfw/transcript_html"
    accessed: 2026-12-31
    reliability_note: "A computer transcript of his remarks. The God line is an idiom. Not used to score A."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Robert Burns Woodward

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Robert Burns Woodward was born on 10 April 1917 in Boston and died on 8 July 1979 in Cambridge [S1] [S2]. The spectroscopic work begins in 1941 [S1]. No sentence of his on God was read. A is unknown. B is 3 at 0.5 from the work. He would not plot. The chart image was not redrawn.

## Life and work

Boston, MIT, Harvard, and Basel [S1] [S2].

## Contribution and impact

The span used is 1941 to 1971. The coarse band is 20c_late. The Nobel Prize is 1965 [S1].

## Childhood and education

Quincy, then MIT [S2] [S1]. The household religion was not stated.

## Adult working worldview

No sentence of his on God was read. A is unknown. The syntheses support B 3 at 0.5. He would not plot.

## Heritage (context only)

The parents' origins are context only [S2].

## Timing

He was 24 in 1941 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work plans sequences of reactions [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. The papers.

## Research log

- 2026-12-31: Read the NAS memoir, the letter excerpts, and the 1978 symposium transcript. The God line is an idiom. A moves to below the bar.
- 2026-12-26: Read the Britannica Kids scholars article by Leo B. Slater and the Nobel biographical note. Neither page gives a sentence on God.
