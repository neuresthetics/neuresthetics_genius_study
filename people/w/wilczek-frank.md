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
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from his Nobel autobiography and the 2004 press release. God from Fundamentals (2021), preface, read in a Penguin PDF, and from the 19 May 2022 Los Angeles Times interview. primary_system PANENT at 0.7 (alt PANT). A 3 at 0.7 (alt 4). B 4 at 0.7 from the interview (alt 3). D 4 at 0.7. E 4 at 0.7. C UNKNOWN. mid_basin false at 0.7. Would plot, dark and hollow, because B is the interview alone. Draft, not reviewed."}

identity:
  id: wilczek-frank
  display_name: "Frank Wilczek"
  roster:
    canonical_name: "Frank Wilczek"
    rank: 297
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: physics
    field_bucket: physics
  full_name: {value: "Frank Wilczek", certainty: 1.0, cites: [{source: S1, locator: "title"}, {source: S2, locator: "Frank Wilczek"}], how_known: "His Nobel autobiography and the prize press release."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. No other form was given."}
  aliases: []

basics:
  birth:
    date: {value: "1951", certainty: 1.0, cites: [{source: S1, locator: "I was born in 1951"}], how_known: "His own Nobel autobiography. The day and month are not in that text or in the press release. The press release also says 1951."}
    place: {value: "Glen Oaks, Queens, New York City", modern_name: "Queens, New York City, United States of America", polity_then: "United States of America", certainty: 1.0, cites: [{source: S1, locator: "Glen Oaks"}], how_known: "The autobiography: Glen Oaks, in the northeast corner of Queens, barely within New York City. The press release says Queens, New York."}
  death:
    date: {value: UNKNOWN, how_known: "Living as of the 19 May 2022 Los Angeles Times interview, given from Concord, Massachusetts. No death date was in the pages read."}
    place: {value: UNKNOWN, how_known: "Living as of that interview."}
  first_lasting_contribution_year: {value: 1973, certainty: 0.7, cites: [{source: S2, locator: "expressed in 1973"}], how_known: "The Nobel press release: asymptotic freedom was expressed in 1973 and led to QCD. His autobiography describes the discovery and does not print the year."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1973"}], how_known: "1973 is in this bucket (P2). The 1978 axion year is in it too."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "New York City"}], how_known: "The United States is North America in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Princeton"}, {source: S2, locator: "MIT"}], how_known: "Chicago, Princeton, and MIT are the places named for the work. The press release lists him at MIT in 2004."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S4, locator: "he"}], how_known: "The Los Angeles Times. The autobiography does not use a label."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the autobiography"}, {source: S3, locator: "the preface"}], how_known: "The autobiography, the preface, and the interview are English."}
  occupations: {value: ["theoretical physicist", "professor"], certainty: 0.7, cites: [{source: S2, locator: "Professor at MIT"}, {source: S1, locator: "theoretical physics"}], how_known: "The press release and the autobiography."}

