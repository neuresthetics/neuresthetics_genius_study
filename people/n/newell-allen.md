---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 3
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the June 1991 oral history. The Episcopalian sentence is still there. A search of the transcript found no sentence that places God or denies one. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from Dennis's Britannica article body. B 3 at 0.5 from the 1991 lecture: the world is governed by physics, with no stated no-exception (P16). A below the bar: apostate Christian is a departure, not a locus. Would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Added the June 1991 oral history: he says he is an Episcopalian. The December lecture still says apostate Christian. A stays below the bar. He would not plot."}

identity:
  id: newell-allen
  display_name: "Allen Newell"
  roster:
    canonical_name: "Allen Newell"
    rank: 240
    F: 2
    models: [Claude, DeepSeek]
    band: "extended (2)"
    status: core
    field: computer science
    field_bucket: "computer science / AI"
  full_name: {value: "Allen Newell", certainty: 0.7, cites: [{source: S1, locator: "Allen Newell"}], how_known: "Dennis's article body. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases: []

basics:
  birth:
    date: {value: "1927-03-19", certainty: 0.7, cites: [{source: S1, locator: "March 19, 1927"}], how_known: "The article body. One source."}
    place: {value: "San Francisco, California", modern_name: "San Francisco, California, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "San Francisco"}], how_known: "The article."}
  death:
    date: {value: "1992-07-19", certainty: 0.7, cites: [{source: S1, locator: "July 19, 1992"}], how_known: "The article body. One source. It also says he died aged 65."}
    place: {value: "Pittsburgh, Pennsylvania", modern_name: "Pittsburgh, Pennsylvania, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Pittsburgh"}], how_known: "The article."}
  first_lasting_contribution_year: {value: 1956, certainty: 0.7, cites: [{source: S1, locator: "1956"}], how_known: "The Logic Theorist, unveiled in 1956 with Simon and Shaw. The General Problem Solver first ran in 1957."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1956"}], how_known: "1956 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "San Francisco"}], how_known: "The United States is North America in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Pittsburgh"}], how_known: "RAND in Santa Monica, then Carnegie in Pittsburgh."}
  sex_as_recorded: {value: "male", certainty: 1.0, cites: [{source: S1, locator: "he"}, {source: S2, locator: "I'm"}], how_known: "The article uses he. The lecture is first person. Two sources."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S2, locator: "the lecture"}], how_known: "The lecture and the article are English."}
  occupations: {value: ["computer scientist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "computer scientist"}], how_known: "The article."}

contribution:
  primary_domain: computer_science
  era_bucket: 20c_late
  fields: {value: ["artificial intelligence", "cognitive psychology"], certainty: 0.7, cites: [{source: S1, locator: "1956"}, {source: S1, locator: "1992"}], how_known: "From the Logic Theorist in 1956 to the National Medal of Science in 1992, the year he died. The coarse band is 20c_late. The lecture's question is how mind occurs in the physical universe. That is a scientific question on his account. The programs are the listed work."}
  lasting_original_contributions:
    - {value: "The Logic Theorist", year: 1956, kind: work, lasting: "The article calls it one of the first AI programs, unveiled in 1956 with Simon and Shaw, able to solve logic problems such as those in Principia Mathematica.", certainty: 0.7, cites: [{source: S1, locator: "1956"}], how_known: "The article. The program was not run."}
    - {value: "The General Problem Solver", year: 1957, kind: work, lasting: "The article says it first ran in 1957 and applied heuristic techniques, then a means-ends analysis.", certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "The article."}
  evidence_of_impact:
    - {value: "A.M. Turing Award, 1975, with Herbert Simon", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1975"}], how_known: "The article."}
  major_works:
    - {value: "The Logic Theorist", year: 1956, kind: other, certainty: 0.7, cites: [{source: S1, locator: "1956"}], how_known: "The article. A program, not a book."}
  honours:
    - {value: "A.M. Turing Award", year: 1975, certainty: 0.7, cites: [{source: S1, locator: "1975"}], how_known: "The article, shared with Simon."}
    - {value: "National Medal of Science", year: 1992, certainty: 0.7, cites: [{source: S1, locator: "1992"}], how_known: "The article."}
  definition_fit: {value: "clearly meets", rationale: "The Logic Theorist and the General Problem Solver are lasting original work in artificial intelligence, and the article marks them.", certainty: 0.7, cites: [{source: S1, locator: "Logic Theorist"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "He calls himself an apostate Christian in 1991. A childhood church is not named."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "San Francisco is the birthplace. The household is not described."}
  schooling:
    - {value: "Bachelor's degree in physics, Stanford, 1949, after two years in the Navy. A year of mathematics at Princeton, 1950. Ph.D. at the Carnegie Institute of Technology, 1957.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "1949"}], how_known: "The article."}
  early_mathematics: {value: UNKNOWN, how_known: "The physics degree is 1949, when he was 22. Nothing before 18 is dated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "Two years in the U.S. Navy in the Second World War, then a physics degree.", certainty: 0.7, cites: [{source: S1, locator: "Navy"}], how_known: "The article. The Navy years are about 1945-1947, so he was 18 or older."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "San Francisco"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1956-1992", certainty: 0.7, cites: [{source: S1, locator: "1956"}, {source: S1, locator: "1992"}], how_known: "From the Logic Theorist to his death. The 1991 lecture is inside the span."}
  nominal_affiliations:
    - {value: "In the 1991 lecture he calls himself an apostate Christian, while describing a scientific conversion.", certainty: 0.7, cites: [{source: S2, locator: "apostate Christian"}], how_known: "(interview) The lecture transcript."}
    - {value: "In the June 1991 oral history he says he is an Episcopalian, while contrasting himself with Calvinist duty.", certainty: 0.7, cites: [{source: S4, locator: "Episcopalian"}], how_known: "(interview) The Charles Babbage Institute transcript."}
  self_described_science_religion_relation: {value: "He says we now know the world is governed by physics, and that biology nestles within that, and he asks how mind will do that as well.", certainty: 0.7, cites: [{source: S2, locator: "governed by physics"}], how_known: "(interview) The lecture."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "In December 1991 he calls himself an apostate Christian. In June 1991 he says he is an Episcopalian. The two sentences are six months apart. Neither says there is no God, and neither places God. CHRIST and ATHE are both live. The code stays below the bar.", note: "The two 1991 sentences do not settle a code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "He calls himself an apostate Christian. He does not say there is no God. Not scored."}
    - {code: CHRIST, reason: "Against as the adult code: apostate is the word he uses."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "(interview) Apostate Christian says he has left that confession. The June oral history says he is an Episcopalian. Neither sentence says where a God is, or that there is none.", note: "A departure and a church name, not a locus."}
    B_cause: {value: 3, basis: recorded_interview, certainty: 0.5, cites: [{source: S2, locator: "governed by physics"}], how_known: "(interview) Scored on his account of nature (P6). He says the world is governed by physics. He does not say the governance has no exceptions, so not 4, and the certainty is 0.5 (P16 addendum).", alternatives: [{value: 4, note: "If governed by physics is exceptionless, B is 4. He does not say that.", cites: [{source: S2, locator: "governed by physics"}]}], rationale: "Leans LIO, on nature: the world is governed by physics, and biology nestles within that. No exception is stated, and no claim that there is none. Not B 4 as the value."}
    C_ledger: {value: UNKNOWN, how_known: "Not stated."}
    D_authority: {value: UNKNOWN, how_known: "The lecture ranks scientific questions against a philosopher's mind-body question. It does not rank revelation against observation."}
    E_scope: {value: 3, basis: recorded_interview, certainty: 0.5, cites: [{source: S2, locator: "biology nestles"}], how_known: "(interview) Scored on the world's order (P7). Physics governs the world, and biology nestles in it. The open question is mind. Certainty 0.5 because mind is the part he says is not yet settled inside that governance.", alternatives: [{value: 4, note: "If physics already covers every kind of being, including mind, E is 4. He poses mind as the open question.", cites: [{source: S2, locator: "how will mind"}]}], rationale: "Leans LIO on the world's order: one physics, with biology inside it. Mind is the stated open case, not an in-group exception."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar, and B is at 0.5. The true branch needs both at 0.7 (P4).", note: "Both the missing locus and the 0.5 on B keep it below the bar."}
  statements:
    - text: "We now know that the world is governed by physics. We now understand the way biology nestles comfortably within that."
      cites: [{source: S2, locator: "governed by physics"}]
      date: "1991-12-04"
      context: "Desires and Diversions, a lecture at Carnegie Mellon, 4 December 1991. He has just asked how the human mind can occur in the physical universe."
      axes: [B_cause, E_scope]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "(interview) A lecture transcript, not a private recording I heard. The date is the date on the transcript."
    - text: "And I'm an apostate Christian, so I can tell you, I've been through conversion experiences before, and this is one of those."
      cites: [{source: S2, locator: "apostate Christian"}]
      date: "1991-12-04"
      context: "He is describing the afternoon at RAND when Oliver Selfridge's talk became, for him, a scientific conversion."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "(interview) The conversion he is comparing is the scientific one. Apostate Christian is the earlier one."
    - text: "I'm an Episcopalian, so I don't come from that part of the world."
      cites: [{source: S4, locator: "Episcopalian"}]
      date: "1991-06"
      context: "Oral history interview with Arthur L. Norberg, 10-12 June 1991. He is talking about duty, and he says he is not a Calvinist."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "(interview) The Charles Babbage Institute transcript. The sentence names a church. It does not place God. The December lecture says apostate Christian."
  changes_over_life:
    - {value: "In June 1991 he says he is an Episcopalian. In December 1991 he calls himself an apostate Christian. Both sentences are inside the span. Neither places God.", certainty: 0.7, cites: [{source: S4, locator: "Episcopalian"}, {source: S2, locator: "apostate Christian"}], how_known: "The two 1991 interviews."}
  coder_notes: "Coder's call: B is 3 at 0.5 because governed by physics does not say there are no exceptions (P16). A stays below the bar. The Episcopalian sentence does not settle A. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Apostate Christian implies an earlier Christianity. A childhood church is not named."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1956-1992", certainty: 0.7, cites: [{source: S1, locator: "1956"}, {source: S1, locator: "1992"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 29, certainty: 0.7, cites: [{source: S1, locator: "1927"}, {source: S1, locator: "1956"}], how_known: "1956 minus 1927, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is 3 at 0.5, under the 0.7 bar for a dated LIO-type view. No axis is at 3 or 4 with certainty 0.7."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The 1991 sentence is inside the span and is at 0.5.", certainty: 0.7, cites: [{source: S2, locator: "1991"}], how_known: "The lecture."}
  worldview_during_major_work: {value: "The 1991 lecture is inside the span. No earlier sentence on physics or on the church was read.", certainty: 0.7, cites: [{source: S2, locator: "1991"}], how_known: "The programs were not read for a different view."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work is a formal program, the Logic Theorist, and later production systems.", certainty: 0.7, cites: [{source: S1, locator: "Logic Theorist"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1956"}], how_known: "The Logic Theorist is 1956, when he was 29."}
  circle_present: {value: "no", rationale: "He does not identify a God with the physical world. He says the world is governed by physics.", certainty: 0.7, cites: [{source: S2, locator: "governed by physics"}], how_known: "The lecture. Lane B only."}
  reading: "Lane B, as belief, not a finding. A world governed by physics, without a stated God, is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The scientific conversion is not a religious one."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: mixed
    detail: "In June 1991 he says he is an Episcopalian. In December 1991 he calls himself an apostate Christian."
    cites: [{source: S4, locator: "Episcopalian"}, {source: S2, locator: "apostate Christian"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in the United States in his adult years."
  practice_gap:
    gap: mixed
    evidence: "The June interview names the Episcopal church. The December lecture states a departure. Practice is not described in either."
    cites: [{source: S4, locator: "Episcopalian"}, {source: S2, locator: "apostate Christian"}]

institutions:
  - {value: "Stanford University", role: "bachelor's degree in physics, 1949", kind: university, years: "to 1949", certainty: 0.7, cites: [{source: S1, locator: "1949"}], how_known: "The article."}
  - {value: "RAND Corporation", role: "from 1950; the Logic Theorist was built with Simon and Shaw there and at Carnegie", kind: "research institute", years: "from 1950", certainty: 0.7, cites: [{source: S1, locator: "RAND"}], how_known: "The article."}
  - {value: "Carnegie Institute of Technology, later Carnegie Mellon University", role: "Ph.D. 1957, then faculty", kind: university, years: "from the mid-1950s", certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "The article. The 1991 lecture is at Carnegie Mellon."}
collaborators:
  - {value: "Herbert A. Simon", relation: collaborator, roster_id: simon-herbert, certainty: 0.7, cites: [{source: S1, locator: "Herbert A. Simon"}], how_known: "The article. He is on the roster."}
  - {value: "J. Clifford Shaw", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Clifford Shaw"}], how_known: "The article. Not on the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 240"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "B is 0.5 because governed by physics does not say there are no exceptions."
    - "Apostate Christian is not a stated place for God."
  open_questions:
    - "A letter that says there is no God, or that physics has no exceptions."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Michael Aaron Dennis"
    citation: "Dennis, Michael Aaron. 'Allen Newell.' Encyclopaedia Britannica. https://www.britannica.com/biography/Allen-Newell"
    url: "https://www.britannica.com/biography/Allen-Newell"
    accessed: 2026-12-12
    reliability_note: "A signed article. The body was used. The Top Questions box was not used."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: primary
    kind: other
    author: "Allen Newell"
    citation: "Newell, Allen. 'Desires and Diversions.' Lecture, Carnegie Mellon University, 4 December 1991. Transcript: https://amturing.acm.org/pdf/NewellTuringTranscript.pdf"
    url: "https://amturing.acm.org/pdf/NewellTuringTranscript.pdf"
    accessed: 2026-12-12
    reliability_note: "His lecture, in the ACM Turing Award transcript. Interview ceiling (P8) for the spoken words. B is at 0.5 for the further reason in P16."
    source_quality: "primary / own words"
    used_for: [worldview, religion_conformity]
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
    type: primary
    kind: other
    author: "Allen Newell"
    year: 1991
    citation: "Newell, Allen. Oral history interview with Arthur L. Norberg, 10-12 June 1991, Pittsburgh. Charles Babbage Institute, OH 227. https://conservancy.umn.edu/bitstream/handle/11299/107544/oh227an.pdf"
    url: "https://conservancy.umn.edu/bitstream/handle/11299/107544/oh227an.pdf"
    accessed: 2026-12-26
    reliability_note: "A transcript of his oral history. Used for the Episcopalian sentence. Not used to settle A."
    source_quality: "primary / own words"
    used_for: [worldview, religion_conformity]
---

# Allen Newell

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Allen Newell was born in San Francisco on 19 March 1927 and died in Pittsburgh on 19 July 1992 [S1]. The Logic Theorist is 1956 [S1]. In a lecture on 4 December 1991 he says the world is governed by physics, and that he is an apostate Christian [S2]. In June 1991 he says he is an Episcopalian [S4]. primary_system is below the bar. A is below the bar. B is 3 at 0.5. He would not plot. The chart image was not redrawn.

## Life and work

Navy service, a physics degree at Stanford in 1949, RAND, and a 1957 doctorate at Carnegie are the article's account [S1]. The Turing Award with Simon is 1975 [S1].

## Contribution and impact

The span used is 1956 to 1992. The coarse band is 20c_late.

## Childhood and education

The article does not describe a childhood church. The apostate line is the 1991 lecture [S2].

## Adult working worldview

He asks how mind can occur in a physical universe, and he says the world is governed by physics and biology nestles within that [S2]. That is B 3 at 0.5, because he does not say the governance has no exceptions. Apostate Christian is a departure [S2]. In June 1991 he says he is an Episcopalian [S4]. Neither sentence says where a God is. A stays below the bar.

## Heritage (context only)

Nothing further was read.

## Timing

He was 29 in 1956 [S1]. The lecture is 1991, inside the span. No axis is at 3 or 4 with certainty 0.7.

## Lane B notes (labeled belief model)

The Logic Theorist is a formal program [S1]. He does not identify a God with the physical world [S2]. Not a completed mid-basin case. Belief, not a finding.

## Open questions

A letter that says there is no God, or that physics has no exceptions.

## Research log

- 2026-12-12: Read Dennis's Britannica article body, skipping the Top Questions, and the ACM transcript of the 4 December 1991 lecture.
- 2026-12-31: Re-read the oral history transcript. A stays below the bar.
- 2026-12-26: Read the Charles Babbage Institute oral history of June 1991. He says he is an Episcopalian. A stays below the bar.
