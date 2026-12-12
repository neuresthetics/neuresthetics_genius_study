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
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from Haworth's Britannica article and the Royal Society. God and the universe from the 2013 Backhouse Lecture (publisher PDF) and the BBC Belief transcript. primary_system CHRIST at 0.5. A 1 at 0.7 (alt 0). B 3 at 0.5 (P35/P41, alt 4). D 2 at 0.7. E 4 at 0.5. C BELOW_THRESHOLD. mid_basin BELOW_THRESHOLD. Would plot, faded, both axes cited to the lecture and the interview. Draft, not reviewed."}

identity:
  id: burnell-jocelyn-bell
  display_name: "Jocelyn Bell Burnell"
  roster:
    canonical_name: "Jocelyn Bell Burnell"
    rank: 326
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: astrophysics
    field_bucket: astronomy
  full_name: {value: "Dame Jocelyn Bell Burnell", certainty: 0.7, cites: [{source: S2, locator: "in full Dame Jocelyn Bell Burnell"}], how_known: "Britannica gives the full style and the birth name Susan Jocelyn Bell."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. No other form was given."}
  aliases:
    - {name: "Susan Jocelyn Bell", kind: "birth name", cites: [{source: S2, locator: "née Susan Jocelyn Bell"}]}

basics:
  birth:
    date: {value: "1943-07-15", certainty: 0.7, cites: [{source: S2, locator: "July 15, 1943"}, {source: S3, locator: "born in Northern Ireland in 1943"}], how_known: "Britannica gives 15 July 1943. The Royal Society news gives 1943 and says she was 24 on 28 November 1967, which matches a 1943 birth. The day is in Britannica only, so the date stays at 0.7."}
    place: {value: "Belfast, Northern Ireland", modern_name: "Belfast, United Kingdom", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S2, locator: "Belfast, Northern Ireland"}], how_known: "Britannica. The Royal Society news says Northern Ireland and does not name the city."}
  death:
    date: {value: UNKNOWN, how_known: "Living as of the Royal Society fellow page read on 2026-12-12. No death date was in the pages read."}
    place: {value: UNKNOWN, how_known: "Living as of the Royal Society fellow page read on 2026-12-12."}
  first_lasting_contribution_year: {value: 1967, certainty: 0.5, cites: [{source: S3, locator: "28 November 1967"}], how_known: "The Royal Society dates the pulsar discovery 28 November 1967. The first printed paper was not opened. Under P30 the public-statement year might be that paper. 1967 is the discovery year the Society prints. The year might be later."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S3, locator: "1967"}], how_known: "1967 is in this bucket (P2). A 1968 paper, if that is the public statement, is in the same bucket."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S2, locator: "Northern Ireland"}], how_known: "The United Kingdom is Northern Europe in regions.csv."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S2, locator: "Cambridge"}, {source: S4, locator: "Oxford"}], how_known: "Glasgow, Cambridge, and the later Oxford post are in the United Kingdom. Ireland, where the Royal Society also notes a Trinity College Dublin role, is the same region."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S2, locator: "née"}, {source: S4, locator: "She"}], how_known: "Britannica and the Royal Society."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the lecture"}, {source: S5, locator: "the interview"}], how_known: "The lecture and the BBC interview are English."}
  occupations: {value: ["astronomer", "astrophysicist"], certainty: 0.7, cites: [{source: S2, locator: "British astronomer"}, {source: S4, locator: "astrophysicist"}], how_known: "Britannica and the Royal Society."}

