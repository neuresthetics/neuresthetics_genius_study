---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Lowry's 1973 portrait, which calls him a confirmed atheist, and a journal article that quotes a journal sentence 'I have been, and am an atheist.' The journals volume is print-disabled and was not opened. Atheism alone does not settle A. The 1964 lectures still leave the word God optional. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from the Britannica editors' article. God and nature from Religions, Values, and Peak-Experiences (1964), read as a web PDF of the Penguin text. primary_system BELOW_THRESHOLD. A BELOW_THRESHOLD. B 3 at 0.5 (P41, alt 4). C, D, E BELOW_THRESHOLD. mid_basin BELOW_THRESHOLD. Would not plot. Draft, not reviewed."}

identity:
  id: maslow-abraham
  display_name: "Abraham Maslow"
  roster:
    canonical_name: "Abraham Maslow"
    rank: 233
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: psychology
    field_bucket: "psychology / neuroscience"
  full_name: {value: "Abraham Harold Maslow", certainty: 0.7, cites: [{source: S1, locator: "in full Abraham Harold Maslow"}], how_known: "The Britannica page. It is credited to the Editors, not a named author, so the life facts stay at 0.7."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. No other form was given."}
  aliases:
    - {name: "Abraham H. Maslow", kind: other, cites: [{source: S1, locator: "also called Abraham H. Maslow"}]}

basics:
  birth:
    date: {value: "1908-04-01", certainty: 0.7, cites: [{source: S1, locator: "April 1, 1908"}], how_known: "Britannica. One source."}
    place: {value: "New York, New York", modern_name: "New York City, United States of America", polity_then: "United States of America", certainty: 0.7, cites: [{source: S1, locator: "New York, New York"}], how_known: "Britannica. It does not say Brooklyn."}
  death:
    date: {value: "1970-06-08", certainty: 0.7, cites: [{source: S1, locator: "June 8, 1970"}], how_known: "Britannica. One source."}
    place: {value: "Menlo Park, California", modern_name: "Menlo Park, California, United States of America", certainty: 0.7, cites: [{source: S1, locator: "Menlo Park, California"}], how_known: "Britannica."}
  first_lasting_contribution_year: {value: 1954, certainty: 0.7, cites: [{source: S1, locator: "Motivation and Personality (1954)"}], how_known: "Britannica names this as a major work on the hierarchy of needs. The book was not opened. The 1964 lectures are the later text that was read."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1954"}], how_known: "1954 is in this bucket (P2). 1964 is in it too."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "New York"}], how_known: "The United States is North America in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Brooklyn College; Brandeis"}], how_known: "Wisconsin, the New School, Brooklyn College, and Brandeis are in the United States."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Britannica."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S2, locator: "the lectures"}], how_known: "The lectures and the titles Britannica lists are English."}
  occupations: {value: ["psychologist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "psychologist"}], how_known: "Britannica."}

contribution:
  primary_domain: psychology
  era_bucket: 20c_late
  fields: {value: ["humanistic psychology", "motivation"], certainty: 0.7, cites: [{source: S1, locator: "1954; 1962"}], how_known: "The dated window used here is Motivation and Personality (1954) through Religions, Values, and Peak-Experiences (1964). All of those years are in 20c_late."}
  lasting_original_contributions:
    - {value: "The hierarchy of needs, and the claim that healthy people are those who reach self-actualization", year: 1954, kind: theory, lasting: "Britannica treats Motivation and Personality as a major statement of that hierarchy. The book was not opened.", certainty: 0.7, cites: [{source: S1, locator: "1954"}], how_known: "Britannica. Whether this is a testable result about organisms or an interpretive theory is not settled by that page. See the B note."}
    - {value: "Religions, Values, and Peak-Experiences", year: 1964, kind: work, lasting: "The lectures read for this file. He argues that peak experiences are natural and do not require a supernatural explanation.", certainty: 0.7, cites: [{source: S2, locator: "copyright 1964"}], how_known: "The web text says copyright 1964 by Kappa Delta Pi. The Ohio State printing was not opened."}
  evidence_of_impact:
    - {value: "Britannica calls the self-actualization theory the work he is best known for, and calls him an important contributor to humanistic psychology in the United States", kind: "assessment by a later major figure", certainty: 0.7, cites: [{source: S1, locator: "best known"}], how_known: "The Britannica article. Credited to the Editors."}
  major_works:
    - {value: "Motivation and Personality", year: 1954, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1954"}], how_known: "Britannica. Not read."}
    - {value: "Toward a Psychology of Being", year: 1962, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1962"}], how_known: "Britannica. Not read."}
    - {value: "Religions, Values, and Peak-Experiences", year: 1964, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1964"}], how_known: "Read as a web PDF of the Penguin text of the 1964 book."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The hierarchy of needs and the lectures on peak experience are lasting original work in psychology.", certainty: 0.7, cites: [{source: S1, locator: "hierarchy of needs"}], how_known: "Britannica, for the hierarchy. The lectures were read."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Britannica and the lectures do not describe the childhood religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not in the pages read."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Not in the pages read."}
  schooling:
    - {value: "University of Wisconsin, psychology", stage: university, certainty: 0.7, cites: [{source: S1, locator: "University of Wisconsin"}], how_known: "Britannica. Years are not given."}
    - {value: "New School for Social Research, Gestalt psychology", stage: university, certainty: 0.7, cites: [{source: S1, locator: "New School"}], how_known: "Britannica."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1954-1964", certainty: 0.7, cites: [{source: S1, locator: "1954"}, {source: S2, locator: "1964"}], how_known: "From Motivation and Personality to the peak-experience lectures. He died in 1970. The 1971 posthumous papers are not in the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "He says religious words can name happenings in the natural world, and that it is not necessary to appeal to principles outside nature and human nature to explain peak experiences. He also says that whether to call the integration of the universe God is an arbitrary personal decision.", certainty: 0.7, cites: [{source: S2, locator: "outside of nature"}, {source: S2, locator: "chapter VIII"}], how_known: "The lectures, read as a web copy, so not 1.0."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "He argues for a naturalistic account of peak experiences and says the word God is optional. He does not say he is an atheist, an agnostic, a Christian, or a member of a humanist society. No code in the closed list is fixed by that. Candidates are noted. Not guessed."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Against: he does not deny God. He says the choice to use the word is arbitrary, and he uses religious words himself for natural events."}
    - {code: AGNOS, reason: "Against: he does not say he suspends the question. He says the label is optional."}
    - {code: SECHUM, reason: "He speaks of a humanistic faith and of humanistic psychology. He does not say he belongs to the secular humanist movement."}
    - {code: PANT, reason: "Against: he does not identify God with nature. He says calling the integration God is a personal choice, not his claim that it is God."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "Checked the 1964 lectures. He says it is not necessary to appeal outside nature to explain peak experiences, and that whether to call the universe's integration God is arbitrary. He does not say what he himself holds about a God. That is not a locus. Not guessed. On 2026-12-31 Lowry's portrait was read: it calls him a confirmed atheist and reports journal phrases about a Big Daddy in the sky. The journals themselves were not opened. Atheism alone does not settle A, and a scholar's report of an unread journal does not score the locus.", cites: [{source: S2, locator: "chapter VIII"}, {source: S4, locator: "confirmed atheist"}, {source: S5, locator: "I have been, and am an atheist"}]}
    B_cause: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S2, locator: "outside of nature"}], how_known: "Scored on his account of nature (P6). The lectures are his statement. He rejects an appeal to principles outside nature for these experiences and does not say nature has no exceptions. P41: B 3 at 0.5, alternative 4. The same score follows from P35 if the hierarchy is counted as science. The pages read do not settle that. Either rule stops at 3, not 4.", alternatives: [{value: 4, note: "P41: rejecting a supernatural explanation of these experiences does not state that nature has no exceptions.", cites: [{source: S2, locator: "supernatural reference"}]}], rationale: "Leans LIO: peak experiences, he says, are happenings in the natural world, and no principle outside nature is needed to explain them. He does not say the natural order is exceptionless. Not B 2: a supernatural break is not part of how he says these events go."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "He says supernatural sanctions are not required for the values he describes. He does not state his own account of reward, punishment, or impersonal consequence."}
    D_authority: {value: BELOW_THRESHOLD, how_known: "He wants confirmable knowledge to be able to handle values, and he uses religious words without a supernatural reference. He does not state which domain outranks the other. Not scored from that wish."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "The lectures are about human peak experiences. He does not say the same rules hold from stars to insects to humans. Not scored on a moral community (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is BELOW_THRESHOLD. The test is not met (P19)."}
  statements:
    - text: "I claim that it is not necessary to appeal to principles outside of nature and human nature in order to explain these experiences."
      cites: [{source: S2, locator: "Introduction"}]
      date: "1964"
      context: "Religions, Values, and Peak-Experiences. He has said he will use religious words for subjective happenings without a supernatural reference."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
      note: "Web PDF of the Penguin text. Copyright line says 1964 Kappa Delta Pi and 1970 Viking. Not the Ohio State printing."
    - text: "Whether or not to call this integration \"God\" finally gets to be an arbitrary decision and a personal indulgence determined by one's personal history, one's personal revelations, and one's personal myths."
      cites: [{source: S2, locator: "chapter VIII"}]
      date: "1964"
      context: "Conclusions. He has been describing theologians and scientists meeting on an organismic universe. He cites Dewey's choice to keep the word and others' choice to drop it. He does not say which he chooses."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The optional word God is not a locus. Coder's call: B 3 at 0.5 under P41, and the same number if P35 applies. The hierarchy book was not opened. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not in the pages read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not in the pages read."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1954-1964", certainty: 0.7, cites: [{source: S1, locator: "1954"}, {source: S2, locator: "1964"}], how_known: "See working_years. Death is 1970."}
  age_at_first_lasting_contribution: {value: 46, certainty: 0.7, cites: [{source: S1, locator: "1908; 1954"}], how_known: "1954 minus 1908 (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is inferred in the P41 sense from a rejection of the supernatural, not from a statement that scores 3 or 4 as an LIO-type view of exceptionless order (P27). A is not scored. The lectures were the text read."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The 1964 rejection of an outside explanation is the evidence for B at 0.5. It is not counted as an LIO-type view.", certainty: 0.5, cites: [{source: S2, locator: "1964"}], how_known: "P27. Earlier books were not read."}
  worldview_during_major_work: {value: "In the 1964 lectures, inside the span, he says peak experiences do not need a principle outside nature, and he does not say whether the integration of the universe is God.", certainty: 0.7, cites: [{source: S2, locator: "1964"}], how_known: "The lectures."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lectures argue in prose. They are not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S2, locator: "the lectures"}], how_known: "The text read. Lane B only."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "unclear", rationale: "He says the word God for the integration of the universe is optional. He does not say the world is God.", certainty: 0.5, cites: [{source: S2, locator: "chapter VIII"}], how_known: "The lectures. Lane B only."}
  reading: "Lane B, as belief, not a finding. A naturalistic account of religious experience, with the locus unsettled, is not the mid-basin shape. The fear hypothesis is not applied."
  notes: ""

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: none_stated
    detail: "The 1964 lectures and the Britannica life were checked. He does not state a church, an atheism, or an agnosticism."
    cites: [{source: S2, locator: "chapter VIII"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent at Brooklyn College or Brandeis."
  practice_gap:
    gap: unknown
    evidence: "No stated affiliation to compare."

institutions:
  - {value: "Brooklyn College", role: "faculty", kind: university, years: "from 1937", certainty: 0.7, cites: [{source: S1, locator: "1937"}], how_known: "Britannica. The end year is not given there."}
  - {value: "Brandeis University", role: "head of the psychology department", kind: university, years: "1951-1969", certainty: 0.7, cites: [{source: S1, locator: "1951; 1969"}], how_known: "Britannica."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 233"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Britannica page is credited to the Editors, not a named author. Life facts stay at 0.7."
    - "The 1964 book was read as a web PDF of a Penguin text, not the Ohio State printing."
    - "Motivation and Personality (1954) and Toward a Psychology of Being (1962) were not opened."
  open_questions:
    - "A sentence in his own voice that says whether he believes in God would settle A."
    - "A sentence that nature has no exceptions would move B from 3 at 0.5."
    - "The Ohio State printing, if the web text has dropped a sentence."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "The Editors of Encyclopaedia Britannica"
    citation: "The Editors of Encyclopaedia Britannica. 'Abraham Maslow.' https://www.britannica.com/biography/Abraham-H-Maslow Read as https://kids.britannica.com/scholars/article/Abraham-Maslow/51264"
    url: "https://kids.britannica.com/scholars/article/Abraham-Maslow/51264"
    accessed: 2026-12-12
    reliability_note: "The scholars' page of the Britannica article. The byline is the Editors, not a named author. Used for the life, the posts, and the 1954 and 1962 books. Not for the theology."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Abraham H. Maslow"
    citation: "Maslow, Abraham H. Religions, Values, and Peak-Experiences. Copyright 1964 by Kappa Delta Pi. The web text also notes a 1970 Viking preface and a Penguin edition. Read at https://antilogicalism.com/wp-content/uploads/2017/07/religions-values-and-peak-experiences.pdf"
    url: "https://antilogicalism.com/wp-content/uploads/2017/07/religions-values-and-peak-experiences.pdf"
    accessed: 2026-12-12
    reliability_note: "An unofficial PDF of the lectures, not the 1964 Ohio State printing. The sentences used were read there. Capped as a web copy."
    source_quality: "unofficial web copy"
    used_for: [contribution, worldview, religion_conformity, timing, lane_b]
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
  - id: S4
    type: secondary
    kind: "scholarly book"
    author: "Richard J. Lowry"
    year: 1973
    citation: "Lowry, Richard J. A. H. Maslow: An Intellectual Portrait. Brooks/Cole, 1973. Read as an OCR text at https://www.positivedisintegration.com/Lowry1973OCR2.pdf. 'Maslow became a confirmed atheist early in his life and remained one throughout.' The same page reports journal phrases about theistic religion."
    url: "https://www.positivedisintegration.com/Lowry1973OCR2.pdf"
    accessed: 2026-12-31
    reliability_note: "A scholar's portrait. Used to record that the atheist reconstruction was checked. The journals it cites were not opened. Not used to score A."
    source_quality: "scholarly reconstruction"
    used_for: [worldview]
  - id: S5
    type: secondary
    kind: "journal article"
    author: "Bastin J. Parangimalil"
    citation: "Parangimalil, Bastin J. 'Maslow holistic psychology and humanistic religion.' Journal of Dharma. Quotes a journals sentence beginning 'Because I have been, and am an atheist.' https://dvkjournals.in/index.php/jd/article/view/1395"
    url: "https://dvkjournals.in/index.php/jd/article/view/1395"
    accessed: 2026-12-31
    reliability_note: "A secondary quotation of the journals. The journals page was not opened, so the sentence is not entered as his statement and is not used to score A."
    source_quality: "other"
    used_for: [worldview]
---

# Abraham Maslow

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Abraham Harold Maslow was born in New York on 1 April 1908 and died in Menlo Park, California, on 8 June 1970 [S1]. Britannica dates the hierarchy of needs to Motivation and Personality (1954) [S1]. In Religions, Values, and Peak-Experiences (1964) he says it is not necessary to go outside nature to explain those experiences, and he does not say whether he calls their integration God [S2]. A is below the bar. B is 3 at 0.5. He would not plot. The chart image was not redrawn.

## Life and work

Britannica gives Wisconsin, the New School, Brooklyn College from 1937, and the Brandeis chair from 1951 to 1969 [S1]. The page is credited to the Editors.

## Contribution and impact

The first dated book in the pages read is Motivation and Personality (1954) [S1]. The lectures of 1964 are the text used for nature [S2]. The coarse band is 20c_late.

## Childhood and education

The pages read do not describe the childhood household. The university study is Wisconsin and the New School [S1].

## Adult working worldview

He says religious words are being used by non-theistic people for events in the natural world, and that he will use them without a supernatural reference. It is not necessary, he writes, to appeal to principles outside nature and human nature [S2]. In the conclusions he says that whether to call the integration of the universe God is an arbitrary personal decision, and he names Dewey's choice and the opposite choice without making his own [S2]. That settles a rejection of a supernatural explanation of these experiences. It does not settle where God sits.

## Heritage (context only)

Not in the pages read.

## Timing

The span used is 1954 to 1964. He was 46 in 1954 [S1]. The lectures are inside the span. The 1954 book was not opened.

## Lane B notes (labeled belief model)

He does not say the world is God [S2]. The lectures are prose. Belief, not a finding.

## Open questions

A sentence of his own on whether he believes in God. A sentence that nature has no exceptions. The Ohio State printing.

## Research log

- 2026-12-31: Read Lowry's 1973 portrait and the Journal of Dharma article. The journals volume on Internet Archive is print-disabled and returned no text. A stays below the bar.
- 2026-12-12: Read the Britannica scholars' page and the web PDF of Religions, Values, and Peak-Experiences, the introduction and chapter VIII. Did not open Motivation and Personality, Toward a Psychology of Being, or the 1964 Ohio State printing.
---
