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
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from the Britannica scholars' article and the Library of Congress authority. God from Reading Rosenzweig's Little Book, Argumenta 2016. primary_system ATHE at 0.5 (alt JUDA). A 4 at 0.7 (alt 3). B 3 at 0.5 (P41, alt 4). C, D, E BELOW_THRESHOLD. mid_basin false at 0.7. Would plot, faded and hollow. Draft, not reviewed."}

identity:
  id: putnam-hilary
  display_name: "Hilary Putnam"
  roster:
    canonical_name: "Hilary Putnam"
    rank: 315
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Hilary Whitehall Putnam", certainty: 0.7, cites: [{source: S2, locator: "Fuller Name Hilary Whitehall"}], how_known: "The Library of Congress authority. Britannica uses Hilary Putnam."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. No other form was given."}
  aliases:
    - {name: "Hilary Whitehall Putnam", kind: other, cites: [{source: S2, locator: "Fuller Name"}]}

basics:
  birth:
    date: {value: "1926-07-31", certainty: 0.7, cites: [{source: S1, locator: "July 31, 1926"}, {source: S2, locator: "1926-07-31"}], how_known: "Britannica and the Library of Congress authority agree. The authority cites his own CIP data sheet for the day. They are not treated as two fully independent narratives, so the date stays at 0.7."}
    place: {value: "Chicago, Illinois", modern_name: "Chicago, Illinois, United States of America", polity_then: "United States of America", certainty: 0.7, cites: [{source: S1, locator: "Chicago, Illinois"}, {source: S2, locator: "Chicago (Ill.)"}], how_known: "Britannica and the Library of Congress."}
  death:
    date: {value: "2016-03-13", certainty: 0.7, cites: [{source: S1, locator: "March 13, 2016"}, {source: S2, locator: "2016-03-13"}], how_known: "Britannica and the Library of Congress. The authority's death day is taken from a New York Times obituary it cites."}
    place: {value: "Arlington, Massachusetts", modern_name: "Arlington, Massachusetts, United States of America", certainty: 0.7, cites: [{source: S2, locator: "New York Times obituary, Arlington, Mass."}], how_known: "The Library of Congress entry quotes the Times obituary for Arlington. Britannica does not name the place."}
  first_lasting_contribution_year: {value: 1961, certainty: 0.7, cites: [{source: S1, locator: "1961"}], how_known: "Britannica: with Martin Davis and Julia Robinson he gave the basis of the proof that Hilbert's tenth problem is unsolvable, completed by Yuri Matiyasevich in 1970. The Meaning of 'Meaning' is 1975."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1961"}], how_known: "1961 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Chicago"}], how_known: "The United States is North America in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Princeton; MIT; Harvard"}], how_known: "The posts Britannica names are in the United States."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Britannica."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S3, locator: "the article"}, {source: S1, locator: "the papers"}], how_known: "The 2016 article and the titles Britannica names are English."}
  occupations: {value: ["philosopher", "professor"], certainty: 0.7, cites: [{source: S1, locator: "philosopher"}], how_known: "Britannica."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_late
  fields: {value: ["philosophy of language", "philosophy of mind", "metaphysics"], certainty: 0.7, cites: [{source: S1, locator: "1961; 1975"}], how_known: "The dated results used for the band are 1961 and 1975. Both are in 20c_late. The 2016 essay is after that window and is not a second result of the same kind."}
  lasting_original_contributions:
    - {value: "With Martin Davis and Julia Robinson, the basis of the proof that Hilbert's tenth problem is unsolvable", year: 1961, kind: theory, lasting: "Britannica says Matiyasevich completed the proof in 1970 from that basis.", certainty: 0.7, cites: [{source: S1, locator: "1961"}], how_known: "Britannica. The paper was not opened. This is mathematics, not a theory of a physical system (P30)."}
    - {value: "The Meaning of 'Meaning', semantic externalism", year: 1975, kind: theory, lasting: "Britannica calls it the classic paper: meanings are not purely mental, and reference reaches what is outside the head.", certainty: 0.7, cites: [{source: S1, locator: "1975"}], how_known: "Britannica. The paper was not opened."}
  evidence_of_impact:
    - {value: "Britannica calls him a leading American philosopher, best known for semantic externalism, an antireductionist philosophy of mind, and a defense of realism", kind: "assessment by a later major figure", certainty: 0.7, cites: [{source: S1, locator: "leading American philosopher"}], how_known: "The Britannica article."}
  major_works:
    - {value: "The Meaning of 'Meaning'", year: 1975, kind: "paper or paper series", certainty: 0.7, cites: [{source: S1, locator: "1975"}], how_known: "Britannica. Not read."}
    - {value: "Reading Rosenzweig's Little Book", year: 2016, kind: "paper or paper series", certainty: 0.7, cites: [{source: S3, locator: "Argumenta 1, 2 (2016)"}], how_known: "The journal PDF. This is the text used for God. It is not listed as a second lasting result of the 1961-1975 kind."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The work on Hilbert's tenth problem and semantic externalism is lasting original work.", certainty: 0.7, cites: [{source: S1, locator: "1961; 1975"}], how_known: "Britannica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Britannica says that about the early 1970s he developed an interest in his Jewish heritage. The childhood practice is not described."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not described."}
  parents_and_household:
    - {value: "Father Samuel Putnam, a writer and translator, an active communist, and a columnist for the Daily Worker", name: "Samuel Putnam", role: father, certainty: 0.7, cites: [{source: S1, locator: "Samuel Putnam"}], how_known: "Britannica. He was the only child of Samuel and Riva Putnam."}
    - {value: "Mother Riva Putnam", name: "Riva Putnam", role: mother, certainty: 0.7, cites: [{source: S1, locator: "Riva Putnam"}], how_known: "Britannica."}
  household_circumstances: {value: "Only child of Samuel and Riva Putnam.", certainty: 0.7, cites: [{source: S1, locator: "only child"}], how_known: "Britannica."}
  schooling:
    - {value: "University of Pennsylvania, mathematics and philosophy", stage: university, certainty: 0.7, cites: [{source: S1, locator: "University of Pennsylvania"}], how_known: "Britannica. The years are not given."}
    - {value: "Graduate study at Harvard, then UCLA, Ph.D. 1951 under Hans Reichenbach, on probability", stage: university, years: "to 1951", certainty: 0.7, cites: [{source: S1, locator: "1951"}], how_known: "Britannica."}
  early_mathematics: {value: UNKNOWN, how_known: "University mathematics is stated. Mathematics before 18 is not."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1961-1975", certainty: 0.7, cites: [{source: S1, locator: "1961; 1975"}], how_known: "From the Hilbert-problem paper to The Meaning of 'Meaning'. He died in 2016. The 2016 essay is after the span and is the statement used for God. See changes_over_life."}
  nominal_affiliations:
    - {value: "He says his religious life is saying the Jewish prayers and studying the Tanach, the Talmud, and Jewish philosophy.", certainty: 0.7, cites: [{source: S3, locator: "p. 162"}], how_known: "The 2016 article. Practice is not the code by itself."}
  self_described_science_religion_relation: {value: "He says he does not believe the Jewish Bible, or any book, is the word of God, and that the God he prays to is a human construct. He calls that an atheistic theology, and the abstract says the essay aims to reconcile that religiosity with a plausible naturalism.", certainty: 0.7, cites: [{source: S3, locator: "p. 162"}, {source: S3, locator: "abstract"}], how_known: "The journal article."}
  primary_system: {value: ATHE, basis: written_profession, certainty: 0.5, cites: [{source: S3, locator: "p. 162"}], how_known: "He says the God he prays to is a human construct and accepts the label atheistic theology for his view. Certainty is 0.5 because he also keeps Jewish prayer and study, and he does not say 'there is no God' apart from that construct. Alternative JUDA if the practice is the working worldview.", alternatives: [{value: JUDA, note: "The religious life he describes is Jewish prayer and Jewish texts. If that practice is the worldview and the construct sentence is only a philosophy of the prayers, the code is JUDA.", cites: [{source: S3, locator: "Jewish prayers"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system kept beside the 2016 account."}
  candidate_codes_considered:
    - {code: ATHE, reason: "For: the God of his prayer is a human construct, the Bible is not the word of God, and he accepts 'atheistic theology' as a name for the view."}
    - {code: JUDA, reason: "He prays the Jewish prayers and studies the Tanach and the Talmud. That is practice. The sentences about God are not a confession that a supernatural person gave the Torah."}
    - {code: AGNOS, reason: "Against: he does not say he suspends the question. He says he is aware the God he prays to is a construct."}
    - {code: PANT, reason: "Against: he does not identify God with nature. The essay's naturalism is named in the abstract and is not a claim that the world is God."}
  lio_axes:
    A_locus: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "p. 162"}], how_known: "The journal article, his own essay. Alternative 3 if the needs he says we do not construct are a locus short of a person outside the world.", alternatives: [{value: 3, note: "He says the versions of the available God answer needs that we do not construct. If those needs are a reality beyond the world, A is 3. He still says the God he prays to is a human construct.", cites: [{source: S3, locator: "needs that we do not construct"}]}], rationale: "LIO pole: he does not believe any book is the word of God, and the God he prays to is a human construct, not a supernatural person who answers petition. Nothing transcendent is left as the God of the account he accepts."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S3, locator: "p. 162"}], how_known: "Scored on his account of nature (P6). He is not a scientist under P30: the 1961 result is mathematics, and the 1975 paper is philosophy of language. He rejects the supernatural helper who answers petition, and he does not say nature has no exceptions. P41: B 3 at 0.5, alternative 4. The abstract's 'plausible naturalism' is the aim of the essay, not a no-exception sentence.", alternatives: [{value: 4, note: "P41: rejecting a magic-helper God does not state that nature is exceptionless.", cites: [{source: S3, locator: "supernatural being"}]}], rationale: "Leans LIO: the God who would intervene to help is not the God of his account. He does not say the natural order has no exceptions. Not B 2: a supernatural break is not part of how he says events go. Not B 4."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "He discusses petitionary prayer and Maimonides. He does not state his own account of reward, punishment, or impersonal consequence."}
    D_authority: {value: BELOW_THRESHOLD, how_known: "He says no book is the word of God. That rejects one claim of revelation. He does not state which domain outranks the other across the board."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "The essay does not say whether the same natural rules hold from stars to insects to humans. Not scored from the philosophy of language (P19)."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S3, locator: "p. 162"}], how_known: "A is 4 at 0.7. The false branch uses A only (P10). The alternative A 3 is still at least 3.", rationale: "Not a mid-basin theist. The God of his prayer is not a transcendent person."}
  statements:
    - text: "But I do not believe that the Jewish Bible, or any book, for that matter, is \"the word of God\". I am aware that the God I pray to is a human construct, although, in my view, we construct our various versions of \"the available God\" in response to deep human needs that we do not \"construct\"."
      cites: [{source: S3, locator: "p. 162"}]
      date: "2016"
      context: "Reading Rosenzweig's Little Book, the section on his own religiosity. He has said this is not Rosenzweig's view."
      axes: [A_locus, D_authority]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "Argumenta journal PDF, pages 161-168. The journal site's PDF. Line-break hyphens in the file were joined."
    - text: "Yet, even if mine is an \"atheistic theology\", I find much of value in Rosenzweig, as well as in Buber and Levinas."
      cites: [{source: S3, locator: "p. 162"}]
      date: "2016"
      context: "The same section, after he says Rosenzweig denounced the idea that God is a human projection."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
  changes_over_life:
    - {value: "Britannica: about the early 1970s, after leaving far-left politics, he developed a sustained interest in his Jewish heritage. The 2016 essay is the statement used for the scores.", certainty: 0.7, cites: [{source: S1, locator: "early 1970s"}], how_known: "Britannica dates the turn. It does not quote a God-sentence from the 1970s. The scored sentences are 2016."}
  coder_notes: "Coder's call: ATHE at 0.5, not JUDA, because the God-sentences deny a revealed word and a God who is more than a construct. Coder's call: B 3 at 0.5 under P41. He is not scored as a scientist. The 2016 essay is after the 1961-1975 span and is used under P31. No reversal after the 1970s turn is documented. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The Jewish heritage is named as an interest from the 1970s. A childhood ethnic label is not given."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Britannica says he later took an interest in his Jewish heritage. The childhood religion is not described."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1961-1975", certainty: 0.7, cites: [{source: S1, locator: "1961; 1975"}], how_known: "See working_years. Death is 2016."}
  age_at_first_lasting_contribution: {value: 35, certainty: 0.7, cites: [{source: S1, locator: "1926; 1961"}], how_known: "1961 minus 1926 (P30)."}
  first_evidence_of_lio_type_views: {value: "2016: Reading Rosenzweig's Little Book (age 89)", certainty: 0.5, cites: [{source: S3, locator: "2016"}], how_known: "A 4 is the LIO-type score. B at 0.5 is not an LIO-type view (P27). Earlier books were not read for this. The year might be earlier. Britannica places the Jewish interest in the early 1970s and does not quote a God-sentence."}
  lio_views_relative_to_major_work: {value: "after major work", rationale: "2016 is after 1975.", certainty: 0.7, cites: [{source: S3, locator: "2016"}, {source: S1, locator: "1975"}], how_known: "The dates as used. P31 lets the essay count for the span."}
  worldview_during_major_work: {value: "The scored sentences are from 2016. Britannica dates an interest in Jewish heritage to the early 1970s, at the end of the span. No God-sentence from those years was read.", certainty: 0.5, cites: [{source: S3, locator: "2016"}, {source: S1, locator: "early 1970s"}], how_known: "The essay and Britannica."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The 1961 work is a mathematical proof about equations. The 2016 essay is prose.", certainty: 0.5, cites: [{source: S1, locator: "1961"}], how_known: "Britannica's account of the proof. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "Princeton"}], how_known: "The mathematical logic is the Princeton and later work. Childhood geometry is not stated."}
  circle_present: {value: "no", rationale: "The God he prays to is a human construct. He does not say the world is God.", certainty: 0.7, cites: [{source: S3, locator: "p. 162"}], how_known: "The essay. Lane B only."}
  reading: "Lane B, as belief, not a finding. A constructed God and a rejection of a supernatural helper, with B under 0.7, is not the mid-basin shape. The fear hypothesis is not applied."
  notes: "The 1970s turn is in the change note, not a second score."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "2016: he says the Jewish prayers and texts are his religious life, and that the God he prays to is a human construct, an atheistic theology."
    cites: [{source: S3, locator: "p. 162"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for that stance in the United States in these years."
  practice_gap:
    gap: aligned
    evidence: "The essay states both the prayers and the construct account. No adult text in the pages read drops either."
    cites: [{source: S3, locator: "p. 162"}]

institutions:
  - {value: "Princeton University", role: "taught philosophy", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Princeton"}], how_known: "Britannica. Years are not given there."}
  - {value: "Massachusetts Institute of Technology", role: "taught philosophy", kind: university, years: "until 1976", certainty: 0.7, cites: [{source: S1, locator: "MIT until 1976"}], how_known: "Britannica. The start year is not given there."}
  - {value: "Harvard University", role: "professor, later Cogan University Professor Emeritus", kind: university, years: "1976-2000", certainty: 0.7, cites: [{source: S1, locator: "Harvard; retired in 2000"}], how_known: "Britannica: joined in 1976 and retired in 2000."}
collaborators:
  - {value: "Martin Davis", relation: collaborator, years: "1961", certainty: 0.7, cites: [{source: S1, locator: "Martin Davis"}], how_known: "Britannica. Not a roster id in this file."}
  - {value: "Julia Robinson", relation: collaborator, years: "1961", certainty: 0.7, cites: [{source: S1, locator: "Julia Robinson"}], how_known: "Britannica. Not a roster id in this file."}
  - {value: "Hans Reichenbach", relation: teacher, years: "UCLA, to 1951", certainty: 0.7, cites: [{source: S1, locator: "Hans Reichenbach"}], how_known: "Britannica. Not a roster id in this file."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 315"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Britannica scholars' page, as fetched, did not show a personal byline in the article body."
    - "The 1961 paper and The Meaning of 'Meaning' were not opened."
    - "Jewish Philosophy as a Guide to Life (2008) is cited by him and was not opened."
  open_questions:
    - "The 2008 book, if it states the construct account earlier than 2016."
    - "A sentence that nature has no exceptions would move B from 3 at 0.5."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Hilary Putnam.' https://www.britannica.com/biography/Hilary-Putnam Read as https://kids.britannica.com/scholars/article/Hilary-Putnam/384198"
    url: "https://kids.britannica.com/scholars/article/Hilary-Putnam/384198"
    accessed: 2026-12-12
    reliability_note: "The scholars' page. The fetched article body did not print a personal byline. Used for the life, the posts, and the 1961 and 1975 work. Not for the 2016 God-sentences."
    source_quality: "reference entry"
    used_for: [basics, contribution, childhood, institutions, collaborators, worldview]
  - id: S2
    type: secondary
    kind: database
    author: "Library of Congress"
    citation: "Library of Congress. Putnam, Hilary. Authority n50049338. Fuller name Hilary Whitehall. Birth 1926-07-31, Chicago (Ill.). Death 2016-03-13. The entry quotes a New York Times obituary for Arlington, Mass. https://id.loc.gov/authorities/names/n50049338"
    url: "https://id.loc.gov/authorities/names/n50049338"
    accessed: 2026-12-12
    reliability_note: "An authority file. The birth day is tied to his CIP data sheet. The death place is the Times obituary as quoted there."
    source_quality: other
    used_for: [identity, basics]
  - id: S3
    type: primary
    kind: "journal article"
    author: "Hilary Putnam"
    citation: "Putnam, Hilary. 'Reading Rosenzweig's Little Book.' Argumenta 1, no. 2 (2016): 161-168. https://www.argumenta.org/wp-content/uploads/2016/05/8.-Argumenta-12-Hilary-Putnam-Reading-Rosenzweig%E2%80%99s-Little-Book.pdf"
    url: "https://www.argumenta.org/wp-content/uploads/2016/05/8.-Argumenta-12-Hilary-Putnam-Reading-Rosenzweig%E2%80%99s-Little-Book.pdf"
    accessed: 2026-12-12
    reliability_note: "The journal's PDF of his article. Used for the God-sentences. Jewish Philosophy as a Guide to Life is cited by him and was not opened."
    source_quality: "primary / own words"
    used_for: [worldview, religion_conformity, timing, lane_b]
  - id: S4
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

# Hilary Putnam

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Hilary Whitehall Putnam was born in Chicago on 31 July 1926 and died on 13 March 2016 [S1, S2]. Britannica dates his part in the work on Hilbert's tenth problem to 1961 and The Meaning of 'Meaning' to 1975 [S1]. In a 2016 essay he says the God he prays to is a human construct and that no book is the word of God [S3]. primary_system ATHE at 0.5. A 4 at 0.7. B 3 at 0.5. mid_basin false. He would plot, faded and hollow. The chart image was not redrawn.

## Life and work

Britannica gives the parents, Pennsylvania, the UCLA doctorate under Hans Reichenbach in 1951, and posts at Princeton, MIT, and Harvard [S1]. He retired in 2000 [S1]. The Library of Congress records the name Hilary Whitehall Putnam and quotes an obituary for Arlington, Massachusetts [S2].

## Contribution and impact

The first dated result in the pages read is the 1961 work with Davis and Robinson [S1]. The Meaning of 'Meaning' is 1975 [S1]. The coarse band is 20c_late. The 2016 essay is the text used for God [S3].

## Childhood and education

He was the only child of Samuel and Riva Putnam [S1]. The childhood religion is not described. University mathematics is not a childhood fact.

## Adult working worldview

About the early 1970s he turned to his Jewish heritage [S1]. In 2016 he says his religious life is Jewish prayer and study, that he does not believe any book is the word of God, and that the God he prays to is a human construct. He calls that an atheistic theology [S3]. That is not a transcendent person. He does not say nature has no exceptions, so B stays at 0.5 [S3].

## Heritage (context only)

The Jewish heritage is the later interest Britannica names [S1]. It does not set the code.

## Timing

The span used is 1961 to 1975. He was 35 in 1961 [S1]. The essay is 2016, after the span. No reversal after the 1970s turn was found, so the essay is the statement used.

## Lane B notes (labeled belief model)

The God of the prayer is a construct, not the world named as God [S3]. Belief, not a finding.

## Open questions

The 2008 book, if the construct account is earlier. A no-exception sentence would move B.

## Research log

- 2026-12-12: Read the Britannica scholars' article, the Library of Congress authority, and the Argumenta PDF of Reading Rosenzweig's Little Book. Did not open The Meaning of 'Meaning', the 1961 paper, or Jewish Philosophy as a Guide to Life.
---