contribution:
  primary_domain: astronomy
  era_bucket: 20c_late
  fields: {value: ["radio astronomy", "astrophysics"], certainty: 0.7, cites: [{source: S2, locator: "1967"}, {source: S4, locator: "pulsars"}], how_known: "The dated lasting result is the 1967 pulsar discovery. Later wavelength work is described by the Royal Society without a second dated result, so the window used for the coarse band is 1967."}
  lasting_original_contributions:
    - {value: "Discovery of pulsars, the cosmic sources of the regular radio pulses she found while a Cambridge research student", year: 1967, kind: discovery, lasting: "The Royal Society calls it one of the most important astronomical discoveries of the 20th century. Pulsars are identified as rotating neutron stars.", certainty: 0.5, cites: [{source: S3, locator: "28 November 1967"}, {source: S2, locator: "1967"}], how_known: "Both sources date the finding to 1967. The Nature paper was not opened, so the public-statement year under P30 might be later."}
  evidence_of_impact:
    - {value: "The Royal Society's Royal Medal citation calls the pulsar discovery one of the most important astronomical discoveries of the 20th century", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S4, locator: "Royal Medal"}], how_known: "The fellow page."}
    - {value: "Nobel Prize in Physics, 1974, awarded to Antony Hewish, her supervisor, for the pulsar discovery. The Royal Society news says her contribution was overlooked in that award.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S3, locator: "Nobel Prize in Physics in 1974"}], how_known: "The news page. The prize went to Hewish, not to her. It is still the public mark of the discovery."}
  major_works:
    - {value: "A Quaker Astronomer Reflects: Can a Scientist also be Religious? James Backhouse Lecture", year: 2013, kind: "lecture series", certainty: 0.7, cites: [{source: S1, locator: "title page"}], how_known: "Australia Yearly Meeting, 2013. The publisher PDF was read. Not a scientific result. It is the text used for the scores."}
  honours:
    - {value: "Fellow of the Royal Society", year: 2003, certainty: 0.7, cites: [{source: S4, locator: "Elected 2003"}], how_known: "The fellow page."}
    - {value: "Michael Faraday Prize", year: 2010, certainty: 0.7, cites: [{source: S4, locator: "Michael Faraday Prize (2010)"}], how_known: "The fellow page."}
    - {value: "Royal Medal", year: 2015, certainty: 0.7, cites: [{source: S4, locator: "Royal Medal (2015)"}], how_known: "The fellow page."}
  definition_fit: {value: "clearly meets", rationale: "The pulsar discovery is a lasting original result about a new kind of star. The Royal Society treats it as a major astronomical discovery.", certainty: 0.7, cites: [{source: S4, locator: "Royal Medal"}], how_known: "The fellow page and Britannica."}

childhood:
  family_religion: {value: "Quaker", certainty: 0.7, cites: [{source: S1, locator: "p. 3, My background"}], how_known: "The lecture: brought up a Quaker in Ireland Yearly Meeting. Childhood, not the adult code by itself."}
  family_religious_practice: {value: "A Northern Irish Quaker meeting she describes as evangelical and inclined to take the Bible literally, then a liberal Quaker boarding school in the north of England from age 13.", certainty: 0.7, cites: [{source: S1, locator: "p. 3"}], how_known: "The lecture. The BBC names the school as the Mount School, York."}
  parents_and_household:
    - {value: "Her father brought library books home, including astronomy books she read as a teenager", role: father, certainty: 0.7, cites: [{source: S5, locator: "father's library books"}], how_known: "BBC Belief. His name and occupation are not in the pages read."}
  household_circumstances: {value: UNKNOWN, how_known: "The lecture and the BBC give the meeting and the school. The household is not described."}
  schooling:
    - {value: "Quaker boarding school in the north of England from age 13. The BBC names the Mount School, York.", stage: "grammar or secondary school", run_by: "religious body", ages: "13 on", certainty: 0.7, cites: [{source: S1, locator: "p. 3"}, {source: S5, locator: "Mount School in York"}], how_known: "The lecture and the BBC. Born 1943, so age 13 is 1956. The Royal Society news says she failed the 11-plus and then went to that school."}
    - {value: "University of Glasgow, bachelor's degree in physics, 1965", stage: university, years: "to 1965", certainty: 0.7, cites: [{source: S2, locator: "1965"}], how_known: "Britannica. This is after 18."}
    - {value: "University of Cambridge, doctorate in radio astronomy, 1969", stage: university, years: "to 1969", certainty: 0.7, cites: [{source: S2, locator: "1969"}], how_known: "Britannica. The pulsar work was during this research."}
  early_mathematics: {value: UNKNOWN, how_known: "Physics degrees are stated. Mathematics before 18 is not."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "As a teenager she read astronomy books from her father's library, including Fred Hoyle's Frontiers of Astronomy", age: "teenager", certainty: 0.7, cites: [{source: S5, locator: "Frontiers of Astronomy"}], how_known: "BBC Belief. Interview."}
  key_early_reading:
    - {value: "Fred Hoyle, Frontiers of Astronomy", certainty: 0.7, cites: [{source: S5, locator: "Frontiers of Astronomy"}], how_known: "BBC. She says she understood enough of it and found the unknown part stimulating."}
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "p. 3"}, {source: S5, locator: "the interview"}], how_known: "The childhood she describes is an English-language meeting and an English boarding school."}
  notable_events:
    - {value: "At 13 she left a literal-minded Northern Irish meeting for a liberal Quaker school in England", year: 1956, certainty: 0.5, cites: [{source: S1, locator: "p. 3"}], how_known: "Age 13 from the lecture. 1956 is 1943 plus 13, with no month check. The year of the move is not printed."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1967", certainty: 0.5, cites: [{source: S3, locator: "1967"}], how_known: "The only dated lasting result in the pages read. She was still writing and speaking in 2013. Later scientific results were not dated, so they are not in the span. See open questions."}
  nominal_affiliations:
    - {value: "Religious Society of Friends (Quakers). She has remained in Quakerism, including as Clerk of Britain Yearly Meeting, and Meeting for Worship is where she says she most often meets God.", certainty: 0.7, cites: [{source: S1, locator: "p. 3 and p. 39"}], how_known: "The lecture. Membership is not the code by itself. The scores use the lecture's theology."}
  self_described_science_religion_relation: {value: "She says her astronomy and her Quakerism grew up together, and that the science was not the side that bent. She does not believe God was the prime creator of the physical universe, and she says it is not logical to pray that God change the weather.", certainty: 0.7, cites: [{source: S1, locator: "p. 39"}], how_known: "The 2013 lecture. The BBC interview says the same thing about the creator and about the universe running itself."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "p. 3 and p. 39"}], how_known: "The lecture is a public Quaker lecture. CHRIST covers a Protestant branch, and the guide's list of protestant labels includes Quakers. She states a God she worships in Meeting. Certainty is 0.5 because she also says she has been speaking of God rather than of Christ, and that liberal Quakerism is not as firmly Christian as much of the British churches. Alternative: no code, if Christ, scripture, or a creed is required.", alternatives: [{value: BELOW_THRESHOLD, note: "She writes that Jesus Christ has not had much mention, because she wanted the God-role clear first. If CHRIST needs a stated Christian confession and Quaker worship is not enough, the code is below the bar.", cites: [{source: S1, locator: "p. 43, Jesus Christ has not had much mention"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second published system. The astronomy is the science, not a second worldview code."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "For: lifelong Quaker, Meeting for Worship, a loving God she says she believes in, and the lecture is a Quaker lecture. Against: she postpones Christ and denies that God created or controls the physical universe."}
    - {code: CLTHEI, reason: "Against: she says it is not logical to pray that God intervene in the weather, and she does not believe God was the prime creator."}
    - {code: DEISM, reason: "Against: she does not reject worship or a God who prompts people. She keeps Meeting for Worship. DEISM needs a rejection of revelation."}
    - {code: ATHE, reason: "Against: she says she does believe in a God."}
  lio_axes:
    A_locus: {value: 1, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "p. 39"}, {source: S1, locator: "p. 43"}, {source: S5, locator: "prime creator"}], how_known: "The lecture is the published text. The BBC interview agrees that she does not believe in a creator God and that the God she experiences acts through people. Alternative 0 if her 'external God' sentence is read without the hedge.", alternatives: [{value: 0, note: "She says she is inclined to believe in an external God, and she describes touching the hem of transcendence. If that external person is the whole locus, A is 0. The sentence is hedged ('on balance', 'inclined'), and she also says God works through people.", cites: [{source: S1, locator: "p. 43"}]}], rationale: "Leans to a transcendent person: she believes in a living, loving God, not identical with the physical universe, whom she meets in worship and who is not the initiator of that universe. The outside pole is limited because the same pages say God works through people, prompting and nudging, and she was fully in this world while aware of another."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "p. 37"}, {source: S1, locator: "p. 39"}, {source: S5, locator: "it runs itself"}], how_known: "Scored on her account of nature (P6). She is a scientist: the pulsar discovery is a result about physical systems (P30). The lecture states that the laws of physics governed the universe's evolution and that God does not intervene in the weather. It does not say the laws have no exceptions. P35 and P41: B 3 at 0.5, alternative 4, not 4. The BBC sentence 'it runs itself' is hedged ('as far as I can see') and is not used to raise the certainty.", alternatives: [{value: 4, note: "P35/P41: rejecting a creator and weather-prayer does not by itself state that nature has no exceptions.", cites: [{source: S1, locator: "p. 39"}]}], rationale: "Leans LIO: she says the laws of physics have governed the universe's evolution, she suspects the universe created itself without God's intervention, and she says it is not logical to pray that God make the weather better. She does not state that those laws have no exceptions. God working through people is inspiration, and she says God is not in control of the world, so that prompting is not scored as a second break in the physical order."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "She rejects church explanations of suffering that treat God as using hurt as a means, and she redefines hope as a present attitude rather than a happy ending. She does not state a ledger of reward, punishment, or impersonal consequence."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "p. 39"}, {source: S1, locator: "p. 42"}], how_known: "The lecture. Two domains. Alternative 3 if worship is not a domain with its own authority.", alternatives: [{value: 3, note: "If the inner life is only a feeling and science keeps the only authority, D is 3. She says she is not sure religion is only a human construct, and she keeps worship.", cites: [{source: S1, locator: "p. 43"}]}], rationale: "D 2: observation decides the physical universe. She says her scientific understanding comes through unscathed and that Quaker theology bent to fit what she learned as an astronomer. Worship is a second way of knowing. In a gathered meeting, she says, the science-and-religion questions float away. Neither side overrules the other on the other's ground."}
    E_scope: {value: 4, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "p. 37"}, {source: S1, locator: "p. 39"}], how_known: "Scored on the world's order (P7). She describes one physical universe whose evolution the laws of physics have governed, with no centre, and she denies weather made better by prayer. She does not say in so many words that the same rules cover stars, insects, and humans. Certainty stays 0.5 for that gap. Salvation and a possible Incarnation elsewhere are not scored on E.", alternatives: [{value: 3, note: "If 'works through people' is a hidden exception for humans, E is 3. She says God is not in control of the world.", cites: [{source: S1, locator: "p. 39"}]}], rationale: "LIO pole on the world's order: one evolving universe, laws governing that evolution, and no special weather for people who pray. The moral question of a Saviour for life elsewhere is not on E."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 1 at 0.7, so the transcendent side of the test is met, including the alternative A 0. B is 3 only at 0.5, under the test's 0.7 bar (P4, P19). Not scored true."}
  statements:
    - text: "I refuse to assume that and suspect the Universe created itself without the intervention of a God."
      cites: [{source: S1, locator: "p. 38"}]
      date: "2013"
      context: "James Backhouse Lecture, after she refuses to say that God started the universe in order to fill a gap in the science."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-12-12
      note: "Text extracted from the Australia Yearly Meeting PDF of the 2013 printing. Printed page 38."
    - text: "So I do believe in a God, I believe there is something more to life than physical existence – that there is an inner life. However, I have changed God's job description. I do not believe in a God who was the prime creator – the initiator of our physical universe; the physical universe seems to me to be purposeless."
      cites: [{source: S1, locator: "p. 39"}]
      date: "2013"
      context: "The lecture's section 'My theology', after she says her working picture is a loving God who is not all-powerful and not in control of the world."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-12-12
      note: "Printed page 39. The dash is the one in the PDF."
    - text: "Also if God is not in control of the world then it is not logical to pray that God intervenes and makes the weather better, or makes us pass that exam."
      cites: [{source: S1, locator: "p. 39"}]
      date: "2013"
      context: "The same section, on what follows if God did not create the universe and is not in control of it."
      axes: [B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-12-12
    - text: "On balance I am inclined to believe in an external God."
      cites: [{source: S1, locator: "p. 43"}]
      date: "2013"
      context: "After she considers the suggestion that religion is only a brain process. She says some promptings spoke to needs she did not know."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-12-12
      note: "Hedged ('on balance', 'inclined'). Not used to put A at 0."
    - text: "But as an astronomer, I do not believe in a God who was the prime creator of the universe."
      cites: [{source: S5, locator: "God the Creator"}]
      date: "2010"
      context: "BBC Belief interview with Joan Bakewell. She has just described a loving God who acts through people."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "(interview) Archived BBC transcript. The broadcast date is not on the page. The archive snapshot is 21 September 2010."
    - text: "As far as I can see, it did it itself. It didn't need a God to do it. And it runs itself as well, and here we're getting close to some of the problems of suffering, because suffering doesn't make sense if you've got a loving God and a God who's in control of the world."
      cites: [{source: S5, locator: "it did it itself"}]
      date: "2010"
      context: "The same interview, asked what follows if God is not the creator."
      axes: [B_cause]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "(interview) Hedged by 'as far as I can see'."
  changes_over_life:
    - {value: "The lecture says the Northern Irish meeting of her childhood took the Bible literally and was scared of science, and that from age 13 the liberal Quaker school fitted the direction she was already taking. The 2013 theology is the one scored.", certainty: 0.7, cites: [{source: S1, locator: "p. 3"}], how_known: "The lecture. The childhood meeting is not the adult code."}
  coder_notes: "Coder's call: CHRIST at 0.5, not CLTHEI, because she denies weather-prayer and a creator God. Coder's call: A 1 rather than 0, because 'external' is hedged and God working through people is in the same lecture. Coder's call: B 3 at 0.5 under P35 and P41. The span is only 1967 because later results were not dated. The 2013 lecture is used for the scores under P31: no sourced reversal between the discovery and the lecture was found. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Belfast and the Quaker meeting are stated. No further ethnic label."}
  religious_heritage_by_birth: {value: "Quaker", certainty: 0.7, cites: [{source: S1, locator: "birthright member"}], how_known: "The lecture: a birthright member of the Society of Friends. Not the adult code by itself."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated. Quaker practice often has none. That absence was not checked in a source."}
  childhood_catechism: {value: UNKNOWN, how_known: "She describes a literal use of the Bible in the childhood meeting. A catechism text is not named."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1967", certainty: 0.5, cites: [{source: S3, locator: "1967"}], how_known: "See working_years. She is living. The period is the one dated discovery."}
  age_at_first_lasting_contribution: {value: 24, certainty: 0.5, cites: [{source: S3, locator: "aged just 24"}, {source: S2, locator: "1943"}], how_known: "1967 minus 1943 (P30). The Royal Society news also says she was 24. If the public paper is 1968, the age is 25."}
  first_evidence_of_lio_type_views: {value: "2013: the Backhouse Lecture (age 70)", certainty: 0.5, cites: [{source: S1, locator: "2013"}], how_known: "The lecture is the earliest dated statement read that scores at 3 or 4. The BBC interview is earlier in the archive but undated. Earlier papers were not read for a view of this kind. The year might be earlier."}
  lio_views_relative_to_major_work: {value: "after major work", rationale: "2013 is after 1967. The span has no later dated result.", certainty: 0.5, cites: [{source: S1, locator: "2013"}, {source: S3, locator: "1967"}], how_known: "The dates as used. If a later scientific result is added to the span and it passes 2013, this label moves."}
  worldview_during_major_work: {value: "The 2013 lecture is the statement on God and the physical universe. Nothing read from 1967 states that view. P31 lets the later adult statement count, and no reversal is documented.", certainty: 0.5, cites: [{source: S1, locator: "2013"}], how_known: "The lecture. The 1967 paper was not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The pulsar work is a measured, repeating signal tied to a physical model. The lecture itself is prose.", certainty: 0.5, cites: [{source: S5, locator: "regular beat"}], how_known: "BBC account of the chart recordings. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S2, locator: "Cambridge"}], how_known: "The radio-astronomy doctorate is the setting of the discovery. Childhood geometry is not stated."}
  circle_present: {value: "no", rationale: "God, as she describes God, is not the physical universe. She says she does not believe God was its prime creator.", certainty: 0.7, cites: [{source: S1, locator: "p. 39"}], how_known: "The lecture. Lane B only."}
  reading: "Lane B, as belief, not a finding. A God who is not the universe, beside a universe she will not hand to that God, is the shape the mid-basin test is for, but B is under the 0.7 bar, so the test is not met. The fear hypothesis is not applied."
  notes: "The childhood literal meeting is in the change note, not in the scores."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_protestant
    detail: "Lifelong Quaker. The 2013 lecture says she believes in God, meets God in Meeting for Worship, and does not believe God was the prime creator of the physical universe."
    cites: [{source: S1, locator: "p. 39"}]
  conformity_pressure:
    level: unknown
    evidence: "The lecture and the BBC interview do not document a legal sanction for religious dissent in Britain in these years."
  practice_gap:
    gap: aligned
    evidence: "The lecture states the Quaker practice and the God it describes. No adult text in the pages read drops the Meeting."
    cites: [{source: S1, locator: "p. 39"}]

institutions:
  - {value: "University of Cambridge", role: "research student in radio astronomy", kind: university, years: "to 1969", certainty: 0.7, cites: [{source: S2, locator: "Cambridge"}], how_known: "Britannica. The pulsar work was in this period."}
  - {value: "University of Oxford", role: "visiting academic and professorial fellowship, Mansfield College", kind: university, certainty: 0.7, cites: [{source: S4, locator: "Mansfield College"}], how_known: "Royal Society fellow page. Years are not given there."}
collaborators:
  - {value: "Antony Hewish", relation: "mentor or employer", certainty: 0.7, cites: [{source: S2, locator: "Antony Hewish"}], how_known: "Britannica: her adviser on the pulsar search. Not a roster id in this file."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S6, locator: "roster.csv rank 326"}], how_known: "The study roster."}
  controversies:
    - {value: "The 1974 Nobel Prize in Physics for pulsars went to Antony Hewish. The Royal Society news says her contribution was overlooked.", certainty: 0.7, cites: [{source: S3, locator: "1974"}], how_known: "The news page. The prize decision is not re-argued here."}
  data_quality_flags:
    - "Birth day is Britannica. The Royal Society news confirms 1943 and age 24 in November 1967, not the day."
    - "The Nature paper of the discovery was not opened. 1967 is the discovery date, and the public print may be later."
    - "The lecture says she does not know whether God chooses not to use power or is unable. The BBC interview says God chooses not to intervene. The scores use the shared denial of weather-prayer, not the choice."
    - "The BBC broadcast date is not on the archived page."
  open_questions:
    - "The first printed pulsar paper, if its year is not 1967. That would move the age if the year is 1968 or later."
    - "A sentence that the laws have no exceptions would move B from 3 at 0.5."
    - "A dated later result, if one is added, could move the span and the 'after major work' label."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Jocelyn Bell Burnell"
    citation: "Bell Burnell, Jocelyn. A Quaker Astronomer Reflects: Can a Scientist also be Religious? The James Backhouse Lecture, 2013. Australia Yearly Meeting of the Religious Society of Friends. ISBN 978-0-646-59239-8. Publisher PDF: https://www.quakersaustralia.info/sites/aym-members/files/pages/files/2013%20Lecture.pdf"
    url: "https://www.quakersaustralia.info/sites/aym-members/files/pages/files/2013%20Lecture.pdf"
    accessed: 2026-12-12
    reliability_note: "The Yearly Meeting's PDF of the 2013 printing. Text extracted from that file. Printed page numbers are the ones cited."
    source_quality: "primary / own words"
    used_for: [childhood, worldview, heritage, religion_conformity, timing, lane_b]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Roger W. Haworth"
    citation: "Haworth, Roger W. 'Jocelyn Bell Burnell.' Encyclopaedia Britannica. https://www.britannica.com/biography/Jocelyn-Bell-Burnell Read as the scholars' article text at https://kids.britannica.com/scholars/article/Jocelyn-Bell-Burnell/471851"
    url: "https://kids.britannica.com/scholars/article/Jocelyn-Bell-Burnell/471851"
    accessed: 2026-12-12
    reliability_note: "A signed Britannica article. Used for the life, the degrees, and the 1967 discovery. Not for the theology."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S3
    type: secondary
    kind: "institutional page"
    author: "The Royal Society"
    citation: "The Royal Society. 'Dame Jocelyn Bell Burnell: portrait of trailblazing astrophysicist unveiled by the Royal Society.' 28 November 2020. https://royalsociety.org/news/2020/11/dame-jocelyn-bell-burnell-portrait-unveiled/"
    url: "https://royalsociety.org/news/2020/11/dame-jocelyn-bell-burnell-portrait-unveiled/"
    accessed: 2026-12-12
    reliability_note: "The Society's news page. Used for the discovery date, her age that day, the 11-plus, and the Nobel note."
    source_quality: other
    used_for: [basics, contribution, childhood, timing]
  - id: S4
    type: secondary
    kind: "institutional page"
    author: "The Royal Society"
    citation: "The Royal Society. 'Dame Jocelyn Bell Burnell CH FRS.' Fellow page. https://royalsociety.org/people/jocelyn-bell-burnell-11066/"
    url: "https://royalsociety.org/people/jocelyn-bell-burnell-11066/"
    accessed: 2026-12-12
    reliability_note: "The fellow page. Used for posts, prizes, and the Royal Medal line. It describes her as holding current posts."
    source_quality: other
    used_for: [basics, contribution, institutions]
  - id: S5
    type: primary
    kind: other
    author: "Jocelyn Bell Burnell; Joan Bakewell"
    citation: "BBC. Belief. Interview with Jocelyn Bell Burnell, Joan Bakewell. Archived 21 September 2010. https://web.archive.org/web/20100921033337/http://www.bbc.co.uk/religion/programmes/belief/scripts/jocelyn_bell_burnell.html"
    url: "https://web.archive.org/web/20100921033337/http://www.bbc.co.uk/religion/programmes/belief/scripts/jocelyn_bell_burnell.html"
    accessed: 2026-12-12
    reliability_note: "The BBC's own script page, via the Internet Archive. The broadcast date is not on the page. Interview (P8). Used beside the lecture, not above it."
    source_quality: "primary / own words"
    used_for: [childhood, worldview]
  - id: S6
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

# Jocelyn Bell Burnell

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Jocelyn Bell Burnell was born in Belfast on 15 July 1943 [S2]. The Royal Society dates her pulsar discovery to 28 November 1967, when she was 24 [S3]. In the 2013 Backhouse Lecture she says she believes in a God and does not believe that God was the prime creator of the physical universe, and that it is not logical to pray for better weather [S1]. primary_system CHRIST at 0.5. A 1 at 0.7 (alternative 0). B 3 at 0.5 (alternative 4). mid_basin is under the bar. She would plot, faded. The chart image was not redrawn.

## Life and work

Britannica gives Belfast, Glasgow in 1965, and the Cambridge doctorate in 1969 [S2]. The discovery was the regular radio pulses she found as a research student. Antony Hewish was her adviser. The 1974 Nobel Prize for the discovery went to him [S2, S3]. The Royal Society fellow page lists the 2003 election, the Faraday Prize, the Royal Medal, and an Oxford post [S4].

## Contribution and impact

The lasting result dated in the pages read is the 1967 discovery [S3]. The coarse band is 20c_late. The 2013 lecture is the text used for God and nature. It is not a second scientific result [S1].

## Childhood and education

She was brought up a Quaker. The childhood meeting, she writes, took the Bible literally. At 13 she went to a Quaker boarding school in the north of England [S1]. The BBC names the Mount School, York, and her father's astronomy books [S5]. That upbringing is not the adult code.

## Adult working worldview

In the lecture she says the laws of physics governed the universe's later evolution, and she will not say that God filled the gap of how that began. She suspects the universe created itself without God's intervention [S1]. She does believe in a God, an inner life, and a God who works through people, and she does not believe that God was the prime creator of the physical universe [S1]. She is inclined, on balance, to call that God external [S1]. The BBC interview says the same denial of a creator, and that as far as she can see the universe did it itself and runs itself [S5]. That is a Quaker practice with a God who is not the physical world, and a nature she does not hand over to weather-prayer. B stays at 0.5 because she does not say the laws have no exceptions [S1].

## Heritage (context only)

She calls herself a birthright Friend [S1]. That does not set the code.

## Timing

The span used is 1967. She was 24 [S3]. The lecture is 2013, after that span. No reversal between the discovery and the lecture was found in the pages read, so the lecture is the statement used for the scores.

## Lane B notes (labeled belief model)

The God in the lecture is not the universe [S1]. The pulsar work is a measured repeating signal [S5]. Belief, not a finding.

## Open questions

The first printed paper, if its year is not 1967. A sentence that nature has no exceptions would move B. A dated later result would move the span.

## Research log

- 2026-12-12: Read the Australia Yearly Meeting PDF of the 2013 Backhouse Lecture, the archived BBC Belief transcript, Haworth's Britannica article, and the Royal Society news page and fellow page. Did not open the Nature paper, the 1989 Swarthmore Lecture Broken for Life, or a civil birth record.
---
