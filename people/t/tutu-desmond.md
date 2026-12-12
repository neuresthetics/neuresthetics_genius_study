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
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from the Nobel biographical note. God from the 1984 Nobel lecture. primary_system CHRIST at 0.7 (alt CLTHEI). A 0 at 0.7 (alt 1). B BELOW_THRESHOLD: the lecture endows the land and states a moral law of persons, not how physical events run. C 2 at 0.7. D 2 at 0.7. E UNKNOWN. Would not plot. Draft, not reviewed."}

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
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The lecture states a creator God, a moral universe, and the Bible's standard for peace. It does not state how physical science stands to that God."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "image of God"}, {source: S1, locator: "Jesus Christ"}], how_known: "The lecture is a public Christian confession: God the creator, human beings in the image of God, the Bible as the standard for peace, and humanity measured by Jesus Christ. He holds the offices in the biographical note. Not CLASS_THEISM: no argument from the world to a philosophical first cause. Alternative CLTHEI if the creator and the kingdom are read as popular intervention.", alternatives: [{value: CLTHEI, note: "A personal God who creates, calls, and will reign is the neighboring code. The lecture does not state miracles or petition in nature.", cites: [{source: S1, locator: "God calls us"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The lecture confesses the Christian God, the Bible, and Jesus Christ, and the offices are priest and bishop."}
    - {code: CLTHEI, reason: "A personal creator who calls people to work with him. Miracles in nature are not stated, so this stays the alternative."}
    - {code: CLASS_THEISM, reason: "Against: the route is scripture and worship, not an a-posteriori proof."}
    - {code: DEISM, reason: "Against: he does not reject revelation. He quotes the Bible and Revelation as the vision that will be fulfilled (P27)."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "image of God"}, {source: S1, locator: "sitteth upon the throne"}], how_known: "The lecture is his public text, so the basis ceiling is 1.0. A named alternative keeps it at 0.7. He adopts the Revelation picture of God on the throne as the vision that will be fulfilled, and he says human beings are created in the image of God.", alternatives: [{value: 1, note: "If the throne sentence is only the biblical quotation and his own sentences are a creator without a stated place outside the world, A is 1. He says the vision will be fulfilled.", cites: [{source: S1, locator: "Rev. 6:9ff"}]}], rationale: "Interventionist pole: a personal God, creator, in whose image persons are made, whom he worships, and whom the adopted vision seats upon the throne. Not an immanent identity with the world."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). 'Richly endowed by God with wonderful natural resources' gives the land's goods as God's gift. 'The law of our being' is the moral claim that persons are made for one another, which is not a law of physical events. Neither states whether the ordinary course of nature has exemptions. Not scored.", note: "The endowment sentence and the law-of-our-being sentence were the passages checked."}
    C_ledger: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "moral universe"}, {source: S1, locator: "law of our being"}], how_known: "The lecture. Alternative 1 if the recoil on the oppressor is God's punishment of persons. Alternative 3 if it is only impersonal consequence and the God-clauses are worship rather than the ledger.", alternatives: [{value: 1, note: "He says it is the universe of the God we worship, and that oppressors are hoisted with their own petard. If that petard is God's punishment, C is 1.", cites: [{source: S1, locator: "petard"}]}], rationale: "Mixed: a moral universe under the God he worships, and consequences he states as recoil and as self-destruction when the law of our being is broken. The racial justice in the lecture is this ledger, not E (P7). Not C 0, and not C 4."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "The Bible knows"}, {source: S1, locator: "apartheid"}], how_known: "The Bible is his standard for what peace is. The observed facts of apartheid are the case he applies it to. Alternative 1 if the Bible outranks those facts.", alternatives: [{value: 1, note: "If 'the Bible knows nothing about peace without justice' means revelation defines the question and the facts cannot correct it, D is 1.", cites: [{source: S1, locator: "The Bible knows"}]}], rationale: "D 2: scripture has the say on what peace and justice are, and the public facts are the case he argues. He does not say the facts may overrule the Bible, and he does not say the Bible may overrule a fact of nature. The two domains in the lecture are the moral standard and the political facts."}
    E_scope: {value: UNKNOWN, how_known: "Scored on the world's order (P7). The lecture's exclusions are political and moral: land, education, the law of persons. Those go to C. No sentence says that physical events differ for an in-group."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 0 at 0.7, and the alternative 1 is also at most 1. B is below the bar, so it is not a scored 3 or above and not a scored 1 or below. The test has no true or false branch (P4).", note: "B is the axis under the bar."}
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
      note: "God as the giver of the land's goods. Not a statement of the ordinary course of nature. It is why B stays below the bar."
  changes_over_life: []
  coder_notes: "Coder's call: CHRIST, not CLTHEI, because the lecture does not state miracles in nature. Coder's call: A 0 with 1 as the alternative, because he adopts the throne vision. Coder's call: B below the bar. The endowment and the law of our being were checked and are not an account of physical events. Coder's call: the racial exclusions go to C, not E. P50 was lifted on 2026-12-06."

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
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4. A is 0. B is below the bar. C and D are 2."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The lecture is inside the span and does not score 3 or 4 on any axis.", certainty: 0.7, cites: [{source: S1, locator: "1984"}], how_known: "The lecture."}
  worldview_during_major_work: {value: "The 1984 lecture is inside the span. It is the Christian confession scored here. No earlier or later shift was read.", certainty: 0.7, cites: [{source: S1, locator: "1984"}], how_known: "The sermon volumes listed in the note were not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The public work is a moral and political argument, not a definition-to-consequence account of nature.", certainty: 0.7, cites: [{source: S1, locator: "the lecture"}], how_known: "The lecture. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S2, locator: "theology"}], how_known: "Theological study is recorded. A geometric training is not."}
  circle_present: {value: "no", rationale: "The God of the lecture creates persons in his image and is worshipped. He is not identified with the world.", certainty: 0.7, cites: [{source: S1, locator: "image of God"}], how_known: "The lecture. Lane B only."}
  reading: "Lane B, as belief, not a finding. A transcendent God, with nature's course unscored, is not a completed mid-basin case. The fear hypothesis is not applied."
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
  open_questions:
    - "A sermon or a page that says whether events in nature run by law or by miracle. That would move B."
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
---

# Desmond Tutu

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Desmond Tutu was born in Klerksdorp, Transvaal, in 1931, and died on 26 December 2021 [S2]. From 1978 he was General Secretary of the South African Council of Churches, and in 1984 he gave the Nobel Peace Prize lecture [S2, S1]. The lecture says human beings are created in the image of God, and that God endowed the land [S1]. primary_system CHRIST at 0.7. A 0 at 0.7 (alternative 1). B is below the bar. He would not plot. The chart image was not redrawn.

## Life and work

The note gives the schools, the 1954 degree, ordination in 1960, the deanery in 1975, Lesotho, and the Council [S2]. The lecture is the text that was read [S1].

## Contribution and impact

The dated public work used here runs from the 1978 office to the 1984 lecture [S2, S1]. The coarse band is 20c_late. The sermon books listed in the note were not opened [S2].

## Childhood and education

His father was a teacher [S2]. The childhood church is not stated. The adult offices are not used as that childhood.

## Adult working worldview

He says persons are of infinite value because they are created in the image of God, and that to treat them as less recoils on the one who does it [S1]. He says God created us for fellowship, and that we break the law of our being at our peril [S1]. He says the land is richly endowed by God [S1]. He adopts the vision of God on the throne as what will be fulfilled [S1]. The law of our being is a moral claim about persons. The endowment is the land's goods as God's gift. Neither says whether the ordinary course of nature has exemptions, so B stays below the bar.

## Heritage (context only)

The note records the public description used in the offices. It does not state a childhood church [S2].

## Timing

The span used is 1978 to 1984. He was 47 in 1978 [S2]. The lecture is inside the span. No axis is at 3 or 4.

## Lane B notes (labeled belief model)

The lecture is a moral argument, not a geometric account of nature [S1]. The God he states is not the world [S1]. Not a completed mid-basin case. Belief, not a finding.

## Open questions

A sentence on law or miracle in nature. The denomination's name. The place of death.

## Research log

- 2026-12-12: Read the Nobel lecture of 11 December 1984 and the Nobel biographical note. Did not open Crying in the Wilderness, Hope and Suffering, or The Rainbow People of God.
