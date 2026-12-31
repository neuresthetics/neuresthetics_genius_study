---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 4
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-07)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-07
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "B moves from 3 at 0.5 to 2 at 0.7. The 1732 Junto paper says the Deity sometimes interferes by particular Providence and sets aside events of the course of nature. The 19 August 1784 letter to Strahan says the war's success needed the interposition of Providence. Two private documents. Alternative 3 if the later creed's providence is not that particular interference. primary_system moves from below the bar to CLTHEI at 0.7, same two documents. A stays 0 at 0.7. mid_basin becomes TODO: A is at most 1 and B is 2, so the test has no branch. That was not decided. He would plot dark and hollow. Draft, not reviewed."}
    - {date: 2026-12-08, by: "Grok Bot", summary: "Death date no longer one magazine. The Federal Gazette of 19 April 1790 says he died Saturday night, and 17 April 1790 was a Saturday. A Times obituary transcription says 17 April at Philadelphia. The Papers headnote was re-read: the fall 1749 reading is stated, so the first year stays 1749 and 1751 stays the alternative. Scores unchanged."}
    - {date: 2026-12-07, by: "Grok Bot", summary: "Stiles letter of 9 March 1790 read (unofficial web copy). Adult creed repeated: one creator, providence, worship, justice in another life. Doubts Jesus's divinity and does not mention revelation, so the youth rejection of revelation stays youth and DEISM still fails P27. A and C raised 0.5 to 0.7 (two private documents; named alternatives cap at 0.7). Franklin Papers headnote: Royal Society reading of the 29 April 1749 lightning letters in fall 1749; Cave pamphlet April 1751 named as the alternative first year. First-lasting year 1771 to 1749. Death 17 April 1790, Philadelphia, from Herschbach 1995. B stays 3 at 0.5. Still would plot, faded. Draft, not reviewed."}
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
    date: {value: "1790-04-17", certainty: 0.7, cites: [{source: S7, locator: "Federal Gazette, 19 April 1790"}, {source: S8, locator: "Times obituary"}, {source: S5, locator: "Chronology of Curiosity"}], how_known: "The Federal Gazette of Monday 19 April 1790 says he died Saturday night. 17 April 1790 was a Saturday. A Times obituary transcription says 17 April at Philadelphia. Herschbach agrees. The Times issue date is not on the MacTutor page. The newspaper's reading of his epitaph as Christian belief is not used."}
    place: {value: "Philadelphia", modern_name: "Philadelphia, Pennsylvania, United States of America", polity_then: "Pennsylvania", certainty: 0.7, cites: [{source: S8, locator: "at Philadelphia"}, {source: S5, locator: "Chronology of Curiosity"}, {source: S7, locator: "Philadelphia, 17 April 1790"}], how_known: "The Times transcription and Herschbach name Philadelphia. The Gazette is a Philadelphia paper reporting the death. The 9 March 1790 letter is dated from Philadelphia."}
  first_lasting_contribution_year: {value: 1749, certainty: 0.7, cites: [{source: S4, locator: "headnote, fall of 1749"}], how_known: "Franklin Papers: the 29 April 1749 letters on electricity and thundergusts were read in the Royal Society in the fall of 1749. That is a documented public reading of his result (P30). The Cave pamphlet of April 1751 is the first publication under his name. Gentleman's Magazine printed the pointed-conductor letter in May 1750. The 25 May 1747 letter was not read in the Society.", alternatives: [{value: 1751, note: "April 1751 Cave pamphlet. Using it would move the P2 bucket to 1750 to 1849 and the age to 45. The coarse band stays 18c.", cites: [{source: S4, locator: "headnote, April 1751"}]}]}
  era_bucket: {value: "1600 to 1749", certainty: 0.5, cites: [{source: S4, locator: "headnote, fall of 1749"}], how_known: "1749 is in this bucket. The alternative year 1751 is in the next bucket, so the derived field is 0.5.", alternatives: [{value: "1750 to 1849", note: "If the first public statement is the April 1751 pamphlet rather than the 1749 reading.", cites: [{source: S4, locator: "headnote, April 1751"}]}]}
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
    - {value: "The identity of lightning and electricity, and the proposal of pointed conductors", year: 1749, kind: discovery, lasting: "Fothergill's 1751 preface and Priestley in 1767 treat the letters as the account of lightning and electricity that Europe read. The rod follows from that account.", certainty: 0.7, cites: [{source: S4, locator: "headnote; Fothergill preface; Priestley 1767"}], how_known: "Franklin Papers headnote. Public reading fall 1749. He is a scientist for B (P30): a result about a natural system."}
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
  working_years: {value: "1749-1771", certainty: 0.5, cites: [{source: S4, locator: "fall of 1749"}, {source: S1, locator: "dateline 1771"}], how_known: "Same span as timing.major_work_period. The 1790 Stiles letter is after this span. It agrees with the creed, so it counts for the span (P31). It is not a new lasting contribution."}
  nominal_affiliations:
    - {value: "He paid an annual subscription for the only Presbyterian minister in Philadelphia, and seldom attended.", years: "Philadelphia years, as told in 1771", certainty: 0.7, cites: [{source: S1, locator: "Presbyterian minister paragraph"}], how_known: "His narrative. Membership is not the code."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages read do not tie the electrical work to the creed. The youth sentence on Revelation is about morals, and it is in the past tense."}
  primary_system: {value: CLTHEI, basis: consistent_private_letters, certainty: 0.7, cites: [{source: S9, locator: "sometimes interferes"}, {source: S10, locator: "Interposition of Providence"}], how_known: "The 1732 paper says the Deity sometimes interferes by particular Providence and sets aside events of the course of nature, and that prayer can be answered. The 1784 letter says the war needed the interposition of Providence. Two private documents. Not 1.0: neither was a published profession, and a named alternative keeps the cap at 0.7. The 1732 paper is before the 1749-1771 span, and the 1784 letter is after it. No change of this view is documented between them (P31). Alternative BELOW_THRESHOLD if the 1732 paper is only a Junto exercise and the later creed's providence is not action beyond the regular course.", alternatives: [{value: BELOW_THRESHOLD, note: "If the 1732 paper does not state the working view, and 'governs by providence' in the creed is not particular intervention, the code stays below the bar.", cites: [{source: S1, locator: "intended creed"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system. The London pamphlet is a youthful piece he later doubted."}
  candidate_codes_considered:
    - {code: CLTHEI, reason: "The 1732 paper says God sometimes sets aside the course of nature, and the 1784 letter names an interposition of Providence."}
    - {code: DEISM, reason: "Youth only: at about fifteen he doubted Revelation and called himself a thorough Deist. The 9 March 1790 letter, his last creed, does not mention revelation. It doubts Jesus's divinity and does not dogmatize. P27: declining to reject revelation is not DEISM. The 1732 paper also rejects a God who never alters the course of nature."}
    - {code: CHRIST, reason: "Presbyterian education and a paid subscription. Not the working creed: he absented himself, and the creed he prints has no Christ."}
    - {code: CLASS_THEISM, reason: "Against: no a-posteriori argument, and he keeps prayer plus reward and punishment. That is not the simple God whose prayer does not change him."}
    - {code: ATHE, reason: "Against: 'I never doubted, for instance, the existence of the Deity.' The 1784 letter says the war would have convinced him of a Deity if he had been an atheist."}
  lio_axes:
    A_locus: {value: 0, basis: consistent_private_letters, certainty: 0.7, cites: [{source: S1, locator: "intended creed"}, {source: S6, locator: "9 March 1790, the creed"}], how_known: "Two private documents, the autobiography and the Stiles letter, state a creator of the universe. Both were read as web copies, so not 1.0. Named alternative 1 caps the certainty at 0.7. The letter is after the 1749-1771 span and agrees with the creed, so it counts for the span (P31).", alternatives: [{value: 1, note: "Providence can be read as presence in events. Both texts still say he made or created the world.", cites: [{source: S1, locator: "creed"}, {source: S6, locator: "governs it by his Providence"}]}], rationale: "Interventionist pole: one God who made all things, and in 1790 'Creator of the Universe.' The world is what he made, not what he is."}
    B_cause: {value: 2, basis: consistent_private_letters, certainty: 0.7, cites: [{source: S9, locator: "sets aside the Events"}, {source: S10, locator: "Interposition of Providence"}], how_known: "Scored on his account of nature (P6). The 1732 paper says the Deity sometimes interferes by particular Providence and sets aside events that would otherwise have been produced in the course of nature. The 1784 letter says human means were unequal to the war, and that without the interposition of Providence they must have been ruined. Two private documents, so the private ceiling is 0.7. Not 1.0. A named alternative keeps the same cap. The 1732 paper is before the span and the 1784 letter is after it. The 1771 and 1790 creeds say providence and do not withdraw the interference (P31). Alternative 3 if 'sometimes' is only a rare reserved act, and the course of nature is otherwise the account.", alternatives: [{value: 3, note: "If particular Providence is a rare exception beside an otherwise lawful course, B is 3. The 1732 paper treats that interference as the view that makes prayer reasonable, and it does not call the acts rare.", cites: [{source: S9, locator: "sometimes interferes"}]}], rationale: "Mixed: he keeps a course of nature, and he says particular Providence sometimes sets that course aside. Not B 3: the exceptions are a live part of how events go, including an answered prayer for a nation, and he does not limit them to rare past acts. Not B 4: he rejects a nature that God never alters."}
    C_ledger: {value: 0, basis: consistent_private_letters, certainty: 0.7, cites: [{source: S1, locator: "creed, last sentence"}, {source: S6, locator: "Justice in another Life"}], how_known: "Autobiography and the 1790 letter agree: a future justice for conduct in this life. Web copies, and a named alternative, so 0.7.", alternatives: [{value: 1, note: "The autobiography's 'either here or hereafter' can be read as mostly consequence in this life. The 1790 letter puts the justice in another life.", cites: [{source: S1, locator: "creed"}]}], rationale: "Interventionist pole: a personal ledger. 1790: the soul 'will be treated with Justice in another Life respecting its Conduct in this.'"}
    D_authority: {value: BELOW_THRESHOLD, how_known: "Youth: 'Revelation had indeed no weight with me, as such.' Past tense, about youth (P30). The 9 March 1790 letter was read for this point. It does not mention revelation. It doubts the divinity of Jesus and refuses to dogmatize. That is not a statement that observation outranks revelation, or the reverse. Silence in the adult texts is not D (P19)."}
    E_scope: {value: UNKNOWN, how_known: "No statement that the same natural rules hold for every kind of thing was scored (P7, P19). The 1784 letter says Providence interposed for the American cause. Whether that is an in-group exception on the world's order was not scored in this pass. The moral ledger is on C, not E. Working science is not E."}
  mid_basin: {value: TODO, how_known: "A is 0 at 0.7. B is 2 at 0.7. The true branch needs B at least 3. The false branch for A at most 1 needs B at most 1. The test has no branch for A at most 1 with B 2. That was not decided.", note: "He would plot dark and hollow. The mid_basin TODO is the no-branch case, not a score."}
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
    - text: "Here is my Creed: I believe in one God, Creator of the Universe. That He governs it by his Providence. That he ought to be worshipped. That the most acceptable Service we can render to him, is doing Good to his other Children. That the Soul of Man is immortal, and will be treated with Justice in another Life respecting its Conduct in this."
      cites: [{source: S6, locator: "Philadelphia, 9 March 1790"}]
      date: "1790-03-09"
      context: "Letter to Ezra Stiles, president of Yale, answering a question about his religion. He asks that it not be published."
      axes: [A_locus, C_ledger]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Read on sacredliberty.us, which points at a page image and a Writings edition. Another web copy disagrees on a later clause (Believers versus unbelievers). That clause is not quoted."
    - text: "I have with most of the present Dissenters in England, some Doubts as to his Divinity: tho' it is a Question I do not dogmatise upon, having never studied it"
      cites: [{source: S6, locator: "9 March 1790, on Jesus of Nazareth"}]
      date: "1790-03-09"
      context: "Same letter. Stiles had asked his opinion of Jesus."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Does not mention revelation. Not used to score D."
    - text: "We are then necessarily driven into the fourth Supposition, That the Deity sometimes interferes by his particular Providence, and sets aside the Events which would otherwise have been produc'd in the Course of Nature, or by the Free Agency of Men"
      cites: [{source: S9, locator: "fourth Supposition"}]
      date: "1732"
      context: "Draft of a paper read to the Junto, on the Providence of God in the Government of the World. He has rejected three views in which God never alters the course of nature or free agency."
      axes: [B_cause]
      kind: "unpublished manuscript"
      verified_against: "scholarly edition"
      verified_on: 2026-12-31
      note: "Founders Online text of the Papers of Benjamin Franklin, vol. 1. The draft is in his Commonplace Book. Not a published profession."
    - text: "if it had not been for the Justice of our Cause, and the consequent Interposition of Providence in which we had Faith we must have been ruined. If I had ever before been an Atheist I should now have been convinced of the Being and Government of a Deity."
      cites: [{source: S10, locator: "Interposition of Providence"}]
      date: "1784-08-19"
      context: "Letter to William Strahan, Passy, 19 August 1784. He has said he will not ascribe the American success to any superiority of courage or understanding."
      axes: [B_cause]
      kind: "private letter"
      verified_against: "scholarly edition"
      verified_on: 2026-12-31
      note: "Founders Online text of the Papers, vol. 43, from a copy. After the span. It agrees with the 1732 interference, so it counts for the span (P31)."
  changes_over_life:
    - {value: "At about fifteen he doubted Revelation and called himself a thorough Deist. By 1771 and again on 9 March 1790 he states one creator, providence, worship, and a future justice, and he does not repeat the rejection of revelation. In 1790 he adds doubts about the divinity of Jesus and refuses to dogmatize. The 1732 paper and the 1784 letter both keep a Providence that interposes.", year: "about 15, then 1732, 1771, 1784, and 1790", certainty: 0.7, cites: [{source: S1, locator: "scarce fifteen; intended creed"}, {source: S6, locator: "9 March 1790"}, {source: S9, locator: "sometimes interferes"}, {source: S10, locator: "Interposition of Providence"}], how_known: "His own words. The working code follows the adult statements (P20, P30, P31)."}
  coder_notes: "Coder's call: the 1749 Royal Society reading, not the 1751 pamphlet, is the first public statement (P30). primary_domain physics, with invention and politics as real alternatives. The Stiles letter is an unofficial web copy. The Believers/unbelievers clause was not used. B is 2 from the 1732 paper and the 1784 letter. mid_basin is TODO because A is 0 and B is 2, and that no-branch case was not decided. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "English family. He traces Franklins at Ecton and says his father came to New England.", certainty: 0.7, cites: [{source: S1, locator: "ancestry pages"}], how_known: "His family narrative. Context only."}
  religious_heritage_by_birth: {value: "Dissenting, Presbyterian", certainty: 0.7, cites: [{source: S1, locator: "religious impressions; Presbyterian"}], how_known: "His words. Not the adult code."}
  baptism_or_initiation: {value: "Baptized on the day of his birth, at the Old South Meeting House, in Griffin's footnote", certainty: 0.7, cites: [{source: S1, locator: "note 10"}], how_known: "One footnote. He does not describe the baptism himself."}
  childhood_catechism: {value: UNKNOWN, how_known: "Grammar school was aimed at the Church. No catechism text is named."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1749-1771", certainty: 0.5, cites: [{source: S4, locator: "fall of 1749"}, {source: S1, locator: "dateline 1771"}], how_known: "Public reading of the lightning letters, 1749, through the autobiography dateline, 1771. Later editions of the electrical book run to 1774 (S4). Death is 1790. Those later dates are not a new lasting work in this file. The 1751 alternative would start the span in 1751."}
  age_at_first_lasting_contribution: {value: 43, certainty: 0.5, cites: [{source: S4, locator: "fall of 1749"}, {source: S1, locator: "note 10"}], how_known: "1749 minus 1706, no month adjustment (P30). If the first year is 1751, the age is 45."}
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
    detail: "1771 and 9 March 1790: one creator, providence, worship, and future justice. In 1790 he doubts Jesus's divinity and does not mention revelation."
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
    - "Birth day is Griffin's footnote, old style, one source. Herschbach gives 17 January 1706, the new-style date of the same day. Not a dispute."
    - "Death date: the Federal Gazette (Saturday night before the 19 April 1790 issue) and a Times obituary transcription both give 17 April 1790 in Philadelphia. Herschbach agrees. The Times issue date is not printed on the MacTutor page."
    - "First public year stays 1749. The Papers headnote was re-read on 2026-12-08: the 29 April 1749 letters were read in the Royal Society in the fall of 1749. May 1750 Gentleman's Magazine did not name him. April 1751 is the pamphlet under his name. P30 counts the reading. 1751 stays the alternative, and the P2 bucket still depends on it."
    - "The Stiles letter is an unofficial web copy. A later clause reads Believers there and unbelievers elsewhere. That clause is not quoted."
    - "The 1732 paper is a Commonplace Book draft. The 1784 letter was read in the Founders Online text of a copy."
  open_questions:
    - "Check the 9 March 1790 letter against the Franklin Papers printing."
    - "A parish or city death record would still be a closer document than the newspapers. The date itself is no longer single-source."
    - "mid_basin has no branch: A is 0 and B is 2, both at 0.7. That was not decided."
    - "E was not scored in this pass. The 1784 letter says Providence favored the American cause. Whether that is an in-group exception on the world's order was not decided."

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
  - id: S4
    type: secondary
    kind: "scholarly edition"
    author: "Leonard W. Labaree and others, editors, The Papers of Benjamin Franklin"
    citation: "The Papers of Benjamin Franklin. 'Experiments and Observations, [April 1751].' Founders Online. https://founders.archives.gov/documents/Franklin/01-04-02-0039"
    url: "https://founders.archives.gov/documents/Franklin/01-04-02-0039"
    accessed: 2026-12-07
    reliability_note: "Yale edition headnote, with Fothergill's 1751 preface printed on the page. Dates the Royal Society reading, the Gentleman's Magazine printing, and the April 1751 pamphlet."
    source_quality: "scholarly edition or monograph"
    used_for: [basics, contribution, timing, worldview]
  - id: S5
    type: secondary
    kind: other
    author: "Dudley R. Herschbach"
    citation: "Herschbach, Dudley R. 'Ben Franklin's Scientific Amusements.' Harvard Magazine, November-December 1995. Chronology of Curiosity."
    url: "https://harvardmagazine.com/sites/default/files/media/BenFranklin1995.pdf"
    accessed: 2026-12-07
    reliability_note: "A chemist writing in a university magazine. Used for the death date and place only. One source."
    source_quality: other
    used_for: [basics]
  - id: S6
    type: primary
    kind: letter
    author: "Benjamin Franklin"
    citation: "Franklin, Benjamin. Letter to Ezra Stiles, Philadelphia, 9 March 1790. Read at https://sacredliberty.us/letter-from-benjamin-franklin-to-ezra-stiles/ which displays a page image and attributes a Writings edition."
    url: "https://sacredliberty.us/letter-from-benjamin-franklin-to-ezra-stiles/"
    accessed: 2026-12-07
    reliability_note: "Unofficial web copy. He asks that it not be published. A later sentence differs across web copies (Believers versus unbelievers) and is not quoted. Not checked against the Franklin Papers printing."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing]
  - id: S7
    type: primary
    kind: other
    author: "The Federal Gazette (Philadelphia)"
    citation: "The Federal Gazette, Philadelphia, 19 April 1790. 'Died on Saturday night, in the 85th year of his age, the illustrious BENJAMIN FRANKLIN.' Transcription in National Humanities Center, America in Class, 'Commentary on the death of Benjamin Franklin, 1790.' https://americainclass.org/sources/makingrevolution/constitution/text7/deathoffranklin.pdf"
    url: "https://americainclass.org/sources/makingrevolution/constitution/text7/deathoffranklin.pdf"
    accessed: 2026-12-08
    reliability_note: "A teaching-site transcription of the newspaper, with the Center's header dating the death 17 April 1790. The paper's own words are 'Saturday night.' Monday 19 April 1790 makes that Saturday the 17th. Not a page image of the Gazette."
    source_quality: other
    used_for: [basics]
  - id: S8
    type: secondary
    kind: other
    author: "The Times, transcription at MacTutor"
    citation: "MacTutor History of Mathematics, University of St Andrews. 'Benjamin Franklin,' Times obituary: 'On April 17, at Philadelphia, aged 84 years and three months, the celebrated philosopher Doctor Franklin died.' https://mathshistory.st-andrews.ac.uk/TimesObituaries/Franklin_Benjamin/"
    url: "https://mathshistory.st-andrews.ac.uk/TimesObituaries/Franklin_Benjamin/"
    accessed: 2026-12-08
    reliability_note: "A university transcription of a Times obituary. The issue date is not on the page. Used for the date and the place only. The sentence about the Christian doctrine of the Resurrection is the paper's reading of the epitaph and is not scored."
    source_quality: "reference entry"
    used_for: [basics]
  - id: S9
    type: primary
    kind: other
    author: "Benjamin Franklin"
    citation: "Franklin, Benjamin. 'On the Providence of God in the Government of the World,' 1732. Founders Online, National Archives. Papers of Benjamin Franklin, vol. 1, pp. 264-269. https://founders.archives.gov/documents/Franklin/01-01-02-0090"
    url: "https://founders.archives.gov/documents/Franklin/01-01-02-0090"
    accessed: 2026-12-31
    reliability_note: "The Franklin Papers text of the Commonplace Book draft. A draft for the Junto, not a work he published. Private ceiling."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
  - id: S10
    type: primary
    kind: letter
    author: "Benjamin Franklin"
    citation: "Franklin, Benjamin. Letter to William Strahan, Passy, 19 August 1784. Founders Online, National Archives. Papers of Benjamin Franklin, vol. 43, pp. 26-31. https://founders.archives.gov/documents/Franklin/01-43-02-0013"
    url: "https://founders.archives.gov/documents/Franklin/01-43-02-0013"
    accessed: 2026-12-31
    reliability_note: "The Franklin Papers text, from a copy. A private letter. Used with the 1732 paper for the interference sentences."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
---

# Benjamin Franklin

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Benjamin Franklin was born in Boston in 1706 [S1] and died in Philadelphia on 17 April 1790 [S7, S8, S5]. The lightning letters were read at the Royal Society in the fall of 1749 [S4]. On 9 March 1790 he repeated a creator-and-providence creed to Ezra Stiles and did not mention revelation [S6]. A 1732 paper says Providence sometimes sets aside the course of nature [S9]. A 1784 letter says the war needed the interposition of Providence [S10]. primary_system CLTHEI at 0.7. A 0 at 0.7 (alternative 1). B 2 at 0.7 (alternative 3). C 0 at 0.7. D is below the bar. E is unknown. mid_basin is TODO: A is 0 and B is 2, so the test has no branch. He would plot, dark and hollow. The chart image was not redrawn.

## Life and work

He says he was the youngest son but two, born in Boston, New England, of Abiah Folger and a father who became a tallow-chandler [S1]. Griffin's footnote dates the birth 6 January 1706, old style, and says he was baptized that day [S1]. At eight he went to grammar school, aimed at the Church, and then to Brownell's writing school, and home at ten [S1]. The autobiography's opening letter is dated Twyford, 1771 [S1]. The Federal Gazette of 19 April 1790 says he died Saturday night, and a Times obituary says 17 April at Philadelphia [S7, S8]. Herschbach gives the same day [S5].

## Contribution and impact

The Franklin Papers date a Royal Society reading of the 29 April 1749 lightning letters to the fall of 1749, a Gentleman's Magazine printing in May 1750, and the Cave pamphlet in April 1751 [S4]. The first-lasting year used here is 1749. 1751 is the named alternative. Pine's introduction is the earlier, undated notice [S2].

## Childhood and education

His parents gave him religious impressions in the Dissenting way, and he calls the education Presbyterian [S1]. He names Locke and the Port Royal logic without an age [S1]. Arithmetic came late, from Cocker, after he had failed it at school [S1].

## Adult working worldview

At about fifteen he doubted Revelation and called himself a thorough Deist [S1]. He tells that as youth. In the same book he prints a creed: one God who made all things, who governs by providence, who should be worshipped, and who will reward virtue and punish vice either here or hereafter [S1]. He seldom attended public worship and still paid the Presbyterian minister [S1]. On 9 March 1790 he wrote Ezra Stiles the same shape of creed, creator and providence and a future justice, and he doubted the divinity of Jesus without dogmatizing [S6]. He did not mention revelation. DEISM needs a rejection of revelation, and the adult texts do not state one [S1, S6]. The 1732 paper says the Deity sometimes interferes and sets aside the course of nature [S9]. The 1784 letter says the war needed the interposition of Providence [S10]. Those two private documents score CLTHEI and B 2, both at 0.7. The electrical result is not what scores B [S4].

## Heritage (context only)

He tells an English family story and a New England childhood [S1]. The baptism is Griffin's footnote [S1]. None of that sets the code.

## Timing

The span used here is 1749–1771, age 43 [S4, S1]. If the first year is the 1751 pamphlet, the age is 45 and the fine era bucket moves. The 1732 paper is before the span. The 1784 letter and the 1790 letter are after it. No change of the Providence view is documented between them, so they count for the span [S9, S10, S6]. No statement scored at 3 or 4 counts as an LIO-type view.

## Lane B notes (labeled belief model)

The creed is a maker and a ledger, not the circle [S1]. That cuts against H1, as belief, not as a finding. The gap between the creed and his attendance is Lane A. It is not a fear verdict.

## Open questions

The Franklin Papers printing of the Stiles letter. A parish or city death record. The 1749 reading and the 1751 pamphlet are both in the Papers headnote; P30 keeps 1749.

## Research log

- 2026-12-07: Read the Gutenberg Pine text of the autobiography (eBook 20203).
- 2026-12-07: Read the Franklin Papers headnote on Experiments and Observations (Founders Online, April 1751), Herschbach's 1995 chronology for the death, and an unofficial web copy of the 9 March 1790 letter to Ezra Stiles. The Papers printing of that letter was not opened. The Believers clause was not used.
- 2026-12-08: Re-read the same Papers headnote. The fall 1749 Royal Society reading is stated. May 1750 did not name him. April 1751 is the pamphlet. First year stays 1749. Death: Federal Gazette transcription (Saturday night before 19 April 1790) and a Times obituary transcription (17 April, Philadelphia). The Times resurrection sentence was not scored.
- 2026-12-31: Read the Franklin Papers texts of the 1732 providence paper and the 19 August 1784 letter to Strahan. B moves from 3 at 0.5 to 2 at 0.7. primary_system moves to CLTHEI at 0.7. mid_basin is TODO and was not decided. He would plot dark and hollow. The chart image was not redrawn.
---
