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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Eric Martin's quotation of The Tyranny of Science, page 26. Asked whether he believes in God, the printed answer is that he does not know, that he is not an atheist or a conceited agnostic, and that he has a feeling some kind of supreme bastard is around. The book was not opened. Martin notes that Oberheim says the printed words were revised after the spoken answer. The answer does not place God and does not deny God. A stays below the bar (P38). Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Stanford Encyclopedia and Encyclopedia.com. In Horgan's 1992 interview he says he is not sure whether he is religious, and that God is emanations. A stays below the bar. B stays unknown. Would not plot. Draft, not reviewed."}

identity:
  id: feyerabend-paul
  display_name: "Paul Feyerabend"
  roster:
    canonical_name: "Paul Feyerabend"
    rank: 1099
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: philosophy-science
    field_bucket: philosophy
  full_name: {value: "Paul Karl Feyerabend", certainty: 0.7, cites: [{source: S2, locator: "Paul Karl Feyerabend"}], how_known: "Encyclopedia.com. The Stanford Encyclopedia uses Paul Feyerabend."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1924-01-13", certainty: 0.7, cites: [{source: S2, locator: "13 January 1924"}, {source: S1, locator: "1924"}], how_known: "Encyclopedia.com gives the day. The Stanford Encyclopedia gives 1924. The day rests on one source."}
    place: {value: "Vienna, Austria", certainty: 1.0, cites: [{source: S1, locator: "Vienna"}, {source: S2, locator: "Vienna, Austria"}], how_known: "Two sources."}
  death:
    date: {value: "1994-02-11", certainty: 0.7, cites: [{source: S2, locator: "11 February 1994"}, {source: S1, locator: "1994"}], how_known: "Encyclopedia.com gives the day. The Stanford Encyclopedia gives 1994."}
    place: {value: "Genolier, Switzerland", certainty: 0.7, cites: [{source: S2, locator: "Genolier, Switzerland"}], how_known: "Encyclopedia.com. One source."}
  first_lasting_contribution_year: {value: 1975, certainty: 0.7, cites: [{source: S2, locator: "Against Method (1975)"}, {source: S1, locator: "1975"}], how_known: "Both pages date the book Against Method to 1975. Encyclopedia.com says an essay form appeared in 1970. The book year is the one used."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1975"}], how_known: "1975 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "Vienna"}, {source: S2, locator: "Austria"}], how_known: "Austria is Western Europe."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Berkeley"}, {source: S1, locator: "Berkeley"}], how_known: "The 1975 book falls in the Berkeley years. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "He"}], how_known: "Encyclopedia.com uses he."}
  languages_of_work: {value: [German, English], certainty: 0.5, cites: [{source: S2, locator: "Against Method"}], how_known: "The book named is in English. The Vienna years are German. Held at 0.5."}
  occupations: {value: ["philosopher"], certainty: 1.0, cites: [{source: S1, locator: "philosopher"}, {source: S2, locator: "philosopher"}], how_known: "Two sources."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_late
  fields: {value: ["philosophy of science"], certainty: 0.7, cites: [{source: S2, locator: "Against Method"}, {source: S1, locator: "Against Method"}], how_known: "The dated window used is 1975. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Against Method", year: 1975, kind: work, lasting: "Encyclopedia.com says he is best known for the epistemological anarchism of this book. The Stanford Encyclopedia calls it his most famous work.", certainty: 1.0, cites: [{source: S1, locator: "Against Method"}, {source: S2, locator: "Against Method (1975)"}], how_known: "Two sources."}
  evidence_of_impact:
    - {value: "The Stanford Encyclopedia: celebrated as one of the most influential philosophers of the twentieth century.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "most influential philosophers"}], how_known: "The Stanford Encyclopedia."}
  major_works:
    - {value: "Against Method", year: 1975, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1975"}, {source: S2, locator: "1975"}], how_known: "Two sources."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Against Method is lasting original work in the philosophy of science.", certainty: 0.7, cites: [{source: S2, locator: "epistemological anarchism"}], how_known: "Encyclopedia.com."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Horgan says he was raised Catholic. That is the interviewer's sentence, not a childhood record on the life pages. Left unknown."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Only child of Rosa Witz, a seamstress, and Paul Feyerabend, a civil servant.", certainty: 0.7, cites: [{source: S2, locator: "Rosa Witz"}, {source: S1, locator: "civil servant and a seamstress"}], how_known: "Encyclopedia.com names the parents. The Stanford chronology names the trades."}
  household_circumstances: {value: UNKNOWN, how_known: "The parents' trades are named. The household means are not described."}
  schooling:
    - {value: "University of Vienna after the war. Ph.D. in 1951.", stage: university, years: "to 1951", certainty: 0.7, cites: [{source: S2, locator: "1951"}], how_known: "Encyclopedia.com."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events:
    - {value: "Wounded in 1945 while retreating from the Russian army. Encyclopedia.com says he walked with crutches or a stick afterward.", certainty: 0.7, cites: [{source: S2, locator: "1945"}], how_known: "Encyclopedia.com."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1975", certainty: 0.7, cites: [{source: S2, locator: "1975"}, {source: S1, locator: "1975"}], how_known: "The book year."}
  nominal_affiliations:
    - {value: "Horgan says he was raised Catholic and later became an adamant atheist. Those are the interviewer's sentences.", certainty: 0.5, cites: [{source: S3, locator: "Raised Catholic"}], how_known: "Horgan's account of the 1992 meeting. Not scored as Feyerabend's own words."}
  self_described_science_religion_relation: {value: "In the 1992 meeting he says science should not be first, and that the other side should get in as much evidence as possible. He does not rank God and nature on a question of fact.", certainty: 0.5, cites: [{source: S3, locator: "science is first"}], how_known: "(interview) Horgan's later write-up of the meeting."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "(interview) Asked whether he is religious, Horgan reports that he said he was not sure. Horgan also reports the sentence that God is emanations. Not sure does not deny God, and emanations does not confess a church. ATHE and CHRIST were considered and not coded. The meeting is after 1975. No change of view is documented.", note: "The not-sure answer is the passage checked."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Horgan says he became an adamant atheist. Against: that is Horgan's sentence, and the answer reported is 'I'm not sure.'"}
    - {code: AGNOS, reason: "Not sure is close. He does not say he suspends judgment in those words. Not coded."}
    - {code: CHRIST, reason: "Against: the reported answer does not confess Christ."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "(interview) The reported answer is that he is not sure whether he is religious. The emanations sentence does not say where God is, or that there is no God. A secondary quotation of The Tyranny of Science says he does not know whether he believes in God, and that he is not an atheist (S5). That is suspension without a stated disbelief (P38). The book was not opened. A stays below the bar.", note: "Horgan's write-up, and a secondary quotation of the later printed answer."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist under P30: the lasting work is philosophy of science, not a theory of a physical system. The pages read do not say whether events have exceptions."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on divine reward or punishment was scored."}
    D_authority: {value: UNKNOWN, how_known: "The meeting ranks science against other traditions as authorities over people's lives. It does not rank revelation against observation on a question of fact."}
    E_scope: {value: UNKNOWN, how_known: "No sentence on whether one order covers every kind of being was scored (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is unknown. UNKNOWN takes precedence (P19).", note: "He would not plot."}
  statements:
    - text: "I'm not sure"
      cites: [{source: S3, locator: "I'm not sure"}]
      date: "1992"
      context: "Horgan asked whether he was religious, after the sentence that God is emanations. Horgan's 2023 page says this is an updated version of the 1992 piece."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "(interview) Horgan's write-up. A recording was not heard. The answer does not settle A."
    - text: "God is emanations, you know? And they come down and become more and more material."
      cites: [{source: S3, locator: "God is emanations"}]
      date: "1992"
      context: "The same meeting, before the question about religion."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "(interview) The sentence does not place God outside the world or identify God with the world."
    - text: "I don't know. But I am certainly not an atheist or conceited agnostic; it takes a whole life to find out about these matters. I have a feeling that some kind of supreme bastard is around there somewhere. I'm working on it."
      cites: [{source: S5, locator: "Tyranny of Science, 2011, 26"}]
      context: "Printed answer to 'Do you believe in God?' in The Tyranny of Science, as quoted by Eric Martin. The book was not opened. Martin says Oberheim reports these were revised written thoughts, not the spoken answer."
      axes: [A_locus]
      kind: "other"
      verified_against: "secondary quotation"
      verified_on: 2026-12-31
      note: "Secondary quotation. Not used as his words until the book is opened (P26). The quoted answer does not place God."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. Not sure is not a locus. B stays unknown. He would not plot. Killing Time was not opened. The Tyranny of Science answer, known here only from a quotation page, was not used."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born in Vienna.", certainty: 0.7, cites: [{source: S2, locator: "Vienna"}], how_known: "Encyclopedia.com. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated on the life pages."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1975", certainty: 0.7, cites: [{source: S2, locator: "1975"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 51, certainty: 0.7, cites: [{source: S2, locator: "1924"}, {source: S2, locator: "1975"}], how_known: "1975 minus 1924 (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No statement was scored at 3 or 4.", certainty: 0.7, cites: [{source: S3, locator: "I'm not sure"}], how_known: "The meeting."}
  worldview_during_major_work: {value: "The meeting is 1992, after 1975. No change of view is documented. It did not settle A.", certainty: 0.5, cites: [{source: S3, locator: "1992"}], how_known: "Horgan."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is a philosophy of method.", certainty: 0.7, cites: [{source: S2, locator: "Against Method"}], how_known: "Encyclopedia.com. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S2, locator: "University of Vienna"}], how_known: "Lane B only."}
  circle_present: {value: "unclear", rationale: "The emanations sentence was not scored as identity with the world.", certainty: 0.5, cites: [{source: S3, locator: "emanations"}], how_known: "Lane B only."}
  reading: "Lane B, as belief, not a finding. An unsettled locus is not the mid-basin shape."
  notes: "The interview is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The reported answer is that he is not sure whether he is religious. That does not state an affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "University of California, Berkeley", role: "professor", years: "1959-1990", kind: university, certainty: 0.7, cites: [{source: S2, locator: "Berkeley"}], how_known: "Encyclopedia.com."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 1099"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The 1992 answers were read in Horgan's later write-up, not in a transcript."
    - "Killing Time was not opened."
  open_questions:
    - "A sentence of his, in a transcript or a book, that places God or denies God."
    - "The Tyranny of Science page 26, opened in the book rather than in a secondary quotation."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Stanford Encyclopedia of Philosophy"
    citation: "Paul Feyerabend. Stanford Encyclopedia of Philosophy. First published 1997, revised 23 February 2025. Born 1924, Vienna. Died 1994. Against Method, 1975. https://plato.stanford.edu/entries/feyerabend/"
    url: "https://plato.stanford.edu/entries/feyerabend/"
    accessed: 2026-12-26
    reliability_note: "The Stanford Encyclopedia entry."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "David S. Bullwinkle, Encyclopedia.com"
    citation: "Bullwinkle, David S. Feyerabend, Paul Karl. Encyclopedia.com, from The Scribner Encyclopedia of American Lives. Born 13 January 1924, Vienna. Died 11 February 1994, Genolier. Against Method, 1975. https://www.encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/feyerabend-paul-karl"
    url: "https://www.encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/feyerabend-paul-karl"
    accessed: 2026-12-26
    reliability_note: "A signed encyclopedia article."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
  - id: S3
    type: secondary
    kind: other
    author: "John Horgan"
    year: 2023
    citation: "Horgan, John. My Encounter with Philosophical Anarchist Paul Feyerabend. 6 August 2023, an updated version of the 1992 meeting. 'I'm not sure.' 'God is emanations.' https://johnhorgan.org/cross-check/my-encounter-with-philosophical-anarchist-paul-feyerabend"
    url: "https://johnhorgan.org/cross-check/my-encounter-with-philosophical-anarchist-paul-feyerabend"
    accessed: 2026-12-26
    reliability_note: "The interviewer's later write-up. Used for the reported answers. Not a transcript."
    source_quality: other
    used_for: [worldview, timing, childhood]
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
  - id: S5
    type: secondary
    kind: "journal article"
    author: "Eric C. Martin"
    year: 2016
    citation: "Martin, Eric C. 'Late Feyerabend on Materialism, Mysticism, and Religion.' Studies in History and Philosophy of Science 57 (2016). PDF copy quoting The Tyranny of Science (2011), p. 26. https://www.newdualism.org/papers/E.Martin/Martin__Feyerabend-materialism-mysticism.pdf"
    url: "https://www.newdualism.org/papers/E.Martin/Martin__Feyerabend-materialism-mysticism.pdf"
    accessed: 2026-12-31
    reliability_note: "Scholarly article quoting the printed answer. The Tyranny of Science was not opened. Martin cites Oberheim that the printed words were revised after the spoken answer. Used as a secondary quotation only."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
---

# Paul Feyerabend

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Paul Feyerabend was born in Vienna in 1924 and died at Genolier on 11 February 1994 [S1] [S2]. Against Method is 1975 [S1] [S2]. In Horgan's account of a 1992 meeting he says he is not sure whether he is religious [S3]. A stays below the bar. B stays unknown. He would not plot. The chart image was not redrawn.

## Life and work

Vienna, Berkeley, and the later Zurich years [S2].

## Contribution and impact

The span used is 1975. The coarse band is 20c_late.

## Childhood and education

Vienna, and the doctorate in 1951 [S2].

## Adult working worldview

The reported answer is that he is not sure [S3]. A secondary quotation of a later printed answer says he does not know whether he believes in God [S5]. A stays below the bar. B stays unknown. He would not plot.

## Heritage (context only)

Vienna [S2]. Context only.

## Timing

He was 51 in 1975 [S2].

## Lane B notes (labeled belief model)

The work is a philosophy of method [S2]. No circle was scored. Belief, not a finding.

## Open questions

A transcript or a book sentence that places God or denies God.

## Research log

- 2026-12-26: Read the Stanford Encyclopedia, Encyclopedia.com, and Horgan's account of the 1992 meeting. The not-sure answer did not settle A. Killing Time was not opened. The chart image was not redrawn.
- 2026-12-31: Read Martin's quotation of The Tyranny of Science, page 26. The book was not opened. The quoted answer does not place God. A stays below the bar.