contribution:
  primary_domain: physics
  era_bucket: 20c_late
  fields: {value: ["theoretical physics", "quantum chromodynamics"], certainty: 0.7, cites: [{source: S2, locator: "1973"}], how_known: "The dated window used for the coarse band is 1973 through the 1978 axion prediction. Both years are in 20c_late. Time crystals are mentioned later without a year, so they are not in the window."}
  lasting_original_contributions:
    - {value: "Asymptotic freedom in the theory of the strong interaction, the result that led to quantum chromodynamics", year: 1973, kind: theory, lasting: "The Nobel press release calls it the basis of QCD and a part of the Standard Model. The prize was shared with David Gross and H. David Politzer.", certainty: 0.7, cites: [{source: S2, locator: "1973"}], how_known: "The press release. The papers were not opened. He is a scientist: this is a theory of a physical force (P30)."}
    - {value: "Prediction of the axion", year: 1978, kind: theory, lasting: "The Los Angeles Times says the particle is still undetected and is a leading idea for dark matter.", certainty: 0.7, cites: [{source: S4, locator: "1978"}], how_known: "The 2022 interview article. The paper was not opened. This is the latest dated result in the pages read."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physics, 2004, shared with David Gross and H. David Politzer, for asymptotic freedom", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "5 October 2004"}], how_known: "The press release."}
  major_works:
    - {value: "Fundamentals: Ten Keys to Reality", year: 2021, kind: book, certainty: 0.7, cites: [{source: S3, locator: "copyright 2021"}], how_known: "Penguin edition, 2022 printing of the 2021 book. The preface was read in a bookstore PDF. Not a new physical result. It is a text used for the scores."}
  honours:
    - {value: "Nobel Prize in Physics", year: 2004, certainty: 0.7, cites: [{source: S2, locator: "2004"}], how_known: "The press release."}
  definition_fit: {value: "clearly meets", rationale: "Asymptotic freedom is a lasting original theory of the strong force. The Nobel Prize marks it.", certainty: 0.7, cites: [{source: S2, locator: "2004"}], how_known: "The press release."}

childhood:
  family_religion: {value: "Roman Catholic", certainty: 1.0, cites: [{source: S1, locator: "brought up as a Roman Catholic"}], how_known: "His autobiography. Childhood, not the adult code."}
  family_religious_practice: {value: "He calls it religious training, and he says he loved the idea of a great drama and a grand plan behind existence.", certainty: 1.0, cites: [{source: S1, locator: "religious training"}], how_known: "The autobiography. The parish and the frequency are not stated."}
  parents_and_household:
    - {value: "Both parents were born on Long Island in 1926. His father worked in electronics and took night classes. The apartment had old radios, early televisions, and his father's books.", role: father, certainty: 1.0, cites: [{source: S1, locator: "My parents"}], how_known: "The autobiography. The parents' names are not given."}
    - {value: "Grandparents on his father's side came from Poland, and on his mother's side from near Naples. The grandfathers were a blacksmith and a mason.", certainty: 1.0, cites: [{source: S1, locator: "grandparents"}], how_known: "The autobiography."}
  household_circumstances: {value: "He grew up in Glen Oaks, Queens. He says the family put great stock in education and in technical skill, and that his parents had wanted the security of that skill after the Depression.", certainty: 1.0, cites: [{source: S1, locator: "Glen Oaks"}], how_known: "The autobiography."}
  schooling:
    - {value: "Public schools in Queens, including Martin van Buren High School, with advanced classes", stage: "grammar or secondary school", run_by: "state or municipal", certainty: 1.0, cites: [{source: S1, locator: "public schools in Queens"}], how_known: "The autobiography."}
    - {value: "University of Chicago, major in mathematics", stage: university, certainty: 0.7, cites: [{source: S1, locator: "University of Chicago"}], how_known: "The autobiography. The years are not printed. The press release gives the Princeton doctorate in 1974, not the Chicago degree."}
    - {value: "Princeton University, doctorate in physics, 1974. He entered in mathematics and moved into physics with David Gross.", stage: university, years: "to 1974", certainty: 0.7, cites: [{source: S1, locator: "Princeton"}, {source: S2, locator: "1974"}], how_known: "The autobiography describes the move. The press release dates the doctorate."}
  early_mathematics: {value: "other", certainty: 1.0, cites: [{source: S1, locator: "before I went to school"}], how_known: "Before school he tried schemes with coins and found simple forms of repeated exponentiation and recursion. That is not a school course. It is more than arithmetic, and it is not Euclid."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Puzzles and exponentiation are described. Definition-to-consequence geometry before 18 is not."}
  early_science_exposure:
    - {value: "His father's electronics books, radios, and televisions, and the public talk of space flight and nuclear war", certainty: 1.0, cites: [{source: S1, locator: "old radios"}], how_known: "The autobiography. No age is given beyond childhood."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "no knowledge of English"}], how_known: "He says the grandparents arrived with no English, and he grew up in Queens public schools. English is the language of that schooling. He does not say the home language."}
  notable_events:
    - {value: "He lost faith in conventional religion under Bertrand Russell's writings and his growing scientific knowledge, after a Roman Catholic upbringing", certainty: 1.0, cites: [{source: S1, locator: "lost faith"}], how_known: "The autobiography places this before the Chicago paragraph. It is the break from the childhood church, not the 2021 wording."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1973-1978", certainty: 0.7, cites: [{source: S2, locator: "1973"}, {source: S4, locator: "1978"}], how_known: "From asymptotic freedom to the axion prediction. He is living. Time crystals are undated in the pages read and are not in the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the 2021 preface he says that in studying how the world works we are studying how God works, and thereby learning what God is. In the 2022 interview he says the physical laws do not allow exceptions, and that he is more comfortable calling himself a pantheist than an atheist or an agnostic.", certainty: 0.7, cites: [{source: S3, locator: "p. xiii"}, {source: S4, locator: "pantheist"}], how_known: "The preface, read in a Penguin PDF, and the interview. The preface is capped as a web copy."}
  primary_system: {value: PANENT, basis: recorded_interview, certainty: 0.7, cites: [{source: S4, locator: "not only the world as it is"}], how_known: "(interview) He says he is a pantheist and that Einstein's Spinoza, God identified with reality, is close to him. He then adds that God is not only the world as it is but the world as it should be, under construction, and that we play a role in making him. That excess is why the code is PANENT and not PANT. The preface identifies the study of the world with the study of God and does not add the excess. Alternative PANT if the 'should be' is still the world.", alternatives: [{value: PANT, note: "He uses the word pantheist, and the preface ties God's work to the world's working. If the world-as-it-should-be is not beyond reality, PANT is the code, provided the two-part test is met. 'The whole world is sacred' is the value mark.", cites: [{source: S4, locator: "pantheist"}, {source: S3, locator: "p. xiii"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "The Catholic upbringing is a phase he says he left. It is not a second system kept beside the later one."}
  candidate_codes_considered:
    - {code: PANENT, reason: "For: God, as he states it in the interview, includes the world as it is and also the world as it should be, and is under construction."}
    - {code: PANT, reason: "He says pantheist, and he points to Spinoza's God identified with reality. The same answer adds something beyond the world as it is. That is why PANT is the alternative, not the value."}
    - {code: ATHE, reason: "Against: asked if he is an atheist or an agnostic, he says he is more comfortable saying he is a pantheist."}
    - {code: CHRIST, reason: "The autobiography says he was brought up Roman Catholic and later lost faith in conventional religion. That is not the scored view."}
    - {code: AGNOS, reason: "Against: he does not take the agnostic label in the interview. He offers pantheist instead."}
  lio_axes:
    A_locus: {value: 3, basis: recorded_interview, certainty: 0.7, cites: [{source: S4, locator: "not only the world as it is"}, {source: S3, locator: "p. xiii"}], how_known: "(interview) The distinguishing sentence is the interview. The preface agrees that studying the world is studying how God works, so the immanent part is in both. Certainty stays at the interview ceiling. Alternative 4 if the unfinished good is still inside reality.", alternatives: [{value: 4, note: "If 'the world as it should be' is part of reality rather than beyond it, God is identical with the world and A is 4. He says God is under construction and that we play a role in making him.", cites: [{source: S4, locator: "under construction"}]}], rationale: "Leans LIO: he refuses a God with a human will set over the laws, identifies the study of the world with the study of God, and calls the whole world sacred. The pole is not complete, because God is not only the world as it is. The unrealized good, and our part in making it, is the stated limit."}
    B_cause: {value: 4, basis: recorded_interview, certainty: 0.7, cites: [{source: S4, locator: "doesn't allow for exceptions"}], how_known: "(interview) Scored on his account of nature (P6). He is a scientist (P30). This sentence is his, in the interview, and it states that the form of the laws does not allow exceptions. 'Seems' attaches to 'very tight'. Alternative 3 if that hedge covers the exception clause too. The preface poem says celestial bodies broadcast in obedience to ideal laws. That is lawfulness without the no-exception clause, so it is not cited on this value.", alternatives: [{value: 3, note: "If 'seems to be very tight' hedges the whole sentence, the no-exception claim is not firm, and B is 3.", cites: [{source: S4, locator: "very tight"}]}], rationale: "LIO pole: asked whether his God has a will, he says a human-like will is a stretch, and that the form of the physical laws seems very tight and does not allow exceptions. Humans, he says, are a remote consequence of those laws. Not B 3 unless the hedge is read onto the exception clause."}
    C_ledger: {value: UNKNOWN, how_known: "The preface and the interview do not state a ledger of reward, punishment, or impersonal moral consequence. The loss of a cosmic plan is in the autobiography as autobiography, and it is not a scored ledger."}
    D_authority: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "p. xiii"}, {source: S4, locator: "accumulation of evidence"}], how_known: "The preface, a web copy, so not 1.0. It says the book addresses religious questions by consulting physical reality rather than texts or traditions. The interview says he finds it hard to resist the methods of science. Alternative 3 if questions science does not answer are a domain of their own.", alternatives: [{value: 3, note: "He says science does not answer 'why am I here'. If that is a domain revelation still owns, D is 3. He also says not to send the scientists away.", cites: [{source: S4, locator: "Science doesn't answer"}]}], rationale: "D 4: physical reality, not texts or traditions, is what he says he consults for these questions. Religious claims about how the world works lose, in his account, when the evidence makes them incredible. He does not leave revelation a domain that outranks that evidence."}
    E_scope: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "preface poem"}, {source: S4, locator: "remote consequence"}], how_known: "Scored on the world's order (P7). The preface poem says celestial bodies obey ideal laws and that time long predates us and will outlive us. The interview says the laws do not allow exceptions and that humans are a remote consequence. A moral 'should be' is not scored on E.", alternatives: [{value: 3, note: "If our role in 'making' God is a human exception inside the physical laws, E is 3. He says the laws do not allow exceptions.", cites: [{source: S4, locator: "exceptions"}]}], rationale: "LIO pole on the world's order: ideal laws for celestial bodies, time not arranged around human cradles, and physical laws that do not allow exceptions. Humans are a remote consequence, not a favored exception."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S4, locator: "not only the world as it is"}, {source: S3, locator: "p. xiii"}], how_known: "A is 3 at 0.7, and the alternative A 4 is also at least 3. The false branch uses A only (P10).", rationale: "Not a mid-basin theist. The God he describes is not a transcendent person outside the world."}
  statements:
    - text: "I like to state it this way: In studying how the world works, we are studying how God works, and thereby learning what God is. In that spirit, we can interpret the search for knowledge as a form of worship, and our discoveries as revelations."
      cites: [{source: S3, locator: "p. xiii"}]
      date: "2021"
      context: "Preface to Fundamentals, after he says Galileo, Kepler, Newton, Faraday, and Maxwell thought they could honor God by studying God's work, and that Einstein had a similar attitude without conventional religion."
      axes: [A_locus, D_authority]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
      note: "Penguin Books PDF of the 2022 printing, preface page xiii. Line-break hyphens in the file were joined. Not the publisher's print in hand."
    - text: "Not affiliated with any specific recognized church is certainly part of it, but I'm more comfortable saying that I'm a pantheist. I believe that the whole world is sacred and we should take a reverential attitude toward it."
      cites: [{source: S4, locator: "pantheist"}]
      date: "2022-05-19"
      context: "Los Angeles Times interview. Asked whether he is an atheist or an agnostic."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "(interview) The paper says the interview was edited for length and clarity."
    - text: "That was Einstein's view and that is very much closer to my spirit. I would only add to that that I think God is not only the world as it is, but the world as it should be. So, to me, God is under construction."
      cites: [{source: S4, locator: "under construction"}]
      date: "2022-05-19"
      context: "The same interview, after he describes Newton's Christianity and Einstein's Spinoza, God identified with reality."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "(interview)"
    - text: "The form of the physical laws seems to be very tight and doesn't allow for exceptions."
      cites: [{source: S4, locator: "exceptions"}]
      date: "2022-05-19"
      context: "Asked whether his God has a will. He says a will like a human will is a stretch."
      axes: [B_cause, E_scope]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "(interview) The Times uses a curly apostrophe in doesn't. Straightened here as the same word."
  changes_over_life:
    - {value: "The autobiography says he was brought up Roman Catholic and later lost faith in conventional religion under Russell and science, and that he was still trying to regain a sense of purpose. The 2021 preface and the 2022 interview are the pantheist wording. No sourced reversal sits between that loss of conventional faith and those later sentences.", certainty: 0.7, cites: [{source: S1, locator: "lost faith"}, {source: S4, locator: "pantheist"}], how_known: "The autobiography places the loss before the Chicago years, which is before 1973. The pantheist sentences are 2021 and 2022. P31: they count for the span. The gap in wording is noted, not treated as a second phase with its own scores."}
  coder_notes: "Coder's call: PANENT rather than PANT, because the interview adds the world as it should be. Coder's call: A 3 with 4 as the alternative. Coder's call: B 4 from the no-exception sentence, not from the preface poem. The poem is not cited on B. Coder's call: the 2021-2022 sentences count for the 1973-1978 span under P31. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "He says his father's parents came from Poland and his mother's from near Naples, and that both families emigrated after the First World War.", certainty: 1.0, cites: [{source: S1, locator: "grandparents"}], how_known: "The autobiography. Context only."}
  religious_heritage_by_birth: {value: "Roman Catholic", certainty: 1.0, cites: [{source: S1, locator: "Roman Catholic"}], how_known: "The autobiography. Not the adult code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Catholic upbringing is stated. A baptism is not."}
  childhood_catechism: {value: UNKNOWN, how_known: "Religious training is stated. A catechism text is not."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1973-1978", certainty: 0.7, cites: [{source: S2, locator: "1973"}, {source: S4, locator: "1978"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 22, certainty: 0.7, cites: [{source: S1, locator: "1951"}, {source: S2, locator: "1973"}], how_known: "1973 minus 1951, no month adjustment (P30). The birth day is unknown, and the rule does not use it."}
  first_evidence_of_lio_type_views: {value: "2021: Fundamentals, preface (age 70)", certainty: 0.5, cites: [{source: S3, locator: "p. xiii"}], how_known: "The preface is the earliest dated text read that scores an axis at 3 or 4. The 2004 autobiography records the loss of conventional faith and does not state the lawful order in the words used for B. Earlier papers were not read for this. The year might be earlier."}
  lio_views_relative_to_major_work: {value: "after major work", rationale: "2021 is after 1978.", certainty: 0.7, cites: [{source: S3, locator: "2021"}, {source: S4, locator: "1978"}], how_known: "The dates as used. P31 still lets the sentences count for the span."}
  worldview_during_major_work: {value: "The scored sentences are from 2021 and 2022. The 2004 autobiography already says the conventional Catholic faith was gone before the Chicago years. No reversal is documented.", certainty: 0.7, cites: [{source: S1, locator: "lost faith"}, {source: S3, locator: "2021"}], how_known: "The autobiography and the preface."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The Nobel account of the strong force is a mathematical theory of a physical interaction, gauge symmetry and scaling.", certainty: 0.7, cites: [{source: S2, locator: "mathematical framework"}], how_known: "The press release. Lane B only. It is not a finding that the form caused the view."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "David Gross"}], how_known: "The autobiography: the physics begins with Gross at Princeton, after a mathematics major. Childhood exponentiation is not that form."}
  circle_present: {value: "partly", rationale: "He identifies the study of the world with the study of God, and he also says God is the world as it should be, not only the world as it is.", certainty: 0.7, cites: [{source: S4, locator: "not only the world as it is"}, {source: S3, locator: "p. xiii"}], how_known: "His sentences. Lane B only."}
  reading: "Lane B, as belief, not a finding. An immanent God that also exceeds the world as it is is not the mid-basin shape. The fear hypothesis is not applied."
  notes: "The Catholic childhood is in the change note, not in the scores."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "2022 interview: not affiliated with a recognized church, and more comfortable calling himself a pantheist. The whole world, he says, is sacred."
    cites: [{source: S4, locator: "pantheist"}]
  conformity_pressure:
    level: unknown
    evidence: "The autobiography and the interview do not document a sanction for leaving the Catholic Church in the United States in these years."
  practice_gap:
    gap: aligned
    evidence: "The 2021 preface and the 2022 interview state the same tie between the world and God. No adult text in the pages read returns him to the Catholic Church."
    cites: [{source: S3, locator: "p. xiii"}]

institutions:
  - {value: "University of Chicago", role: "undergraduate, mathematics", kind: university, certainty: 0.7, cites: [{source: S1, locator: "University of Chicago"}], how_known: "The autobiography. Years not printed."}
  - {value: "Princeton University", role: "graduate student, then doctorate in physics", kind: university, years: "to 1974", certainty: 0.7, cites: [{source: S1, locator: "Princeton"}, {source: S2, locator: "1974"}], how_known: "The autobiography and the press release."}
  - {value: "Massachusetts Institute of Technology", role: "professor of physics", kind: university, years: "2004", certainty: 0.7, cites: [{source: S2, locator: "MIT"}], how_known: "The press release lists him there in 2004. Later moves are not dated in the pages read."}
collaborators:
  - {value: "David Gross", roster_id: gross-david, relation: collaborator, years: "Princeton, through 1973", certainty: 0.7, cites: [{source: S1, locator: "David Gross"}, {source: S2, locator: "Gross"}], how_known: "The autobiography: he started to talk with Gross, and the career in physics began. The prize was shared for the 1973 result."}
  - {value: "H. David Politzer", roster_id: politzer-david, relation: collaborator, years: "1973", certainty: 0.7, cites: [{source: S2, locator: "Politzer"}], how_known: "The press release joins him with Gross and Wilczek for the same discovery. It does not say they wrote one paper together."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 297"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth day is not in the autobiography or the press release. Only 1951 is used."
    - "Fundamentals was read as a Penguin PDF from a bookstore site, not as the print in hand."
    - "The Los Angeles Times says the interview was edited for length and clarity."
    - "The 1973 and 1978 papers were not opened."
    - "The preface poem on ideal laws was not used to score B. The no-exception sentence is the interview."
  open_questions:
    - "A print of Fundamentals, if the PDF has dropped or joined a word."
    - "The year of the time-crystal work, if it is a lasting result. It would extend the span."
    - "A no-exception sentence in his own published prose, if one exists, would move B off the interview alone."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Frank Wilczek"
    citation: "Wilczek, Frank. Biographical. In Les Prix Nobel / The Nobel Prizes 2004, edited by Tore Frängsmyr. Stockholm: Nobel Foundation, 2005. https://www.nobelprize.org/prizes/physics/2004/wilczek/biographical/"
    url: "https://www.nobelprize.org/prizes/physics/2004/wilczek/biographical/"
    accessed: 2026-12-12
    reliability_note: "His autobiographical sketch for the Nobel Foundation, written at the time of the prize. Used for the life and the loss of conventional faith. Not for the 2021 pantheist sentences."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, worldview, heritage, institutions, collaborators, timing]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "The Royal Swedish Academy of Sciences"
    citation: "The Royal Swedish Academy of Sciences. Press release, 5 October 2004. The Nobel Prize in Physics 2004, to David J. Gross, H. David Politzer, and Frank Wilczek. https://www.nobelprize.org/prizes/physics/2004/press-release/"
    url: "https://www.nobelprize.org/prizes/physics/2004/press-release/"
    accessed: 2026-12-12
    reliability_note: "The Academy's press release. Used for the 1973 date, the content of the prize, the doctorate, and the MIT post. Not a substitute for the papers."
    source_quality: other
    used_for: [basics, contribution, institutions, collaborators]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Frank Wilczek"
    citation: "Wilczek, Frank. Fundamentals: Ten Keys to Reality. New York: Penguin Press, 2021. Read as the Penguin Books PDF of the 2022 British printing, preface. https://static.fnac-static.com/multimedia/PT/pdf/9780141985770.pdf"
    url: "https://static.fnac-static.com/multimedia/PT/pdf/9780141985770.pdf"
    accessed: 2026-12-12
    reliability_note: "A bookstore PDF of the Penguin edition, not the print in hand. The preface sentences used were read there. Capped as a web copy."
    source_quality: "unofficial web copy"
    used_for: [worldview, religion_conformity, timing, lane_b]
  - id: S4
    type: primary
    kind: other
    author: "Deborah Netburn"
    citation: "Netburn, Deborah. 'Q&A: Talking God, science and religion with theoretical physicist Frank Wilczek.' Los Angeles Times, 19 May 2022. https://www.latimes.com/science/story/2022-05-19/q-a-peeking-under-the-hood-of-reality-with-theoretical-physicist-frank-wilczek"
    url: "https://www.latimes.com/science/story/2022-05-19/q-a-peeking-under-the-hood-of-reality-with-theoretical-physicist-frank-wilczek"
    accessed: 2026-12-12
    reliability_note: "The newspaper's own text of an interview it says was edited for length and clarity. A correction on the page is about Uppsala, not about the quotations used. Interview (P8)."
    source_quality: "newspaper interview"
    used_for: [basics, contribution, worldview, religion_conformity]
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
---

# Frank Wilczek

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Frank Wilczek was born in Queens, New York City, in 1951 [S1]. The Nobel Prize in Physics for 2004 marked asymptotic freedom, the 1973 result he shared with David Gross and H. David Politzer [S2]. In Fundamentals (2021) he writes that studying how the world works is studying how God works [S3]. In a 2022 interview he calls himself a pantheist and says the physical laws do not allow exceptions [S4]. primary_system PANENT at 0.7. A 3 at 0.7 (alternative 4). B 4 at 0.7. mid_basin false. He would plot, dark and hollow. The chart image was not redrawn.

## Life and work

His Nobel autobiography gives Glen Oaks, the Catholic upbringing, Queens public schools, Chicago, and Princeton with David Gross [S1]. The press release gives the 1974 doctorate and the MIT professorship as of 2004 [S2]. The 2022 interview was given from Concord, Massachusetts [S4].

## Contribution and impact

The first dated result is asymptotic freedom, 1973 [S2]. The Los Angeles Times dates the axion prediction to 1978 [S4]. The coarse band for that window is 20c_late. Fundamentals is the 2021 book used for the sentences on God. It is not listed as a new physical result [S3].

## Childhood and education

He was brought up Roman Catholic and later lost that conventional faith [S1]. Before school he played with large numbers. The public schools were in Queens [S1]. That childhood is not the adult code.

## Adult working worldview

The preface says the book takes up questions that religious fundamentalism also takes up, and answers them from physical reality rather than from texts or traditions. Studying the world, he writes, is studying how God works and learning what God is [S3]. In the interview he says he is a pantheist, that the whole world is sacred, and that God is not only the world as it is but the world as it should be, under construction [S4]. Asked about a divine will, he says the form of the physical laws does not allow exceptions [S4]. That is an immanent God with an unfinished side, and a nature he says has no exceptions. B rests on the interview alone.

## Heritage (context only)

The Catholic upbringing and the grandparents' origins are his own account [S1]. They do not set the code.

## Timing

The span used is 1973 to 1978. He was 22 in 1973 [S1, S2]. The preface is 2021, after the span. The autobiography already places the loss of conventional faith before Chicago, and no reversal after that loss was found, so the later sentences are the ones scored.

## Lane B notes (labeled belief model)

The study of the world is, in his sentence, the study of God, and he also says God exceeds the world as it is [S3, S4]. Not the mid-basin shape. Belief, not a finding.

## Open questions

A print of the preface. The year of the time-crystal work. A no-exception sentence in a book of his own would move B off the interview.

## Research log

- 2026-12-12: Read the Nobel autobiographical sketch, the 2004 physics press release, the Penguin PDF of the Fundamentals preface, and the Los Angeles Times interview of 19 May 2022. Did not open the 1973 papers, the 1978 axion paper, or a print copy of Fundamentals.
---
