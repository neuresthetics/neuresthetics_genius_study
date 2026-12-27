---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-26
  change_log:
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from the Britannica article body (Brian Duignan). B from his 1978 New York Review essay Otherworldly and his 1979 reply. primary_system BELOW_THRESHOLD. A UNKNOWN: the essay does not mention God, and a quoted childhood doubt of heaven is not the adult score. B 4 at 0.7 under P40 (alt BELOW_THRESHOLD). Would not plot. What I Believe (1984) was not opened. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "A moved from unknown to 4 at 0.5, and the code to ATHE at 0.5. The 1988 Cogito interview says there is no such thing as God in any ordinary sense, and that he is not a religious man. The interview is after the 1960-1985 span, so 0.5. mid_basin false at 0.5. Would plot faded and hollow."}

identity:
  id: quine-w-v-o
  display_name: "W.V.O. Quine"
  roster:
    canonical_name: "W.V.O. Quine"
    rank: 405
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: philosophy-logic
    field_bucket: philosophy
  full_name: {value: "Willard Van Orman Quine", certainty: 1.0, cites: [{source: S1, locator: "lede"}, {source: S3, locator: "title"}], how_known: "The Britannica article body and his signed New York Review essay."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. No other form is given."}
  aliases:
    - {name: "Willard Van Orman Quine", kind: other}

basics:
  birth:
    date: {value: "1908-06-25", certainty: 1.0, cites: [{source: S1, locator: "Quick Facts"}, {source: S4, locator: "June 25, 1908"}], how_known: "The Britannica article body and Gibson's quotation of the life dates. The Top Questions box on the Britannica page was not used."}
    place: {value: "Akron, Ohio", modern_name: "Akron, Ohio, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "Akron, Ohio"}, {source: S4, locator: "Akron, Ohio"}], how_known: "Both sources. Gibson's chapter is quoting the setting of the autobiography."}
  death:
    date: {value: "2000-12-25", certainty: 0.7, cites: [{source: S1, locator: "Quick Facts"}], how_known: "The Britannica article body. One source for the day. The essay and the reply are earlier."}
    place: {value: "Boston, Massachusetts", modern_name: "Boston, Massachusetts, United States", certainty: 0.7, cites: [{source: S1, locator: "Boston, Massachusetts"}], how_known: "The Britannica article body. One source."}
  first_lasting_contribution_year: {value: 1960, certainty: 0.5, cites: [{source: S1, locator: "Word and Object (1960)"}], how_known: "Word and Object is the earliest book the article body dates. He joined the Harvard faculty in 1936, and the article does not date the logic of those years. The year might be earlier."}
  era_bucket: {value: "1950 on", certainty: 0.5, cites: [{source: S1, locator: "1960"}], how_known: "1960 is in this bucket (P2). An earlier book, if dated, would still be in it if it fell in 1950 or after, and might not be if it fell before. The article does not date one."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "Ohio, U.S."}], how_known: "The United States is North America in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Harvard"}], how_known: "Harvard from 1936 until retirement in 1978, with naval intelligence in Washington from 1942 to 1945. The 1932-33 European fellowship is before the dated book."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article body uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S3, locator: "the essay"}, {source: S1, locator: "the books"}], how_known: "The essay, the reply, and the books named in the article are English."}
  occupations: {value: ["philosopher", "logician", "professor"], certainty: 0.7, cites: [{source: S1, locator: "logician and philosopher"}], how_known: "The article body. Full professor at Harvard in 1948. Retired in 1978."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_late
  fields: {value: ["philosophy", "logic"], certainty: 0.5, cites: [{source: S1, locator: "1960"}, {source: S1, locator: "1985"}], how_known: "The dated books in the article run from Word and Object (1960) to the autobiography (1985). Those years are in 20c_late. An undated earlier book could move the start. He is not a scientist under P30: the lasting work is philosophy, not a theory of a physical system."}
  lasting_original_contributions:
    - {value: "Word and Object, his account of language, ontology, and translation", year: 1960, kind: work, lasting: "The article body treats it as one of the books of the outlook he had formed by the 1950s, including the indeterminacy of translation.", certainty: 0.7, cites: [{source: S1, locator: "Word and Object (1960)"}], how_known: "The article body. The book was not opened."}
    - {value: "The Roots of Reference", year: 1974, kind: work, lasting: "Named in the article body among his books. The book was not opened.", certainty: 0.7, cites: [{source: S1, locator: "1974"}], how_known: "The article body."}
    - {value: "The Time of My Life, an autobiography", year: 1985, kind: work, lasting: "Named in the article body. Not opened. It is the latest dated book there.", certainty: 0.7, cites: [{source: S1, locator: "1985"}], how_known: "The article body. Gibson quotes two pages of it. Those pages were not read in the book."}
  evidence_of_impact:
    - {value: "The article calls him one of the dominant figures in Anglo-American philosophy in the last half of the twentieth century", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "dominant figures"}], how_known: "Brian Duignan's article body."}
  major_works:
    - {value: "Word and Object", year: 1960, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1960"}], how_known: "The article body. Not opened."}
    - {value: "Otherworldly, a review of Nelson Goodman, Ways of Worldmaking", year: 1978, kind: other, certainty: 1.0, cites: [{source: S3, locator: "November 23, 1978"}], how_known: "The New York Review text, signed by him. Used for B. Not a book."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Word and Object and the rejection of the analytic-synthetic distinction are lasting original work in philosophy. The article marks the standing.", certainty: 0.7, cites: [{source: S1, locator: "Word and Object"}], how_known: "The article body."}

childhood:
  family_religion: {value: "Congregational", certainty: 0.5, cites: [{source: S4, locator: "TL 14"}], how_known: "Gibson quotes the autobiography: Sunday school about half the time, seldom church, and his mother later a deaconess in the Congregational Church. Secondary quotation. The book was not opened. Childhood, not the adult code."}
  family_religious_practice: {value: "Sent to Sunday school about half the time, and seldom to church, on the quotation Gibson prints.", certainty: 0.5, cites: [{source: S4, locator: "TL 14"}], how_known: "Secondary quotation of the autobiography. The book was not opened."}
  parents_and_household:
    - {value: "Mother Harriet Ellis Van Orman, housewife and public-school teacher, later a deaconess. Brother Robert Cloyd Quine, about a year and a half older.", role: mother, certainty: 0.5, cites: [{source: S4, locator: "Harriet Ellis Van Orman"}], how_known: "Gibson's chapter. The autobiography was not opened. The father's name is not in the pages of that chapter that were read."}
  household_circumstances: {value: UNKNOWN, how_known: "Akron is the birthplace. The household beyond Sunday school and the mother's teaching is not in the pages read."}
  schooling:
    - {value: "Oberlin College, mathematics and logic, 1926-1930", stage: university, years: "1926-1930", certainty: 0.7, cites: [{source: S1, locator: "Oberlin College"}], how_known: "The article body."}
    - {value: "Harvard University, Ph.D. 1932, faculty from 1936, full professor 1948, retired 1978", stage: university, years: "1932-1978", certainty: 0.7, cites: [{source: S1, locator: "Ph.D. in 1932"}], how_known: "The article body. A junior fellow for three years before 1936."}
  early_mathematics: {value: UNKNOWN, how_known: "Oberlin mathematics is university, not a course before 18. Nothing earlier is dated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events:
    - {value: "Gibson quotes him as worrying, at about nine, over the absurdity of heaven and eternal life, and then deciding the jeopardy of those doubts was illusory if the doubts were right. He says he told friends and not his parents.", certainty: 0.5, cites: [{source: S4, locator: "TL 14"}], how_known: "Secondary quotation. Age nine is childhood. It is not the adult score (P29)."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1960-1985", certainty: 0.5, cites: [{source: S1, locator: "1960"}, {source: S1, locator: "1985"}], how_known: "From Word and Object to the autobiography, the dated books. The start might be earlier. See the first-lasting note."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the 1978 essay he says nothing happens in the world, not the flutter of an eyelid or the flicker of a thought, without some redistribution of microphysical states, and that the physical world is the world. He does not mention God in that essay.", certainty: 0.7, cites: [{source: S3, locator: "microphysical states"}], how_known: "The New York Review text. His 1979 reply confirms that redistribution includes particles carried along."}
  primary_system: {value: ATHE, basis: recorded_interview, certainty: 0.5, cites: [{source: S6, locator: "no such thing"}], how_known: "(interview) In the 1988 Cogito interview he says his philosophy can say of God that there is no such thing, in any ordinary sense, and that he is not a religious man. Certainty 0.5 because the interview is after the 1960-1985 span (P20), and because the page is a web PDF of the 1999 collection. Alternative BELOW_THRESHOLD if the hedge about extraordinary senses leaves the denial short of a code.", alternatives: [{value: BELOW_THRESHOLD, note: "If 'there is no answering for extraordinary senses' means he has not denied every sense of God, the code stays below the bar. He says there is no such thing in any ordinary sense.", cites: [{source: S6, locator: "extraordinary senses"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system in the pages read."}
  candidate_codes_considered:
    - {code: ATHE, reason: "The 1988 interview says there is no such thing as God in any ordinary sense. Scored at 0.5 because the interview is after the span."}
    - {code: AGNOS, reason: "Against: he does not suspend judgment in the essay."}
    - {code: PANT, reason: "Against: he does not identify a God with nature."}
    - {code: EMPIR, reason: "The article describes his empiricism. That is a method. It is not the metaphysics scored here, and the article is not his sentence."}
  lio_axes:
    A_locus: {value: 4, basis: recorded_interview, certainty: 0.5, cites: [{source: S6, locator: "no such thing"}], how_known: "(interview) Scored on the locus. He says there is no such thing as God in any ordinary sense of the word. That is no God outside the world, and none he puts in it. Certainty 0.5 because the interview is after the 1960-1985 span (P20). Alternative BELOW_THRESHOLD if extraordinary senses leave a God he has not denied.", alternatives: [{value: BELOW_THRESHOLD, note: "If the extraordinary-sense hedge means he has not denied God, A stays below the bar.", cites: [{source: S6, locator: "extraordinary senses"}]}], rationale: "At the pole of no God. The ordinary sense is denied. The hedge about extraordinary senses is why the certainty is not higher, beside the date."}
    B_cause: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "there had to be"}, {source: S2, locator: "along for the ride"}], how_known: "Scored on his account of nature (P6). He is not a scientist (P30). P40: a stated necessity that rules out an event with no physical redistribution is B 4, at most 0.7, with BELOW_THRESHOLD as the alternative. The reply says he meant redistribution to include particles merely carried along, because their distances change. The 1978 sentence is the claim. The reply agrees.", alternatives: [{value: BELOW_THRESHOLD, note: "If 'there had to be' is only what a physicist will insist on, and not a claim that nature cannot contain another kind of event, B is below the bar. P40 names that alternative.", cites: [{source: S3, locator: "the very business of physics"}]}], rationale: "LIO pole: nothing happens, not an eyelid or a thought, without a redistribution of microphysical states, and some reshuffling at that level had to be. He says physics can settle for no less, and that full coverage of that kind is the business of physics and only of physics. The reply keeps the claim when the particles are only carried along. Not a limited exception."}
    C_ledger: {value: UNKNOWN, how_known: "The essay and the reply do not state a ledger of reward, punishment, or impersonal moral consequence."}
    D_authority: {value: UNKNOWN, how_known: "The essay ranks physical theory above Goodman's other world-versions. It does not rank revelation against observation. Revelation is not in the essay."}
    E_scope: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "not the flutter of an eyelid"}], how_known: "Scored on the world's order (P7). The same necessity covers an eyelid, a thought, and, in the reply, gravitation. No in-group exemption is stated. Alternative 3 if a thought is a human remainder the sentence does not really cover. He names the thought in the sentence.", alternatives: [{value: 3, note: "If the flicker of a thought is an example he does not mean as the same rule for persons and stones, E is 3. The sentence lists it with the eyelid.", cites: [{source: S3, locator: "flicker of a thought"}]}], rationale: "LIO pole on the world's order: no event, including a bodily flutter and a thought, without a microphysical redistribution. The reply extends the same claim to gravitation. Not a favored exemption."}
  mid_basin: {value: false, certainty: 0.5, cites: [{source: S6, locator: "no such thing"}], how_known: "A is 4. The false branch that uses A at least 3 reads A only (P10). A is at 0.5, so the false value is at 0.5.", note: "He would plot faded."}
  statements:
    - text: "The answer is rather this: nothing happens in the world, not the flutter of an eyelid, not the flicker of a thought, without some redistribution of microphysical states. It is usually hopeless and pointless to determine just what microphysical states lapsed and what ones supervened in the event, but some reshuffling at that level there had to be; physics can settle for no less."
      cites: [{source: S3, locator: "microphysical states"}]
      date: "1978-11-23"
      context: "Otherworldly, his review of Nelson Goodman, Ways of Worldmaking, in The New York Review of Books. He is answering why physical theory gets a deference Goodman's other versions do not."
      axes: [B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "Read on the New York Review page. The print issue was not in hand."
    - text: "It is true, as Professor Seidel sympathetically suggests, that I meant redistribution of the elementary states to include the mere carrying along of microstates, without any necessary rearrangement of their internal relations."
      cites: [{source: S2, locator: "along for the ride"}]
      date: "1979-01-25"
      context: "His reply in The New York Review to Asher Seidel, who had asked whether particles merely carried along still count as a redistribution."
      axes: [B_cause]
      kind: "published letter"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "The reply is printed under his name on the New York Review page. The quotation marks in the page around redistribution of the elementary states are his reference to his own earlier words. They are not reprinted here."
    - text: "What my own philosophy can say about God is that there is no such thing, at any rate in any ordinary sense of the word; and there is no answering for extraordinary senses. I am not a religious man."
      cites: [{source: S6, locator: "no such thing"}]
      date: "1988"
      context: "Cogito interview, collected in Key Philosophers in Conversation (1999). The question was whether philosophy can usefully say anything about God, and whether he is a religious man."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read in a web PDF of the 1999 collection. The Cogito issue was not opened. The interview year is 1988, after the span used."
  changes_over_life: []
  coder_notes: "Coder's call: B 4 under P40, not 3, because the sentence says there had to be a redistribution and does not name an exception. Coder's call: A 4 at 0.5 from the 1988 interview. The interview is after the span, so 0.5. The age-nine passage is childhood. What I Believe was not opened. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Akron and the family names in Gibson are the setting. No further label was read."}
  religious_heritage_by_birth: {value: "Congregational", certainty: 0.5, cites: [{source: S4, locator: "Congregational Church"}], how_known: "Gibson, quoting the autobiography, on the mother's later office and the Sunday school. Not the adult code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Sunday school is mentioned in the quotation. A catechism text is not."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1960-1985", certainty: 0.5, cites: [{source: S1, locator: "1960"}, {source: S1, locator: "1985"}], how_known: "See working_years. The start might be earlier."}
  age_at_first_lasting_contribution: {value: 52, certainty: 0.5, cites: [{source: S1, locator: "1908"}, {source: S1, locator: "1960"}], how_known: "1960 minus 1908, no month adjustment (P30). The birth day is known and is not used. The year might be earlier."}
  first_evidence_of_lio_type_views: {value: "1978: Otherworldly (age 70)", certainty: 0.5, cites: [{source: S3, locator: "1978"}], how_known: "The essay is the earliest text read that scores an axis at 4. Word and Object was not opened. Earlier works not read."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1978 sits inside 1960-1985.", certainty: 0.5, cites: [{source: S3, locator: "1978"}, {source: S1, locator: "1985"}], how_known: "The dates as used. If an earlier book moves the start, 1978 is still inside a longer span."}
  worldview_during_major_work: {value: "The 1978 essay and the 1979 reply are inside the span used. They are the physicalism scored on B and E. The 1988 denial of God is after the span and is capped at 0.5.", certainty: 0.5, cites: [{source: S3, locator: "1978"}, {source: S6, locator: "1988"}], how_known: "The New York Review texts and the later interview."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work is logic and the regiment of scientific theory, definition toward consequence.", certainty: 0.7, cites: [{source: S1, locator: "logic"}], how_known: "The article body. Lane B only. The books were not opened."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "Oberlin"}], how_known: "Mathematics and logic at Oberlin, then Harvard. Not a childhood Euclid in the pages read."}
  circle_present: {value: "no", rationale: "He does not identify a God with nature in the essay. He calls the physical world the world.", certainty: 0.7, cites: [{source: S3, locator: "the physical world as the world"}], how_known: "The essay. Lane B only."}
  reading: "Lane B, as belief, not a finding. Exceptionless physical coverage, with no stated God, is not the mid-basin shape. The fear hypothesis is not applied."
  notes: "The age-nine doubt is in the childhood note, not in the scores."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "1988 interview: he says he is not a religious man, and that there is no such thing as God in any ordinary sense. The interview is after the span used for the scores."
    cites: [{source: S6, locator: "not a religious man"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his adult years."
  practice_gap:
    gap: aligned
    evidence: "The interview states that he is not a religious man. No contrary document was read."
    cites: [{source: S6, locator: "not a religious man"}]

institutions:
  - {value: "Oberlin College", role: "student, mathematics and logic", kind: university, years: "1926-1930", certainty: 0.7, cites: [{source: S1, locator: "Oberlin"}], how_known: "The article body."}
  - {value: "Harvard University", role: "Ph.D. 1932, faculty from 1936, full professor from 1948, retired 1978", kind: university, years: "1932-1978", certainty: 0.7, cites: [{source: S1, locator: "Harvard"}], how_known: "The article body."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 405"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Word and Object is the earliest book the Britannica article dates. Earlier work is described and not dated. The first-lasting year might be earlier."
    - "The age-nine passage is Gibson quoting The Time of My Life, page 14. The book was not opened. It is not used for A."
    - "What I Believe (1984) was not opened. The 1988 interview is the denial used, at 0.5 because it is after the span."
    - "The Cogito interview was read in a web PDF of the 1999 collection. The journal issue was not opened."
    - "The Britannica Top Questions boxes were not used."
  open_questions:
    - "What I Believe (1984), if it denies God inside the span. That could raise A from 0.5."
    - "A sentence inside 1960-1985 that denies God. That could raise A to 0.7."
    - "The year of the earliest logic book, if it is a lasting work before 1960."
    - "The Time of My Life, page 14, in the book, if Gibson's quotation has dropped a word."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Brian Duignan"
    citation: "Duignan, Brian. 'Willard Van Orman Quine.' Encyclopaedia Britannica. Article body, not the Top Questions box. https://www.britannica.com/biography/Willard-Van-Orman-Quine"
    url: "https://www.britannica.com/biography/Willard-Van-Orman-Quine"
    accessed: 2026-12-12
    reliability_note: "Signed article body. The Top Questions boxes are marked as made by AI from Britannica articles and were not cited (P26)."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions, timing]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "W. V. Quine"
    citation: "Quine, W. V. Reply to Asher Seidel. 'Not to Worry.' The New York Review of Books, 25 January 1979. https://www.nybooks.com/articles/1979/01/25/not-to-worry/"
    url: "https://www.nybooks.com/articles/1979/01/25/not-to-worry/"
    accessed: 2026-12-12
    reliability_note: "His signed reply on the Review's page, under the letter from Seidel. Used to confirm what redistribution includes."
    source_quality: "primary / own words"
    used_for: [worldview]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "W. V. Quine"
    citation: "Quine, W. V. 'Otherworldly.' Review of Nelson Goodman, Ways of Worldmaking. The New York Review of Books, 23 November 1978. https://www.nybooks.com/articles/1978/11/23/otherworldly/"
    url: "https://www.nybooks.com/articles/1978/11/23/otherworldly/"
    accessed: 2026-12-12
    reliability_note: "His signed review on the Review's page. Used for the microphysical sentence. The print issue was not in hand."
    source_quality: "primary / own words"
    used_for: [identity, contribution, worldview, timing, lane_b]
  - id: S4
    type: secondary
    kind: "book chapter"
    author: "Roger F. Gibson Jr."
    citation: "Gibson, Roger F., Jr. 'Willard Van Orman Quine.' In The Cambridge Companion to Quine, edited by Roger F. Gibson Jr. Cambridge: Cambridge University Press, 2004. Excerpt quoting The Time of My Life, pages 12 and 14. https://assets.cambridge.org/97805216/39491/excerpt/9780521639491_excerpt.pdf"
    url: "https://assets.cambridge.org/97805216/39491/excerpt/9780521639491_excerpt.pdf"
    accessed: 2026-12-12
    reliability_note: "A scholar's chapter. The autobiography quotations are secondary until the book is opened. Used for the family and the age-nine passage. Not for an adult score."
    source_quality: "scholarly edition or monograph"
    used_for: [basics, childhood, heritage]
  - id: S5
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-12
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S6
    type: primary
    kind: other
    author: "W. V. Quine"
    year: 1988
    citation: "Quine, W. V. Interview, Cogito, 1988. Collected in Andrew Pyle, ed., Key Philosophers in Conversation: The Cogito Interviews. London: Routledge, 1999. Web PDF. https://pdf.stafforini.com/pyle-1999-key-philosophers-conversation.pdf"
    url: "https://pdf.stafforini.com/pyle-1999-key-philosophers-conversation.pdf"
    accessed: 2026-12-26
    reliability_note: "His interview answers, read in a web PDF of the 1999 collection. The Cogito issue was not opened. The interview is after the span used, so scores that rest on it stay at 0.5."
    source_quality: "unofficial web copy"
    used_for: [worldview, religion_conformity]
---

# W.V.O. Quine

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Willard Van Orman Quine was born in Akron, Ohio, on 25 June 1908, and died in Boston on 25 December 2000 [S1]. Word and Object (1960) is the earliest book the Britannica article dates [S1]. In a 1978 review he writes that nothing happens, not the flutter of an eyelid or the flicker of a thought, without a redistribution of microphysical states [S3]. In a 1988 interview he says there is no such thing as God in any ordinary sense [S6]. primary_system is ATHE at 0.5 (interview). A is 4 at 0.5 (interview). B 4 at 0.7. He would plot faded. The chart image was not redrawn.

## Life and work

Oberlin, the Harvard doctorate in 1932, the faculty from 1936, naval intelligence from 1942 to 1945, the full professorship in 1948, and retirement in 1978 are in the article body [S1]. The essay is the 1978 review [S3]. The reply is 1979 [S2].

## Contribution and impact

The dated books in the article are Word and Object (1960), The Roots of Reference (1974), and the autobiography (1985) [S1]. The coarse band of that window is 20c_late. Earlier logic is described and not dated, so 1960 might not be the first year [S1].

## Childhood and education

Gibson quotes the autobiography on Sunday school and on a doubt of heaven at about nine [S4]. That is childhood. It is not the adult score. The book was not opened.

## Adult working worldview

He says nothing happens without a redistribution of microphysical states, and that some reshuffling at that level had to be [S3]. The reply says he meant this to include particles that are only carried along, because their distances change [S2]. The essay does not mention God. The 1988 interview does: there is no such thing as God in any ordinary sense [S6]. That interview is after the span, so A is 4 at 0.5. B is the necessity in the essay. What I Believe (1984) was not opened.

## Heritage (context only)

The Sunday school and the mother's later church office are in Gibson's quotation [S4]. They do not set the code.

## Timing

The span used is 1960 to 1985, and it might start earlier [S1]. He was 52 in 1960 if that year holds. The essay is 1978, inside that span.

## Lane B notes (labeled belief model)

Logic and the regimentation of theory are the form [S1]. The essay does not identify a God with nature [S3]. Not the mid-basin shape. Belief, not a finding.

## Open questions

What I Believe, if it denies God. The year of an earlier logic book. The autobiography page, in the book.

## Research log

- 2026-12-12: Read the Britannica article body, not the Top Questions box. Read Otherworldly (23 November 1978) and the reply Not to Worry (25 January 1979) on the New York Review site. Read Gibson's Cambridge Companion excerpt, which quotes The Time of My Life, pages 12 and 14. Did not open Word and Object, What I Believe, or the autobiography.
