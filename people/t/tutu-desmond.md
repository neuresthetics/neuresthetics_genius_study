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
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from the Nobel biographical note. God from the 1984 Nobel lecture. primary_system CHRIST at 0.7 (alt CLTHEI). A 0 at 0.7 (alt 1). B BELOW_THRESHOLD: the lecture endows the land and states a moral law of persons, not how physical events run. C 2 at 0.7. D 2 at 0.7. E UNKNOWN. Would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "B moved from below the bar to 3 at 0.7. The 8 March 2010 Council on Foreign Relations transcript says a suspension of the law of gravity for one falling baby would end as chaos, not a universe. He does not say the laws have no exception, so not 4. The talk is after 1984. No change of view is documented, so it counts for the span (P31). mid_basin true at 0.7. Would plot dark and hollow."}

identity:
  id: tutu-desmond
  display_name: "Desmond Tutu"
  roster:
    canonical_name: "Desmond Tutu"
    rank: 272
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: activism
    field_bucket: politics / law / military
  full_name: {value: "Desmond Tutu", certainty: 0.7, cites: [{source: S1, locator: "title"}, {source: S2, locator: "Bishop Desmond Tutu"}], how_known: "The lecture page and the biographical note. A middle name is not given."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. No other form is given."}
  aliases: []

basics:
  birth:
    date: {value: "1931", certainty: 0.7, cites: [{source: S2, locator: "born in 1931"}], how_known: "The Nobel biographical note. The day and month are not given. The lecture does not give a birth date. One source."}
    place: {value: "Klerksdorp, Transvaal", modern_name: "Klerksdorp, South Africa", certainty: 0.7, cites: [{source: S2, locator: "Klerksdorp, Transvaal"}], how_known: "The biographical note. It does not print a constitutional title for 1931. The modern country of that place is South Africa."}
  death:
    date: {value: "2021-12-26", certainty: 0.7, cites: [{source: S2, locator: "died on 26 December 2021"}], how_known: "A line added on the Nobel biographical page. One source for the day. The lecture is 1984."}
    place: {value: UNKNOWN, how_known: "The death date is on the Nobel page. The place is not."}
  first_lasting_contribution_year: {value: 1978, certainty: 0.7, cites: [{source: S2, locator: "in 1978"}], how_known: "The biographical note: in 1978 he became General Secretary of the South African Council of Churches, and it is in that setting that the note says he formulated the objective of a democratic society without racial divisions. The 1984 lecture is later."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1978"}, {source: S1, locator: "1984"}], how_known: "1978 and 1984 are in this bucket (P2)."}
  region_of_birth: {value: "Sub-Saharan Africa", certainty: 0.7, cites: [{source: S2, locator: "Transvaal"}], how_known: "South Africa is Sub-Saharan Africa in regions.csv. The note gives Klerksdorp, Transvaal."}
  region_of_work: {value: "Sub-Saharan Africa", certainty: 0.7, cites: [{source: S2, locator: "South Africa"}, {source: S1, locator: "South Africa"}], how_known: "The 1978 office and the 1984 lecture are the South African work. The note also records theological study and a London post in earlier years, before this span."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "he"}], how_known: "The biographical note uses he, and records him as a priest and a bishop. The lecture is first person and does not state a label."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the lecture"}, {source: S2, locator: "the note"}], how_known: "The lecture and the note are English. Another language of the sermons was not opened."}
  occupations: {value: ["priest", "bishop", "teacher"], certainty: 0.7, cites: [{source: S2, locator: "ordained as a priest"}], how_known: "The note: teacher, then priest in 1960, Dean of St. Mary's Cathedral in 1975, Bishop of Lesotho from 1976, General Secretary of the South African Council of Churches from 1978."}

contribution:
  primary_domain: politics_statecraft
  era_bucket: 20c_late
  fields: {value: ["public theology", "opposition to apartheid"], certainty: 0.7, cites: [{source: S2, locator: "1978"}, {source: S1, locator: "1984"}], how_known: "The dated window is 1978 through the 1984 lecture. Both years are in 20c_late. The craft of the lasting public work is the campaign, as with the politics label used for a church leader's public campaign. The sermons as a system of doctrine were not separately dated."}
  lasting_original_contributions:
    - {value: "Public leadership of the South African Council of Churches against apartheid, and the minimum demands he stated for a non-racial democracy", year: 1978, kind: work, lasting: "The biographical note records the office and the four demands. The Nobel Peace Prize of 1984 marks the campaign.", certainty: 0.7, cites: [{source: S2, locator: "in 1978"}], how_known: "The note. He is not a scientist (P30)."}
    - {value: "Nobel Peace Prize lecture, the case that apartheid contradicts the justice of the God he worships", year: 1984, kind: work, lasting: "The lecture is the public text. The note's bibliography lists earlier sermon volumes that were not opened.", certainty: 0.7, cites: [{source: S1, locator: "11 December 1984"}], how_known: "The lecture text on the Nobel site. This is the latest dated public text in the pages read."}
  evidence_of_impact:
    - {value: "Nobel Peace Prize, 1984", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1984"}, {source: S2, locator: "the prize page"}], how_known: "The lecture is published as the Nobel lecture for the 1984 peace prize, and the biographical note stands on that prize page."}
  major_works:
    - {value: "Nobel Peace Prize lecture", year: 1984, kind: other, certainty: 0.7, cites: [{source: S1, locator: "11 December 1984"}], how_known: "One lecture, read on the Nobel site. The book reprint was not compared."}
  honours:
    - {value: "Nobel Peace Prize", year: 1984, certainty: 0.7, cites: [{source: S2, locator: "1984"}], how_known: "The biographical note is the Nobel note for that prize."}
  definition_fit: {value: "clearly meets", rationale: "The public campaign against apartheid, stated as a bishop's case for a non-racial democracy, is a lasting original intervention. The Nobel Peace Prize marks it.", certainty: 0.7, cites: [{source: S2, locator: "1978"}, {source: S1, locator: "1984"}], how_known: "The note and the lecture."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The note gives his father's work as a teacher and his own later ordination. It does not state the family's church in his childhood. The adult office is not used as the childhood religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "His father was a teacher.", role: father, certainty: 0.7, cites: [{source: S2, locator: "His father was a teacher"}], how_known: "The biographical note. The name is not given. The mother is not described."}
  household_circumstances: {value: UNKNOWN, how_known: "The note gives the birthplace and the schools. It does not describe the household."}
  schooling:
    - {value: "Johannesburg Bantu High School", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S2, locator: "Johannesburg Bantu High School"}], how_known: "The note. Who ran it is not said."}
    - {value: "Pretoria Bantu Normal College, teacher training, then the University of South Africa, graduated 1954", stage: university, years: "to 1954", certainty: 0.7, cites: [{source: S2, locator: "1954"}], how_known: "The note."}
    - {value: "Theological study after three years as a high school teacher. Ordained priest in 1960. Further study in England, 1962-1966, to a Master of Theology.", stage: university, years: "to 1966", certainty: 0.7, cites: [{source: S2, locator: "1960"}], how_known: "The note. The colleges are not named."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1978-1984", certainty: 0.7, cites: [{source: S2, locator: "1978"}, {source: S1, locator: "1984"}], how_known: "From the Council office to the Nobel lecture, the latest dated public text in the pages read. He died in 2021. Later sermons were not opened."}
  nominal_affiliations:
    - {value: "Ordained priest in 1960. Dean of St. Mary's Cathedral, Johannesburg, in 1975. Bishop of Lesotho, 1976-1978. General Secretary of the South African Council of Churches from 1978.", certainty: 0.7, cites: [{source: S2, locator: "ordained as a priest"}], how_known: "The biographical note. The word Anglican is not in the note or the lecture. The offices are."}
  self_described_science_religion_relation: {value: "In the 2010 conversation he says that if God suspended the law of gravity for a baby falling from a window, the baby would float, and the result would be chaos, not a universe. He does not say God never acts. He says God gave persons a freedom that God does not cancel by intervening in each wrong choice.", certainty: 0.7, cites: [{source: S4, locator: "law of gravity"}], how_known: "(interview) The Council on Foreign Relations transcript of 8 March 2010. The tape was not heard."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "image of God"}, {source: S1, locator: "Jesus Christ"}], how_known: "The lecture is a public Christian confession: God the creator, human beings in the image of God, the Bible as the standard for peace, and humanity measured by Jesus Christ. He holds the offices in the biographical note. Not CLASS_THEISM: no argument from the world to a philosophical first cause. Alternative CLTHEI if the creator and the kingdom are read as popular intervention.", alternatives: [{value: CLTHEI, note: "A personal God who creates, calls, and will reign is the neighboring code. The lecture does not state miracles or petition in nature.", cites: [{source: S1, locator: "God calls us"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The lecture confesses the Christian God, the Bible, and Jesus Christ, and the offices are priest and bishop."}
    - {code: CLTHEI, reason: "A personal creator who calls people to work with him. Miracles in nature are not stated, so this stays the alternative."}
    - {code: CLASS_THEISM, reason: "Against: the route is scripture and worship, not an a-posteriori proof."}
    - {code: DEISM, reason: "Against: he does not reject revelation. He quotes the Bible and Revelation as the vision that will be fulfilled (P27)."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "image of God"}, {source: S1, locator: "sitteth upon the throne"}], how_known: "The lecture is his public text, so the basis ceiling is 1.0. A named alternative keeps it at 0.7. He adopts the Revelation picture of God on the throne as the vision that will be fulfilled, and he says human beings are created in the image of God.", alternatives: [{value: 1, note: "If the throne sentence is only the biblical quotation and his own sentences are a creator without a stated place outside the world, A is 1. He says the vision will be fulfilled.", cites: [{source: S1, locator: "Rev. 6:9ff"}]}], rationale: "Interventionist pole: a personal God, creator, in whose image persons are made, whom he worships, and whom the adopted vision seats upon the throne. Not an immanent identity with the world."}
    B_cause: {value: 3, basis: recorded_interview, certainty: 0.7, cites: [{source: S4, locator: "law of gravity"}], how_known: "(interview) Scored on the account of nature (P6). He is not a scientist (P30). One conversation, so not 1.0. He says a suspension of the law of gravity for one falling baby would leave that baby floating, and the result would be chaos, not a universe. He does not say the laws have no exception. Alternative 4 if the chaos sentence is read as a ban on every exception. Alternative 2 if the resurrection, which he has named elsewhere as putting the issue beyond doubt, is a live break in the ordinary course. That other interview was not used as the score.", alternatives: [{value: 4, note: "If 'not being a universe' means the laws cannot be suspended at all, B is 4. He does not say that. He says what would follow if God did suspend them.", cites: [{source: S4, locator: "chaos"}]}, {value: 2, note: "If a stated resurrection is a recurring exception beside the laws, B is 2. The 2010 talk does not name the resurrection.", cites: [{source: S4, locator: "law of gravity"}]}], rationale: "Leans LIO on nature. Ordinary falling is under a law of gravity, and suspending that law for one case would unmake the universe into chaos. He does not state that there is no exception, so not 4. He does not treat miracle as how ordinary events go, so not 2."}
    C_ledger: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "moral universe"}, {source: S1, locator: "law of our being"}], how_known: "The lecture. Alternative 1 if the recoil on the oppressor is God's punishment of persons. Alternative 3 if it is only impersonal consequence and the God-clauses are worship rather than the ledger.", alternatives: [{value: 1, note: "He says it is the universe of the God we worship, and that oppressors are hoisted with their own petard. If that petard is God's punishment, C is 1.", cites: [{source: S1, locator: "petard"}]}], rationale: "Mixed: a moral universe under the God he worships, and consequences he states as recoil and as self-destruction when the law of our being is broken. The racial justice in the lecture is this ledger, not E (P7). Not C 0, and not C 4."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "The Bible knows"}, {source: S1, locator: "apartheid"}], how_known: "The Bible is his standard for what peace is. The observed facts of apartheid are the case he applies it to. Alternative 1 if the Bible outranks those facts.", alternatives: [{value: 1, note: "If 'the Bible knows nothing about peace without justice' means revelation defines the question and the facts cannot correct it, D is 1.", cites: [{source: S1, locator: "The Bible knows"}]}], rationale: "D 2: scripture has the say on what peace and justice are, and the public facts are the case he argues. He does not say the facts may overrule the Bible, and he does not say the Bible may overrule a fact of nature. The two domains in the lecture are the moral standard and the political facts."}
    E_scope: {value: UNKNOWN, how_known: "Scored on the world's order (P7). The lecture's exclusions are political and moral: land, education, the law of persons. Those go to C. No sentence says that physical events differ for an in-group."}
  mid_basin: {value: true, certainty: 0.7, cites: [{source: S1, locator: "image of God"}, {source: S4, locator: "law of gravity"}], how_known: "A is 0 at 0.7, and the alternative 1 is also at most 1. B is 3 at 0.7, and the alternative 4 is also at least 3. The alternative 2 would miss the true branch. The value and the named alternatives that stay on the scored side meet the test (P4, P30).", note: "He would plot dark and hollow. B rests on one transcript."}
  statements:
    - text: "When will we learn that human beings are of infinite value because they have been created in the image of God, and that it is a blasphemy to treat them as if they were less than this and to do so ultimately recoils on those who do this?"
      cites: [{source: S1, locator: "image of God"}]
      date: "1984-12-11"
      context: "Nobel Peace Prize lecture, Oslo, on apartheid and on the value of persons."
      axes: [A_locus, C_ledger]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "Read on the Nobel lecture page. The book reprint named in the page's footnote was not compared."
    - text: "God created us for fellowship. God created us so that we should form the human family, existing together because we were made for one another. We are not made for an exclusive self-sufficiency but for interdependence, and we break the law of our being at our peril."
      cites: [{source: S1, locator: "law of our being"}]
      date: "1984-12-11"
      context: "The same lecture, on the arms race and on persons made for one another."
      axes: [A_locus, C_ledger]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "The law in this sentence is the moral interdependence of persons. It is not used for B."
    - text: "I come from a beautiful land, richly endowed by God with wonderful natural resources, wide expanses, rolling mountains, singing birds, bright shining stars out of blue skies, with radiant sunshine, golden sunshine."
      cites: [{source: S1, locator: "endowed by God"}]
      date: "1984-12-11"
      context: "The opening of the land paragraph in the same lecture."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "God as the giver of the land's goods. Not a statement of the ordinary course of nature. The 2010 talk is the B score."
    - text: "Well, let’s suspend the laws of gravity [...] baby hurtling down to the ground and possibly smashing her head and dying. God says, yes, okay, and the baby doesn’t go down because the law of gravity has been suspended for that baby. Now, that’s lovely for the baby and her family. But what about the rest of us, I mean, because the baby will start floating in the air. But it would end up not being a universe, it would end up being a chaos."
      cites: [{source: S4, locator: "law of gravity"}]
      date: "2010-03-08"
      context: "A Conversation with Desmond Tutu, Council on Foreign Relations, 8 March 2010. He is answering why God does not intervene in suffering. The transcript marks one phrase as inaudible. That phrase is not quoted."
      axes: [B_cause]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "(interview) The Council's transcript. The recording was not heard. The cut is the inaudible mark."
  changes_over_life: []
  coder_notes: "Coder's call: CHRIST, not CLTHEI, because the lecture does not state miracles in nature. Coder's call: A 0 with 1 as the alternative, because he adopts the throne vision. Coder's call: B 3 at 0.7 from the 2010 gravity sentences, not 4, because he does not say there is no exception. The talk is after the listed span. No change of view is documented, so it counts (P31). Coder's call: the racial exclusions go to C, not E. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The lecture describes black South Africans under apartheid, and the biographical note calls him the first black dean of the cathedral and the first black General Secretary. A heritage label beyond that public description is not stated. Context only, and not a code."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The adult ordination is stated. The childhood church is not."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Ordination in 1960 is stated. A baptism is not."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1978-1984", certainty: 0.7, cites: [{source: S2, locator: "1978"}, {source: S1, locator: "1984"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 47, certainty: 0.7, cites: [{source: S2, locator: "1931"}, {source: S2, locator: "1978"}], how_known: "1978 minus 1931, no month adjustment (P30). The birth day is unknown."}
  first_evidence_of_lio_type_views: {value: "2010: the Council on Foreign Relations conversation (age 79)", certainty: 0.5, cites: [{source: S4, locator: "2010"}], how_known: "B is 3. The lecture of 1984 was checked and did not score B. Earlier sermons were not opened. Earlier works not read."}
  lio_views_relative_to_major_work: {value: "after major work", rationale: "The listed span ends in 1984. The gravity sentences are 2010.", certainty: 0.7, cites: [{source: S4, locator: "2010"}, {source: S1, locator: "1984"}], how_known: "The two dates. Later books were not added to the span."}
  worldview_during_major_work: {value: "The 1984 lecture is inside the span and is the Christian confession. The 2010 talk is after that span. No change of view is documented between them, so the talk counts for the span (P31).", certainty: 0.7, cites: [{source: S1, locator: "1984"}, {source: S4, locator: "2010"}], how_known: "The sermon volumes listed in the note were not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The public work is a moral and political argument, not a definition-to-consequence account of nature.", certainty: 0.7, cites: [{source: S1, locator: "the lecture"}], how_known: "The lecture. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S2, locator: "theology"}], how_known: "Theological study is recorded. A geometric training is not."}
  circle_present: {value: "no", rationale: "The God of the lecture creates persons in his image and is worshipped. He is not identified with the world.", certainty: 0.7, cites: [{source: S1, locator: "image of God"}], how_known: "The lecture. Lane B only."}
  reading: "Lane B, as belief, not a finding. A transcendent God, and a nature whose laws he will not have suspended for one case, is the mid-basin shape. The fear hypothesis is not applied."
  notes: "The apartheid facts are in the lecture. They are not a score on E."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_other
    detail: "The lecture confesses the Christian God, the Bible, and Jesus Christ. The biographical note records ordination, a deanery, and a bishopric. The denomination's name is not in those pages."
    cites: [{source: S1, locator: "Jesus Christ"}, {source: S2, locator: "Bishop of Lesotho"}]
  conformity_pressure:
    level: unknown
    evidence: "The lecture documents state violence and the pass laws under apartheid. It does not document a legal sanction for religious dissent as such. The note says the Boer churches left the Council over its stand against apartheid. That is a church split, not a sentence against him."
  practice_gap:
    gap: aligned
    evidence: "The 1984 lecture and the offices in the biographical note match a public Christian ministry. No text in the pages read rejects a core Christian claim."
    cites: [{source: S1, locator: "image of God"}]

institutions:
  - {value: "University of South Africa", role: "student, graduated 1954", kind: university, years: "to 1954", certainty: 0.7, cites: [{source: S2, locator: "1954"}], how_known: "The biographical note."}
  - {value: "St. Mary's Cathedral, Johannesburg", role: "Dean, from 1975", kind: "religious body", years: "from 1975", certainty: 0.7, cites: [{source: S2, locator: "1975"}], how_known: "The note. It calls him the first black dean."}
  - {value: "South African Council of Churches", role: "General Secretary", kind: "religious body", years: "from 1978", certainty: 0.7, cites: [{source: S2, locator: "1978"}], how_known: "The note."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 272"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The biographical note is third person. It is not his autobiography, despite the Nobel page's generic line that some texts in the series are autobiographies."
    - "The word Anglican is not in the lecture or the note. The affiliation label stays christian_other."
    - "Birth is the year only. Death is one added line, and the place is missing."
    - "Hope and Suffering and Crying in the Wilderness, listed in the note, were not opened."
    - "The 2010 transcript marks one phrase in the gravity paragraph as inaudible. That phrase was not quoted. The recording was not heard."
    - "A 2009 interview in which he speaks of the resurrection was seen only in a magazine page's paraphrase and was not used as a score."
  open_questions:
    - "Open a sermon or a book page that names the resurrection beside the laws of nature. That could move B from 3 toward 2."
    - "A page that names the denomination. That would move stated_affiliation from christian_other."
    - "The place of death."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Desmond Tutu"
    citation: "Tutu, Desmond. Nobel Lecture, 11 December 1984. Nobel Prize outreach. https://www.nobelprize.org/prizes/peace/1984/tutu/lecture/"
    url: "https://www.nobelprize.org/prizes/peace/1984/tutu/lecture/"
    accessed: 2026-12-12
    reliability_note: "The Nobel site's text of the lecture. The page's footnote says it is reprinted in The Rainbow People of God. That book was not compared."
    source_quality: "primary / own words"
    used_for: [basics, contribution, worldview, timing, religion_conformity]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Nobel Foundation"
    citation: "Desmond Tutu. Biographical. From Nobel Lectures, Peace 1981-1990, edited by Irwin Abrams. Singapore: World Scientific, 1997. https://www.nobelprize.org/prizes/peace/1984/tutu/biographical/"
    url: "https://www.nobelprize.org/prizes/peace/1984/tutu/biographical/"
    accessed: 2026-12-12
    reliability_note: "A third-person biographical note for the prize volume, not his autobiography. The line 'Desmond Tutu died on 26 December 2021' is an addition on the page. Used for the life and the offices. Not for the lecture's sentences, which are his."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions, religion_conformity]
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
    author: "Desmond Tutu"
    year: 2010
    citation: "Tutu, Desmond. A Conversation with Desmond Tutu. Council on Foreign Relations, 8 March 2010. Transcript. https://www.cfr.org/event/conversation-desmond-tutu"
    url: "https://www.cfr.org/event/conversation-desmond-tutu"
    accessed: 2026-12-26
    reliability_note: "The Council's transcript of his remarks. One phrase in the gravity paragraph is marked inaudible and was not quoted. The recording was not heard."
    source_quality: "primary / own words"
    used_for: [worldview, timing]
---

# Desmond Tutu

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Desmond Tutu was born in Klerksdorp, Transvaal, in 1931, and died on 26 December 2021 [S2]. From 1978 he was General Secretary of the South African Council of Churches, and in 1984 he gave the Nobel Peace Prize lecture [S2, S1]. The lecture says human beings are created in the image of God, and that God endowed the land [S1]. primary_system CHRIST at 0.7. A 0 at 0.7 (alternative 1). In a 2010 conversation he says suspending the law of gravity for one falling baby would end as chaos, not a universe [S4]. B 3 at 0.7 (interview). mid_basin true at 0.7. He would plot dark and hollow. The chart image was not redrawn.

## Life and work

The note gives the schools, the 1954 degree, ordination in 1960, the deanery in 1975, Lesotho, and the Council [S2]. The lecture is the text that was read [S1].

## Contribution and impact

The dated public work used here runs from the 1978 office to the 1984 lecture [S2, S1]. The coarse band is 20c_late. The sermon books listed in the note were not opened [S2].

## Childhood and education

His father was a teacher [S2]. The childhood church is not stated. The adult offices are not used as that childhood.

## Adult working worldview

He says persons are of infinite value because they are created in the image of God, and that to treat them as less recoils on the one who does it [S1]. He says God created us for fellowship, and that we break the law of our being at our peril [S1]. He says the land is richly endowed by God [S1]. He adopts the vision of God on the throne as what will be fulfilled [S1]. The law of our being is a moral claim about persons. The endowment is the land's goods as God's gift. In 2010 he says that if God suspended the law of gravity for a falling baby, the baby would float, and the result would be chaos, not a universe [S4]. He does not say the laws have no exception. B is 3.

## Heritage (context only)

The note records the public description used in the offices. It does not state a childhood church [S2].

## Timing

The span used is 1978 to 1984. He was 47 in 1978 [S2]. The lecture is inside the span. The 2010 talk is after it, and no change of view is documented, so it counts [S4]. B is 3.

## Lane B notes (labeled belief model)

The lecture is a moral argument, not a geometric account of nature [S1]. The God he states is not the world [S1]. The 2010 talk is the account of the laws [S4]. Belief, not a finding.

## Open questions

A page that sets the resurrection beside the laws of nature. The denomination's name. The place of death.

## Research log

- 2026-12-12: Read the Nobel lecture of 11 December 1984 and the Nobel biographical note. Did not open Crying in the Wilderness, Hope and Suffering, or The Rainbow People of God.
- 2026-12-26: Read the Council on Foreign Relations transcript of 8 March 2010. The gravity sentences score B at 3. A 2009 magazine interview on the resurrection was not used. Made for Goodness was not opened.
