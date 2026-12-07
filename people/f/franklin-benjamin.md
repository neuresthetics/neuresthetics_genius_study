---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-07)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-07
  last_updated: 2026-12-07
  change_log:
    - {date: 2026-12-07, by: "Grok Bot", summary: "Record created from Franklin's Autobiography (Gutenberg eBook 20203, Pine edition) and Pine's introduction. primary_system BELOW_THRESHOLD. A 0 at 0.5 (alt 1). B 3 at 0.5 (alt 2 and alt 4). C 0 at 0.5. D BELOW_THRESHOLD. E UNKNOWN. mid_basin BELOW_THRESHOLD. Would plot faded. Death year not in the pages read. Draft, not reviewed."}

identity:
  id: franklin-benjamin
  display_name: "Benjamin Franklin"
  roster:
    canonical_name: "Benjamin Franklin"
    rank: 255
    F: 2
    models: [Gemini, Grok]
    band: "extended (2)"
    status: core
    field: polymath
    field_bucket: polymath
  full_name: {value: "Benjamin Franklin", certainty: 0.7, cites: [{source: S1, locator: "title"}], how_known: "The autobiography's title and his signature 'B. F.' in the 1731 paper."}
  native_name: {value: UNKNOWN, how_known: "The autobiography is in English. No other form was in the pages read."}
  aliases: []

basics:
  birth:
    date: {value: "1706-01-06", certainty: 0.7, cites: [{source: S1, locator: "note 10"}], how_known: "Griffin's footnote in the Pine edition: Sunday, 6 January, old style, 1706. His own sentence says he was born in Boston and does not give the day. One source for the day. Old style is not converted."}
    place: {value: "Boston, New England", modern_name: "Boston, Massachusetts, United States of America", polity_then: "Massachusetts Bay", certainty: 0.7, cites: [{source: S1, locator: "I, paragraph beginning 'I was the youngest son'"}], how_known: "His own sentence: born in Boston, New England. The modern country is the United States. The polity name Massachusetts Bay is the usual name for that colony; the autobiography says New England and does not use the colony's title."}
  death:
    date: {value: UNKNOWN, how_known: "The autobiography is a letter of 1771 and later memories. Pine's introduction speaks of him in the past and does not give a death year. Not guessed."}
    place: {value: UNKNOWN, how_known: "No death place in the pages read."}
  first_lasting_contribution_year: {value: 1771, certainty: 0.5, cites: [{source: S1, locator: "dateline Twyford, 1771"}], how_known: "The autobiography's dateline is the earliest year the sources date. Pine names the identity of lightning and electricity and the lightning rod with no year. That work might be earlier (P12)."}
  era_bucket: {value: "1750 to 1849", certainty: 0.5, cites: [{source: S1, locator: "dateline Twyford, 1771"}, {source: S2, locator: "Introduction"}], how_known: "1771 falls in this bucket. If the undated electrical work is before 1750, the bucket would be 1600 to 1749. That year was not in the sources.", alternatives: [{value: "1600 to 1749", note: "Only if the electrical result is before 1750. No such year was read.", cites: [{source: S2, locator: "Introduction"}]}]}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "born in Boston, New England"}], how_known: "Boston is in the United States of America, which regions.csv maps to North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Philadelphia passages; Twyford dateline"}], how_known: "The press, the creed, and the Philadelphia years are in North America. He also dates the autobiography at Twyford in England. The lasting pages read are the American life and that letter. North America is the region of the work he describes. England is where he sat to write."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "Dear son; youngest son"}], how_known: "His own words."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the autobiography"}], how_known: "The text read is English, and he says he was a tolerable Latinist, not that Latin was a language of the lasting work."}
  occupations: {value: ["printer", "writer"], certainty: 0.7, cites: [{source: S1, locator: "the printing-house; the autobiography"}], how_known: "His narrative. Pine also calls him a scientist and a diplomat. Those words are the editor's."}

