---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-12
  change_log:
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life and the laws sentence from Rebel with a Cause, read as a web PDF. The explicit 'No, I don't' is the 1991 Attallah interview, read as a reprint. primary_system ATHE at 0.5 (alt AGNOS). A 4 at 0.7 (alt BELOW_THRESHOLD). B 3 at 0.5 (P16/P35, alt 4). D 4 at 0.7. C and E BELOW_THRESHOLD. mid_basin BELOW_THRESHOLD. Would plot, faded and hollow. Draft, not reviewed."}

identity:
  id: eysenck-hans
  display_name: "Hans Eysenck"
  roster:
    canonical_name: "Hans Eysenck"
    rank: 312
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: psychology
    field_bucket: "psychology / neuroscience"
  full_name: {value: "Hans Jurgen Eysenck", certainty: 0.7, cites: [{source: S1, locator: "catalog: Hans Jurgen"}], how_known: "The web PDF of the autobiography gives H. J. (Hans Jurgen). The umlaut is not in that catalog line."}
  native_name: {value: UNKNOWN, how_known: "The book is English. A German form with an umlaut was not printed on the pages read."}
  aliases: []

basics:
  birth:
    date: {value: "1916-03-04", certainty: 0.7, cites: [{source: S1, locator: "4 March 1916"}], how_known: "His autobiography. One narrative."}
    place: {value: "Berlin", modern_name: "Berlin, Germany", polity_then: "German Empire", certainty: 0.7, cites: [{source: S1, locator: "Berlin"}], how_known: "The autobiography. He says it was the middle of the First World War."}
  death:
    date: {value: "1997", certainty: 0.7, cites: [{source: S2, locator: "death in 1997"}], how_known: "The reprint of the 1991 interview says he died in 1997, six years after the interview. The day and place are not given there. The autobiography, written at age eighty, is before that death."}
    place: {value: UNKNOWN, how_known: "Not in the pages read."}
  first_lasting_contribution_year: {value: 1947, certainty: 0.7, cites: [{source: S1, locator: "Dimensions of Personality, 1947"}], how_known: "He calls Dimensions of Personality, 1947, perhaps his most original work, and the bibliography lists it first."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1947"}], how_known: "1947 is in this bucket (P2). The later books do not move the first year."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Berlin"}], how_known: "Germany is Western Europe in regions.csv."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "United Kingdom"}], how_known: "The clinical-psychology work he describes, and Dimensions of Personality, are the London years. Germany is the childhood."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "I"}], how_known: "The autobiography."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the books"}], how_known: "The autobiography and the book titles in its bibliography are English. A German title, Rauchen und Gesundheit (1987), is also in that list."}
  occupations: {value: ["psychologist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "clinical psychology"}], how_known: "The autobiography."}

contribution:
  primary_domain: psychology
  era_bucket: 20c_late
  fields: {value: ["personality", "behavior genetics", "clinical psychology"], certainty: 0.7, cites: [{source: S1, locator: "1947; 1990"}], how_known: "The window is Dimensions of Personality (1947) through the 1990 autobiography, the last book in his own list. 1947-1949 is 3 years. 1950-1990 is 41 years. 20c_late has more years."}
  lasting_original_contributions:
    - {value: "Dimensions of Personality, a dimensional account of personality", year: 1947, kind: theory, lasting: "He calls it perhaps his most original work. It is an empirical theory of personality, so he is a scientist under P30.", certainty: 0.7, cites: [{source: S1, locator: "1947"}], how_known: "The autobiography. The book was not opened."}
    - {value: "The Scientific Study of Personality and The Structure of Human Personality", year: 1952, kind: work, lasting: "Both are in his bibliography for 1952.", certainty: 0.7, cites: [{source: S1, locator: "bibliography, 1952"}], how_known: "The autobiography's book list. Not opened."}
    - {value: "Personality and Individual Differences: A Natural Science Approach, with M. W. Eysenck", year: 1985, kind: work, lasting: "The title states the natural-science approach. Listed in the autobiography.", certainty: 0.7, cites: [{source: S1, locator: "1985"}], how_known: "The bibliography. Not opened."}
    - {value: "Genes, Culture and Personality: An Empirical Approach, with Eaves and Martin", year: 1989, kind: work, lasting: "An empirical behavior-genetics book in the same list. The latest scientific book before the autobiography.", certainty: 0.7, cites: [{source: S1, locator: "1989"}], how_known: "The bibliography. Not opened."}
  evidence_of_impact:
    - {value: "He says Dimensions of Personality made his name quite well known", kind: "assessment by a later major figure", certainty: 0.7, cites: [{source: S1, locator: "made my name"}], how_known: "His own report of the reception. Not an outside assessor."}
  major_works:
    - {value: "Dimensions of Personality", year: 1947, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1947"}], how_known: "The autobiography. Not read."}
    - {value: "Rebel with a Cause", year: 1990, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1990"}], how_known: "The web PDF. The catalog notes a revised edition. The pages read include the age-eighty chapter, so this file is not only the 1990 text."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The personality dimensions and the later empirical books are lasting original work in psychology.", certainty: 0.7, cites: [{source: S1, locator: "1947"}], how_known: "The autobiography."}

childhood:
  family_religion: {value: "His grandmother, who brought him up, was Catholic.", certainty: 0.7, cites: [{source: S1, locator: "grandmother"}], how_known: "The autobiography. His own childhood disenchantment is in the same pages. Not the adult code."}
  family_religious_practice: {value: "The grandmother's Catholic faith mattered to her. A religion teacher tried to teach him a common belief under the great religions.", certainty: 0.7, cites: [{source: S1, locator: "religion teacher"}], how_known: "The autobiography."}
  parents_and_household:
    - {value: "His mother was determined to study law. She spent two years in Berlin looking after him while his father toured.", certainty: 0.7, cites: [{source: S1, locator: "mother"}], how_known: "The autobiography. The parents' names are not on the pages read for this note."}
    - {value: "His grandmother brought him up. They lived five years in a castle in Lichterfelde, then a flat in West Berlin.", certainty: 0.7, cites: [{source: S1, locator: "Lichterfelde"}], how_known: "The autobiography."}
  household_circumstances: {value: "Born in Berlin during the First World War. Brought up by his grandmother after his parents' early arrangement.", certainty: 0.7, cites: [{source: S1, locator: "Berlin"}], how_known: "The autobiography."}
  schooling:
    - {value: "A religion teacher at school, whom he argued with after reading the Koran, the Talmud, and Buddhist and Hindu writings", stage: "grammar or secondary school", certainty: 0.5, cites: [{source: S1, locator: "religion teacher"}], how_known: "The autobiography. The school's name and years are not in that passage."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated for the years before 18."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading:
    - {value: "As a schoolboy he read the Koran, the Talmud, and some Buddhist and Hindu writings, to test a teacher's claim of one common belief", certainty: 0.7, cites: [{source: S1, locator: "Koran"}], how_known: "The autobiography."}
  childhood_mentors: []
  languages_in_childhood: {value: [German], certainty: 0.5, cites: [{source: S1, locator: "Berlin"}], how_known: "The childhood is in Berlin. He does not name the home language on the pages read. German is the inference from the place, so the certainty stays at 0.5."}
  notable_events:
    - {value: "His grandmother, who had brought him up, was taken to a concentration camp during the war and died there", certainty: 0.7, cites: [{source: S1, locator: "Concentration Camps"}], how_known: "The autobiography. The year is not given."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1947-1990", certainty: 0.7, cites: [{source: S1, locator: "1947; 1990"}], how_known: "From Dimensions of Personality to Rebel with a Cause, the last book in his own list. He died in 1997. The age-eighty chapter is in the text that was read and may belong to the revised edition. It is not given a separate year here."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "He says psychology alone can discover the laws of nature by which behavior can be controlled. In the 1991 interview he says he does not believe in God, that he cannot disprove God's existence, and that truth in the sense of proof belongs to science.", certainty: 0.7, cites: [{source: S1, locator: "laws of nature"}, {source: S2, locator: "No, I don't"}], how_known: "The autobiography and the interview reprint."}
  primary_system: {value: ATHE, basis: recorded_interview, certainty: 0.5, cites: [{source: S2, locator: "No, I don't"}], how_known: "(interview) Asked if he believes in God, he says no, and that he is predisposed not to believe. He also says he cannot disprove God's existence. Certainty is 0.5 because of that second sentence. The autobiography's rejection of belief because of evil agrees and does not raise the ceiling. Alternative AGNOS if the inability to disprove is the view.", alternatives: [{value: AGNOS, note: "He says he cannot disprove God's existence, and that belief is outside science. If that is suspension rather than a denial, the code is AGNOS. The answer to the question is still no.", cites: [{source: S2, locator: "I cannot disprove it"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "For: 'No, I don't' when asked if he believes in God, and the autobiography's refusal of the omnipotent good God because of evil."}
    - {code: AGNOS, reason: "He says he cannot disprove God. That is the alternative, not the value, because the direct answer is that he does not believe."}
    - {code: CHRIST, reason: "Against: the grandmother was Catholic. He says he had no interest in religion and will disregard it on his deathbed."}
  lio_axes:
    A_locus: {value: 4, basis: recorded_interview, certainty: 0.7, cites: [{source: S2, locator: "No, I don't"}, {source: S1, locator: "disenchantment"}], how_known: "(interview) The explicit no is the interview. The autobiography agrees: no sense in believing the omnipotent good God, and he will disregard religion on his deathbed. Alternative below the bar because he also says he cannot disprove God.", alternatives: [{value: BELOW_THRESHOLD, note: "He says he cannot disprove God's existence. If 'No, I don't' is only a personal predisposition and not a claim about what exists, A is below the bar.", cites: [{source: S2, locator: "I cannot disprove it"}]}], rationale: "LIO pole: he does not believe in God. The God he rejects is the omnipotent good person who would have to answer for evil. No transcendent person remains in the account he accepts."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "laws of nature"}], how_known: "Scored on his account of nature (P6). He is a scientist: Dimensions of Personality is an empirical theory of behavior (P30). He says psychology discovers the laws of nature by which behavior can be controlled. He does not say those laws have no exceptions. P16 and P35: B 3 at 0.5, alternative 4, not 4.", alternatives: [{value: 4, note: "A statement of laws of nature for behavior does not by itself say there are no exceptions.", cites: [{source: S1, locator: "laws of nature"}]}], rationale: "Leans LIO: behavior, in his account, is under laws of nature that psychology can discover. Not B 4: no no-exception sentence. Not B 2: he does not leave miracles or a second kind of cause in the account."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "He finds Pascal's wager unpersuasive and says questions of heaven or hell seem meaningless. That rejects one ledger. He does not state what, if anything, replaces it."}
    D_authority: {value: 4, basis: recorded_interview, certainty: 0.7, cites: [{source: S2, locator: "truth is entirely related to science"}], how_known: "(interview) He says the only truth that is acceptable as proof is what science transmits, and that 'I know that my Redeemer liveth' cannot be accepted as truth because it cannot be proved. Alternative 2 if art and religion, which he says are important, are a second authority.", alternatives: [{value: 2, note: "He says he would not deny that religion and art have a contribution to make, while denying that they deliver truth in the sense of proof. If that contribution is a domain of its own, D is 2.", cites: [{source: S2, locator: "art isn't important"}]}], rationale: "D 4: proof, for him, is science. A religious claim he cannot prove is not truth in that sense. He does not leave revelation a domain that outranks the evidence."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "The laws sentence is about behavior. He does not say the same rules hold from stars to insects to humans. Not scored from the personality theory alone (P19)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 4, but only the interview wording is at 0.7, and the named alternative is below the bar, so the A-at-least-3 condition is not secure at 0.7 (P10, P19). B is 3 only at 0.5. Not scored false."}
  statements:
    - text: "I never had the slightest interest in religion, other than as a social and literary phenomenon."
      cites: [{source: S1, locator: "p. 10"}]
      date: "1990"
      context: "Rebel with a Cause, early in the life. The printed page mark [10] follows this passage."
      axes: [A_locus]
      kind: autobiography
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
    - text: "My disenchantment with the Christian religion began early on, when I found it impossible to reconcile the existence of evil with the omnipotence and essential goodness of God."
      cites: [{source: S1, locator: "p. 10"}]
      date: "1990"
      context: "The same pages. He says Augustine's 'I believe because it is impossible' made no sense to him."
      axes: [A_locus]
      kind: autobiography
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
    - text: "Psychology is a fundamental scientific discipline which alone was able to discover the laws of nature according to which behaviour could be controlled."
      cites: [{source: S1, locator: "clinical psychology in the United States"}]
      date: "1990"
      context: "His decision, after a trip to the United States, that clinical psychology must not be subordinate to psychiatry."
      axes: [B_cause]
      kind: autobiography
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
    - text: "No, I don't. We have shown by studies of twins that there is a strong genetic element in religious belief; you are predisposed to believe or not to believe. I happen to be predisposed not to believe."
      cites: [{source: S2, locator: "Do you believe in God?"}]
      date: "1991"
      context: "Interview with Naim Attallah. The question was 'Do you believe in God?'"
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
      note: "(interview) Read as reprinted on a blog, not in Attallah's book."
  changes_over_life: []
  coder_notes: "Coder's call: ATHE at 0.5, not AGNOS, because the answer to the question is no. Coder's call: A 4 at the interview ceiling, with below-the-bar as the alternative because he cannot disprove God. Coder's call: B 3 at 0.5. He is a scientist, and the laws sentence is his own, and it does not say there are no exceptions. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Berlin and the grandmother are stated. No further ethnic label on the pages read."}
  religious_heritage_by_birth: {value: "The grandmother who brought him up was Catholic.", certainty: 0.7, cites: [{source: S1, locator: "Catholic faith"}], how_known: "The autobiography. Not the adult code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: "A school religion teacher. He does not name a catechism text.", certainty: 0.5, cites: [{source: S1, locator: "religion teacher"}], how_known: "The autobiography."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1947-1990", certainty: 0.7, cites: [{source: S1, locator: "1947; 1990"}], how_known: "See working_years. Death is 1997."}
  age_at_first_lasting_contribution: {value: 31, certainty: 0.7, cites: [{source: S1, locator: "1916; 1947"}], how_known: "1947 minus 1916 (P30)."}
  first_evidence_of_lio_type_views: {value: "1990: Rebel with a Cause, the disenchantment passage (age 74)", certainty: 0.5, cites: [{source: S1, locator: "p. 10"}], how_known: "A 4 is the LIO-type score. The passage describes a disenchantment that began early, and the book does not date that early year. Earlier works were not read. The year might be earlier. B at 0.5 is not an LIO-type view (P27)."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1990 is the end of the span 1947-1990.", certainty: 0.7, cites: [{source: S1, locator: "1990"}], how_known: "The book's date and the span."}
  worldview_during_major_work: {value: "The autobiography, at the end of the span, states the disenchantment and the laws of behavior. The 1991 interview states the explicit no.", certainty: 0.7, cites: [{source: S1, locator: "1990"}, {source: S2, locator: "1991"}], how_known: "The book and the interview."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The personality work is measurement and dimensions. The autobiography is prose.", certainty: 0.5, cites: [{source: S1, locator: "1947"}], how_known: "His account of Dimensions of Personality. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "1947"}], how_known: "The dimensional work is the adult science. Childhood geometry is not stated."}
  circle_present: {value: "no", rationale: "He does not believe in God, and he does not identify God with nature.", certainty: 0.7, cites: [{source: S2, locator: "No, I don't"}], how_known: "The interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. No God, and laws of behavior that are not stated as exceptionless, is not the mid-basin shape. The fear hypothesis is not applied."
  notes: "The grandmother's Catholicism is heritage, not the score."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "1991 interview: asked if he believes in God, he says no. The autobiography: no interest in religion except as a social and literary phenomenon."
    cites: [{source: S2, locator: "No, I don't"}]
  conformity_pressure:
    level: unknown
    evidence: "The autobiography describes Nazi Germany in his youth and his later life in Britain. It does not document a sanction aimed at his own stated stance."
  practice_gap:
    gap: aligned
    evidence: "The autobiography and the interview state the same refusal of religious belief. No adult text in the pages read joins a church."
    cites: [{source: S1, locator: "p. 10"}]

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 312"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Rebel with a Cause was read as a PDF on hanseysenck.com, not as the 1990 or 1997 printing. The file includes the age-eighty chapter."
    - "The 1991 interview was read as a blog reprint, not in Attallah's book."
    - "Death day and place are not in the pages read. Only the year 1997."
    - "Dimensions of Personality was not opened."
  open_questions:
    - "The printed book, if the web PDF has dropped a sentence."
    - "The day and place of death."
    - "A sentence that the laws of behavior have no exceptions would move B from 3 at 0.5."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Hans Eysenck"
    citation: "Eysenck, Hans. Rebel with a Cause: The Autobiography of Hans Eysenck. London: W. H. Allen, 1990. The file read also contains the age-eighty chapter of a later text. PDF: https://hanseysenck.com/wp-content/uploads/2022/06/Rebel-with-a-cause-the-autobiography-of-Hans-Eysenck.pdf"
    url: "https://hanseysenck.com/wp-content/uploads/2022/06/Rebel-with-a-cause-the-autobiography-of-Hans-Eysenck.pdf"
    accessed: 2026-12-12
    reliability_note: "A web PDF, not the printing in hand. The sentences used were read there. Capped as a web copy."
    source_quality: "unofficial web copy"
    used_for: [identity, basics, contribution, childhood, worldview, heritage, timing, lane_b, religion_conformity]
  - id: S2
    type: primary
    kind: other
    author: "Naim Attallah"
    citation: "Attallah, Naim. Interview with Hans Eysenck, 1991, reprinted as 'Hans Eysenck,' 1 May 2015. https://quartetbooks.wordpress.com/2015/05/01/hans-eysenck/ The page says the interview was six years before his death in 1997."
    url: "https://quartetbooks.wordpress.com/2015/05/01/hans-eysenck/"
    accessed: 2026-12-12
    reliability_note: "A blog reprint of an interview, not Attallah's book. Used for the explicit no and for the death year. Capped as a web copy. Interview (P8)."
    source_quality: "unofficial web copy"
    used_for: [basics, worldview, religion_conformity]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-12
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Hans Eysenck

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Hans Jurgen Eysenck was born in Berlin on 4 March 1916 [S1]. The interview reprint says he died in 1997 [S2]. Dimensions of Personality (1947) is the book he calls perhaps his most original [S1]. In the autobiography he says psychology discovers the laws of nature by which behavior can be controlled [S1]. In a 1991 interview, asked if he believes in God, he says no [S2]. primary_system ATHE at 0.5. A 4 at 0.7. B 3 at 0.5. He would plot, faded and hollow. The chart image was not redrawn.

## Life and work

The autobiography gives Berlin, the grandmother who brought him up, and her death in a concentration camp [S1]. The personality books run from 1947 through the late 1980s. Rebel with a Cause is 1990 in his own list [S1].

## Contribution and impact

The first book in his bibliography is Dimensions of Personality (1947) [S1]. The coarse band for 1947 through 1990 is 20c_late. The book itself was not opened.

## Childhood and education

His grandmother was Catholic. He says he had no interest in religion except as a social and literary phenomenon, and that he could not reconcile evil with an omnipotent good God [S1]. That is the start of the adult refusal, told from childhood. It is not a separate code.

## Adult working worldview

He says he could see no sense in believing because the belief was impossible [S1]. At eighty he says questions of heaven and hell seem meaningless, and that he trusts he will disregard religion on his deathbed [S1]. In 1991 he says he does not believe in God, and also that he cannot disprove God's existence [S2]. Psychology, he says, discovers the laws of nature for behavior [S1]. He does not say those laws have no exceptions, so B stays at 0.5.

## Heritage (context only)

The grandmother's Catholicism is his report [S1]. It does not set the code.

## Timing

The span used is 1947 to 1990. He was 31 in 1947 [S1]. The autobiography is at the end of that span. The interview is 1991, just after it, and agrees.

## Lane B notes (labeled belief model)

He does not identify a God with nature [S2]. The personality work is measurement. Belief, not a finding.

## Open questions

The printing of the autobiography. The death day. A no-exception sentence would move B.

## Research log

- 2026-12-12: Read the web PDF of Rebel with a Cause at the childhood religion pages, the clinical-psychology decision, the age-eighty chapter, and the bibliography, and the blog reprint of the 1991 Attallah interview. Did not open Dimensions of Personality or Attallah's book.
---