contribution:
  primary_domain: physics
  era_bucket: 18c
  fields: {value: [electricity, printing, public affairs], certainty: 0.7, cites: [{source: S2, locator: "Introduction"}, {source: S1, locator: "printing-house"}], how_known: "Pine leads with lightning and electricity. The autobiography is the life of a printer who also writes the creed and the public projects. Physics is the natural-science result. Invention and politics are real alternatives, noted in coder_notes."}
  lasting_original_contributions:
    - {value: "The identity of lightning and electricity, and the lightning rod", kind: discovery, lasting: "Pine: he perceived that identity and set up the lightning rod.", certainty: 0.7, cites: [{source: S2, locator: "Introduction"}], how_known: "Pine's introduction. No year. This item does not set the first-lasting year (P12). It is a result about a natural system, so he is a scientist for B (P30)."}
    - {value: "The Autobiography", year: 1771, kind: work, lasting: "Pine treats it, with Poor Richard, as writing not surpassed in its kind.", certainty: 0.7, cites: [{source: S1, locator: "dateline Twyford, 1771"}, {source: S2, locator: "Introduction"}], how_known: "He dates the opening letter 1771. Pine's praise is the impact line. Later parts of the book may be later. This file's dateline is 1771."}
  evidence_of_impact:
    - {value: "Pine quotes Lord Jeffrey that Franklin stood high as both statesman and philosopher, and credits the lightning rod", kind: "assessment by a later major figure", certainty: 0.7, cites: [{source: S2, locator: "Introduction"}], how_known: "One introduction. Jeffrey's sentence is given there as quoted by Pine."}
  major_works:
    - {value: "Autobiography, begun at Twyford in 1771", year: 1771, kind: book, certainty: 0.7, cites: [{source: S1, locator: "dateline"}], how_known: "His dateline."}
    - {value: "A Dissertation on Liberty and Necessity, the London pamphlet he later doubted", kind: book, certainty: 0.7, cites: [{source: S1, locator: "paragraph on the London pamphlet"}], how_known: "He describes it. No year in that paragraph. He says he came to think it clever rather than true."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Pine treats the electrical result and the autobiography as lasting original work, not fame alone.", certainty: 0.7, cites: [{source: S2, locator: "Introduction"}], how_known: "Pine."}

childhood:
  family_religion: {value: "Dissenting, and later he says Presbyterian", certainty: 0.7, cites: [{source: S1, locator: "parents had early given me religious impressions; I had been religiously educated as a Presbyterian"}], how_known: "His own retrospective. Both sentences are in the autobiography."}
  family_religious_practice: {value: "His father meant him, as the tithe of his sons, for the service of the Church, and put him to grammar school for that.", certainty: 0.7, cites: [{source: S1, locator: "grammar-school paragraph"}], how_known: "His narrative."}
  parents_and_household:
    - {value: "Father Josiah Franklin, a tallow-chandler and soap-boiler in Boston, not the trade he was bred to", name: "Josiah Franklin", role: father, certainty: 0.7, cites: [{source: S1, locator: "tallow-chandler paragraph"}], how_known: "His narrative. The name Josiah is the 'J. F.' of the family note he prints, born 1655, died 1744. The note is in his text."}
    - {value: "Mother Abiah Folger, second wife, daughter of Peter Folger", name: "Abiah Folger", role: mother, certainty: 0.7, cites: [{source: S1, locator: "My mother, the second wife"}], how_known: "His sentence."}
  household_circumstances: {value: "He was the youngest son and the youngest child but two, of seventeen children he counts, in a working household.", certainty: 0.7, cites: [{source: S1, locator: "seventeen; youngest son"}], how_known: "His count."}
  schooling:
    - {value: "Boston grammar school from age eight, for not quite one year, his father intending him for the Church", stage: "grammar or secondary school", ages: "8", years: "about one year", certainty: 0.7, cites: [{source: S1, locator: "grammar-school paragraph"}], how_known: "His narrative. Who ran the school is not stated."}
    - {value: "A school for writing and arithmetic kept by George Brownell. He learned to write and failed at arithmetic. Taken home at ten.", stage: other, ages: "about 9 to 10", certainty: 0.7, cites: [{source: S1, locator: "Brownell paragraph"}], how_known: "His narrative."}
  early_mathematics: {value: "arithmetic only", certainty: 0.5, cites: [{source: S1, locator: "Cocker's Arithmetick"}], how_known: "He failed arithmetic at school, then later went through Cocker by himself and read a little navigation geometry, and 'never proceeded far.' The age of the Cocker reading is not stated, so this is not claimed as a higher level before 18."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "He mentions navigation geometry and the Port Royal Art of Thinking without an age. Not scored as before 18."}
  early_science_exposure: []
  key_early_reading:
    - {value: "Locke, An Essay Concerning Human Understanding, and the Port Royal Art of Thinking", certainty: 0.7, cites: [{source: S1, locator: "paragraph after Cocker"}], how_known: "He names them. Age not stated."}
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "Boston narrative"}], how_known: "The childhood he describes is in English. He later calls himself a tolerable Latinist, without dating the Latin before 18."}
  notable_events:
    - {value: "At about fifteen he began to doubt Revelation and soon called himself a thorough Deist", certainty: 0.7, cites: [{source: S1, locator: "scarce fifteen"}], how_known: "His retrospective. This is youth, not the working code."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1771", certainty: 0.5, cites: [{source: S1, locator: "dateline Twyford, 1771"}], how_known: "Same span as timing.major_work_period. The electrical work is undated and might start earlier."}
  nominal_affiliations:
    - {value: "He paid an annual subscription for the only Presbyterian minister in Philadelphia, and seldom attended.", years: "Philadelphia years, as told in 1771", certainty: 0.7, cites: [{source: S1, locator: "Presbyterian minister paragraph"}], how_known: "His narrative. Membership is not the code."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages read do not tie the electrical work to the creed. The youth sentence on Revelation is about morals, and it is in the past tense."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The 1771 creed states one God who made all things, governs by providence, should be worshipped by prayer, and will reward virtue and punish vice. That is not DEISM: the rejection of Revelation is told as youth ('this dangerous time of youth'), and the adult creed does not reject revelation (P27). It is not CHRIST: no Christ, and he had left the assemblies. It is not CLTHEI: the use_when needs God acting against or beyond the regular course, and he does not say that. It is not CLASS_THEISM: no argument from the world to a simple immutable God, and he keeps prayer and a ledger. No code reaches 0.5."}
  secondary_system: {value: UNKNOWN, how_known: "No second system. The London pamphlet is a youthful piece he later doubted."}
  candidate_codes_considered:
    - {code: DEISM, reason: "Youth only: at about fifteen he doubted Revelation and 'soon became a thorough Deist,' and 'Revelation had indeed no weight with me, as such.' Past tense, about youth. The 1771 creed does not reject revelation. P27: without that rejection, not DEISM."}
    - {code: CHRIST, reason: "Presbyterian education and a paid subscription. Not the working creed: he absented himself, and the creed he prints has no Christ."}
    - {code: CLTHEI, reason: "Lead only. He wants prayer and a God who governs by providence and rewards and punishes. CLTHEI's use_when also needs action against or beyond the regular course. That sentence is not in the pages read."}
    - {code: CLASS_THEISM, reason: "Against: no a-posteriori argument, and he keeps prayer plus reward and punishment. That is not the simple God whose prayer does not change him."}
    - {code: ATHE, reason: "Against: 'I never doubted, for instance, the existence of the Deity.'"}
  lio_axes:
    A_locus: {value: 0, basis: consistent_private_letters, certainty: 0.5, cites: [{source: S1, locator: "intended creed"}], how_known: "One unpublished autobiography, read on Gutenberg, not checked against a printing. Explicit creed, so 0.5 rather than BELOW_THRESHOLD. Not 0.7: one document. Alternative 1 if 'governs by providence' is read as God remaining inside events rather than as maker.", alternatives: [{value: 1, note: "Providence can be read as presence in events. The creed still says he made all things.", cites: [{source: S1, locator: "creed, second sentence"}]}], rationale: "Interventionist pole: 'one God, who made all things.' The world is what he made, not what he is. He is a person who is to be worshipped."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S2, locator: "Introduction"}, {source: S1, locator: "creed"}], how_known: "Scientist under P30: the listed electrical result is about a natural system. No statement of exceptionless law was read, so P35: B 3 at 0.5, alternative 4, not 4. The creed's 'governs the world by his providence' does not say miracles are the ordinary course and does not say there are no exceptions. Alternative 2 if that providence is particular governance.", alternatives: [{value: 4, note: "P35: working science cannot separate one stated exception from none.", cites: [{source: S2, locator: "Introduction"}]}, {value: 2, note: "If providence means particular acts, the score is mixed rather than a limited exception.", cites: [{source: S1, locator: "creed"}]}], rationale: "Scored on nature (P6). The electrical identity is lawful investigation of lightning. The creed adds governance by providence and does not state a second, unlimited miraculous course. Not B 4, because he never says nature has no exceptions."}
    C_ledger: {value: 0, basis: consistent_private_letters, certainty: 0.5, cites: [{source: S1, locator: "creed, last sentence"}], how_known: "One autobiography. The sentence is explicit.", alternatives: [{value: 1, note: "Reward 'either here or hereafter' might be read as mostly natural consequence plus a residual hereafter.", cites: [{source: S1, locator: "creed"}]}], rationale: "Interventionist pole: 'God will certainly reward virtue and punish vice, either here or hereafter.' A personal ledger. The 'here' clause does not remove the person who rewards."}
    D_authority: {value: BELOW_THRESHOLD, how_known: "Youth: 'Revelation had indeed no weight with me, as such,' and actions are bad or good in their own natures. That sentence is past tense about 'this dangerous time of youth' (P30). The 1771 creed does not repeat it. Not scored for the working years. He is a scientist, so silence in the adult creed is not D by itself (P19)."}
    E_scope: {value: UNKNOWN, how_known: "No statement that the same natural rules hold for every kind of thing, and none about an in-group exemption in events (P7, P19). The moral ledger is on C, not E. Working science is not E."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 0 and B is 3, which is the shape of the true branch, but both are at 0.5. The test needs both at 0.7 or above (P4)."}
  statements:
    - text: "That there is one God, who made all things."
      cites: [{source: S1, locator: "intended creed"}]
      date: "1731"
      context: "He prints this as the substance of a creed tied to a project whose first paper is dated 19 May 1731. He is recalling it in the autobiography."
      axes: [A_locus]
      kind: autobiography
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Gutenberg text of the Pine edition. Not checked against a printing. The creed is inside the autobiography, so the kind is autobiography, not a separate published sheet."
    - text: "That he governs the world by his providence."
      cites: [{source: S1, locator: "intended creed"}]
      date: "1731"
      context: "Second article of the same creed."
      axes: [B_cause, A_locus]
      kind: autobiography
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
    - text: "And that God will certainly reward virtue and punish vice, either here or hereafter."
      cites: [{source: S1, locator: "intended creed"}]
      date: "1731"
      context: "Last article of the same creed."
      axes: [C_ledger]
      kind: autobiography
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
    - text: "I was scarce fifteen, when, after doubting by turns of several points, as I found them disputed in the different books I read, I began to doubt of Revelation itself. [...] I soon became a thorough Deist."
      cites: [{source: S1, locator: "paragraph beginning 'My parents had early given me'"}]
      context: "Retrospective about youth, before the public business. Past tense."
      axes: [D_authority]
      kind: autobiography
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Not used for the working-years code. The cut is marked."
    - text: "Revelation had indeed no weight with me, as such; but I entertain'd an opinion that, though certain actions might not be bad because they were forbidden by it, or good because it commanded them, yet probably these actions might be forbidden because they were bad for us, or commanded because they were beneficial to us, in their own natures"
      cites: [{source: S1, locator: "paragraph after the London pamphlet"}]
      context: "Still the youth narrative. He says this persuasion preserved him through that dangerous time of youth."
      axes: [D_authority]
      kind: autobiography
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Italics in the Gutenberg text are not kept. The sentence is about youth."
  changes_over_life:
    - {value: "At about fifteen he doubted Revelation and called himself a thorough Deist. The 1771 autobiography states a later creed: one maker, providence, prayer, an immortal soul, and reward and punishment, without repeating the rejection of revelation.", year: "about 15, then by 1771", certainty: 0.7, cites: [{source: S1, locator: "scarce fifteen; intended creed"}], how_known: "His own retrospective. The working code follows the 1771 creed, not the youth (P20, P30)."}
  coder_notes: "Coder's call: the creed is explicit, so A and C are 0.5 rather than BELOW_THRESHOLD, under the one-document cap. primary_domain physics, with invention (the rod) and politics as real alternatives. P50 had frozen new people; this file exists because the 2026-12-07 request said to code uncoded core people. Death year was not in the pages read."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "English family. He traces Franklins at Ecton and says his father came to New England.", certainty: 0.7, cites: [{source: S1, locator: "ancestry pages"}], how_known: "His family narrative. Context only."}
  religious_heritage_by_birth: {value: "Dissenting, Presbyterian", certainty: 0.7, cites: [{source: S1, locator: "religious impressions; Presbyterian"}], how_known: "His words. Not the adult code."}
  baptism_or_initiation: {value: "Baptized on the day of his birth, at the Old South Meeting House, in Griffin's footnote", certainty: 0.7, cites: [{source: S1, locator: "note 10"}], how_known: "One footnote. He does not describe the baptism himself."}
  childhood_catechism: {value: UNKNOWN, how_known: "Grammar school was aimed at the Church. No catechism text is named."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1771", certainty: 0.5, cites: [{source: S1, locator: "dateline Twyford, 1771"}], how_known: "Earliest dated lasting item. The electrical result is named and undated, so the start might be earlier (P12). The period does not run past a death year, because no death year was read."}
  age_at_first_lasting_contribution: {value: 65, certainty: 0.5, cites: [{source: S1, locator: "note 10; dateline 1771"}], how_known: "1771 minus 1706, no month adjustment (P30). Certainty follows the first-lasting year, which might be earlier."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is inferred from the electrical result, which is not an LIO-type view (P27). The creed is not scored at 3 or 4 on A, C, or D. No dated statement scored at 3 or 4 was read."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is 0, C is 0, and B is an inference from work with no statement scored at 3 or 4 as an LIO-type view.", certainty: 0.5, cites: [{source: S1, locator: "creed"}, {source: S2, locator: "Introduction"}], how_known: "P27. The electrical year was not read, so nothing earlier was checked in his own electrical papers."}
  worldview_during_major_work: {value: "In the 1771 autobiography he still states one God who made all things and governs by providence, prayer, and a moral ledger. The Deist youth is past tense.", certainty: 0.5, cites: [{source: S1, locator: "creed; scarce fifteen"}], how_known: "His retrospective, one document."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The autobiography is a narrative and a moral chart, not definition-to-consequence form.", certainty: 0.5, cites: [{source: S1, locator: "the autobiography"}], how_known: "Coder's reading of the text read."}
  form_acquired: {value: UNKNOWN, how_known: "Not applicable. No geometric form was found."}
  circle_present: {value: "no", rationale: "The creed says God made all things. That is a maker and a world, not God identical with nature.", certainty: 0.5, cites: [{source: S1, locator: "creed"}], how_known: "His sentence."}
  reading: "Lane B, as belief, not a finding. A maker who rewards and punishes cuts against H1's circle. The fear-of-conformity hypothesis is not applied. Its falsifier is in CODING_GUIDE §2. Paying a minister and seldom attending is the Lane A gap, not a fear verdict."
  notes: "The youth sentence on Revelation is not used as the working code."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "The 1771 creed: one God who made all things, providence, prayer, and reward of virtue. He had left regular Presbyterian worship."
    cites: [{source: S1, locator: "intended creed"}]
  conformity_pressure:
    level: unknown
    evidence: "He describes leaving public worship in Philadelphia and paying the minister anyway. No sanction for dissent is documented in the pages read."
  practice_gap:
    gap: mixed
    evidence: "The creed says God ought to be worshipped by prayer. He also writes that he seldom attended public worship, while paying the Presbyterian subscription."
    cites: [{source: S1, locator: "creed; seldom attended"}]

institutions:
  - {value: "His Philadelphia printing house", role: "printer", kind: commercial, certainty: 0.7, cites: [{source: S1, locator: "printing-house paragraph"}], how_known: "His narrative. Years are not reduced to a single span here."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 255"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Birth day is Griffin's footnote, old style, one source. His own sentence gives Boston, not the day."
    - "Death year was not in the autobiography or in Pine's introduction as read."
    - "The electrical result has no year in Pine. The first-lasting year 1771 might be late."
    - "Gutenberg text, not checked against a printing of the autobiography."
  open_questions:
    - "Death date and place, from a record or a signed biography."
    - "A year for the electrical papers, which would move the span and maybe the P2 bucket."
    - "The letter to Ezra Stiles was not read. It might raise or lower the adult rejection of revelation."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Benjamin Franklin"
    citation: "Franklin, Benjamin. Autobiography of Benjamin Franklin. Ed. Frank Woodworth Pine. Project Gutenberg eBook 20203. https://www.gutenberg.org/cache/epub/20203/pg20203.txt"
    url: "https://www.gutenberg.org/cache/epub/20203/pg20203.txt"
    accessed: 2026-12-07
    reliability_note: "His autobiography, unpublished in his lifetime, so the private ceiling applies. Read as an unofficial web copy of the Pine edition. Not checked against a printing. Editor footnotes are not his words."
    source_quality: "unofficial web copy"
    used_for: [identity, basics, contribution, childhood, worldview, heritage, timing, institutions]
  - id: S2
    type: secondary
    kind: other
    author: "Frank Woodworth Pine"
    citation: "Pine, Frank Woodworth. Introduction to Autobiography of Benjamin Franklin, in the Gutenberg text of his edition (eBook 20203)."
    url: "https://www.gutenberg.org/cache/epub/20203/pg20203.txt"
    accessed: 2026-12-07
    reliability_note: "The editor's introduction in the same file. Used for the electrical result and for Jeffrey's assessment. Not a substitute for Franklin's papers."
    source_quality: other
    used_for: [contribution, worldview]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-07
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Benjamin Franklin

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Benjamin Franklin was born in Boston in 1706, on the day Griffin's footnote gives, and wrote the autobiography dated at Twyford in 1771 [S1]. Pine credits him with the identity of lightning and electricity and with the lightning rod [S2]. primary_system is below the bar. A 0 at 0.5 (alternative 1). B 3 at 0.5 (alternatives 2 and 4). C 0 at 0.5. D is below the bar for the working years. E is unknown. mid_basin is below the bar. He would plot, faded. The death year was not in the pages read. The chart image was not redrawn.

## Life and work

He says he was the youngest son but two, born in Boston, New England, of Abiah Folger and a father who became a tallow-chandler [S1]. Griffin's footnote dates the birth 6 January 1706, old style, and says he was baptized that day [S1]. At eight he went to grammar school, aimed at the Church, and then to Brownell's writing school, and home at ten [S1]. The autobiography's opening letter is dated Twyford, 1771 [S1]. No death year was in that text or in Pine's introduction [S1, S2].

## Contribution and impact

Pine says he saw that lightning and electricity are the same thing and set up the lightning rod, and treats the autobiography as lasting writing [S2]. The rod and the identity have no year in that introduction, so they do not set the first year [S2]. The dated item is the autobiography, 1771 [S1]. That year might be later than the electrical work.

## Childhood and education

His parents gave him religious impressions in the Dissenting way, and he calls the education Presbyterian [S1]. He names Locke and the Port Royal logic without an age [S1]. Arithmetic came late, from Cocker, after he had failed it at school [S1].

## Adult working worldview

At about fifteen he doubted Revelation and called himself a thorough Deist [S1]. He tells that as youth. In the same book he prints a creed: one God who made all things, who governs by providence, who should be worshipped, and who will reward virtue and punish vice either here or hereafter [S1]. He seldom attended public worship and still paid the Presbyterian minister [S1]. The working code stays below the bar. DEISM needs a rejection of revelation in the working years, and this creed does not state one [S1]. The electrical result makes him a scientist for B, at 0.5, with 4 and 2 as the alternatives [S2, S1].

## Heritage (context only)

He tells an English family story and a New England childhood [S1]. The baptism is Griffin's footnote [S1]. None of that sets the code.

## Timing

The span used here is 1771, age 65 if that is the first dated lasting year [S1]. It might start earlier. No statement scored at 3 or 4 counts as an LIO-type view. B is an inference from the work [S2].

## Lane B notes (labeled belief model)

The creed is a maker and a ledger, not the circle [S1]. That cuts against H1, as belief, not as a finding. The gap between the creed and his attendance is Lane A. It is not a fear verdict.

## Open questions

The death date. A year for the electrical papers. The Stiles letter, which was not read, and which might change the adult line on revelation.

## Research log

- 2026-12-07: Read the Gutenberg Pine text of the autobiography (eBook 20203), including the creed, the youth paragraphs on Revelation, the Boston schooling, and Pine's introduction. Did not open a printing, the electrical papers, or the Stiles letter.
---
