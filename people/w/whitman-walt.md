---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-08)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-08
  last_updated: 2026-12-26
  change_log:
    - {date: 2026-12-08, by: "Grok Bot", summary: "Record created. Life from Britannica and the Library of Congress. Song of Myself 48 and Miracles read in Gutenberg eBook 1322. primary_system BELOW_THRESHOLD. A 3 at 0.7 (alt 4). B BELOW_THRESHOLD. E BELOW_THRESHOLD. C BELOW_THRESHOLD. D UNKNOWN. mid_basin false at 0.7. Would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "B moved from below the bar to 4 at 0.7. The 1855 preface says the vital laws inclose all that happens, and that any special miracle is inadmissible. P40, alternative below the bar. mid_basin stays false because A is 3. Would plot dark and hollow."}

identity:
  id: whitman-walt
  display_name: "Walt Whitman"
  roster:
    canonical_name: "Walt Whitman"
    rank: 406
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: poetry
    field_bucket: literature
  full_name: {value: "Walter Whitman", certainty: 0.7, cites: [{source: S2, locator: "in full Walter Whitman"}], how_known: "Britannica scholars gives the full name. The poems are signed Walt Whitman."}
  native_name: {value: UNKNOWN, how_known: "The poems are in English. No other form was in the pages read."}
  aliases:
    - {name: "Walt Whitman", kind: "pen or art name"}

basics:
  birth:
    date: {value: "1819-05-31", certainty: 0.7, cites: [{source: S2, locator: "May 31, 1819"}, {source: S3, locator: "May 31, 1819"}], how_known: "Britannica and the Library of Congress agree."}
    place: {value: "West Hills, Long Island, New York", modern_name: "West Hills, New York, United States of America", certainty: 0.7, cites: [{source: S2, locator: "West Hills"}, {source: S3, locator: "West Hills, New York"}], how_known: "Both sources."}
  death:
    date: {value: "1892-03-26", certainty: 0.7, cites: [{source: S2, locator: "March 26, 1892"}, {source: S4, locator: "March 26, 1892"}], how_known: "Britannica scholars and the National Park Service agree. The Library of Congress page read gives the birth and says he died in 1892, without the day."}
    place: {value: "Camden, New Jersey", modern_name: "Camden, New Jersey, United States of America", certainty: 0.7, cites: [{source: S2, locator: "Camden, New Jersey"}, {source: S4, locator: "Camden, NJ"}], how_known: "Britannica and the National Park Service."}
  first_lasting_contribution_year: {value: 1855, certainty: 0.7, cites: [{source: S2, locator: "1855"}, {source: S3, locator: "1855"}], how_known: "Britannica and the Library of Congress date the first Leaves of Grass to 1855. He printed it himself. No author's name was on that edition. Later editions carry the poems read here."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S2, locator: "1855"}], how_known: "1855 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "New York, U.S."}], how_known: "The United States is North America in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S3, locator: "Brooklyn"}, {source: S2, locator: "Camden"}], how_known: "Brooklyn and Camden. The book is the American work."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "the article"}], how_known: "Britannica's grammar."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the poems"}], how_known: "The text read is English."}
  occupations: {value: ["poet", "journalist"], certainty: 0.7, cites: [{source: S2, locator: "poet, journalist, and essayist"}, {source: S3, locator: "printer"}], how_known: "Britannica and the Library of Congress. He learned printing and edited a newspaper before the book."}

contribution:
  primary_domain: literature
  era_bucket: 19c
  fields: {value: ["poetry"], certainty: 0.7, cites: [{source: S2, locator: "1855"}, {source: S3, locator: "1892"}], how_known: "The dated window is the 1855 Leaves of Grass through the 1892 edition. All of those years are inside 1800-1899."}
  lasting_original_contributions:
    - {value: "Leaves of Grass, first printed in 1855 and revised through the end of his life", year: 1855, kind: work, lasting: "Britannica calls it a landmark of American literature. The Library of Congress says a ninth edition appeared in 1892.", certainty: 0.7, cites: [{source: S2, locator: "1855"}, {source: S3, locator: "ninth edition 1892"}], how_known: "The first edition had no author's name. The portrait and later editions identify him. He is not a scientist (P30). The poems are not a theory of a physical system."}
  evidence_of_impact:
    - {value: "Ralph Waldo Emerson wrote, on receiving the poems, that the book was the most extraordinary piece of wit and wisdom America had yet contributed", kind: "assessment by a later major figure", certainty: 0.5, cites: [{source: S2, locator: "Emerson"}], how_known: "Britannica quotes the start of Emerson's sentence and breaks off. The full letter was not opened. Certainty 0.5."}
  major_works:
    - {value: "Leaves of Grass", year: 1855, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1855"}, {source: S1, locator: "title"}], how_known: "First edition 1855. The text read is Gutenberg eBook 1322, which does not print a year on the title page. Song of Myself section 48 and the poem Miracles are in that file. Poets.org labels section 48 as the 1891-92 text."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Leaves of Grass is a lasting original book of poems, revised across his life, and Britannica treats it as a landmark.", certainty: 0.7, cites: [{source: S2, locator: "landmark"}], how_known: "Britannica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not in the pages read."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not described."}
  parents_and_household: []
  household_circumstances: {value: "Britannica's students article says he was the second of six children. That page was read for the count only.", certainty: 0.7, cites: [{source: S5, locator: "second of six children"}], how_known: "One students article."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S3, locator: "Brooklyn"}], how_known: "The Library of Congress says he grew up in Brooklyn and learned printing at twelve. English is inferred from that setting. The home language is not named. Certainty 0.5."}
  notable_events:
    - {value: "At age twelve he began to learn the printing trade", age: "12", certainty: 0.7, cites: [{source: S3, locator: "age twelve"}], how_known: "Library of Congress."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1855-1892", certainty: 0.7, cites: [{source: S2, locator: "1855"}, {source: S3, locator: "1892"}], how_known: "From the first Leaves of Grass to the edition the Library of Congress dates to 1892, the year of his death. The period does not run past the death year."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The poems read do not tie a science to the lines about God."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Song of Myself 48 says he hears and beholds God in every object and does not understand God. That is not the PANT circle: he does not identify God with Nature as a whole (S6). Not CHRIST: no Christ, creed, or church in the poems read. Not ATHE: he uses the name God. Not PANENT as a scored code: the poems do not say in a claim, rather than a figure, that God includes the world and also exceeds it. No code reaches 0.5."}
  secondary_system: {value: UNKNOWN, how_known: "No second system in the poems read."}
  candidate_codes_considered:
    - {code: PANT, reason: "Against: S6 requires identity of God with Nature as a whole, as a claim about what exists, plus a mark beyond feeling. 'God in every object' does not say God and Nature are the same thing. He also says he does not understand God."}
    - {code: PANENT, reason: "Lead only. God in objects, and letters signed by God's name, can be read as a God who is in the world and not exhausted by it. The poems do not state that as a claim. Not scored."}
    - {code: CHRIST, reason: "Against: the poems read do not confess Christ, a creed, or a church."}
    - {code: ATHE, reason: "Against: he beholds God in objects and is at peace about God and about death."}
  lio_axes:
    A_locus: {value: 3, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "Song of Myself 48"}], how_known: "A published poem in his name, read as a Gutenberg copy, so not 1.0. The speaker is the poet's 'I' in a book he signed. It is not marked as a character he disowns. Alternative 4 if God in every object is identity with the world.", alternatives: [{value: 4, note: "If 'in every object' and in every face is God identical with the world, A is 4. He also says he does not understand God, and he finds letters signed by God's name.", cites: [{source: S1, locator: "in every object"}]}], rationale: "LIO lean: God is in every object, in the day, and in faces, including his own. Limited exception: he does not understand God, and the letters dropped in the street are signed by God's name, which is not a sentence that God and the world are the same thing. Not A 0."}
    B_cause: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S7, locator: "vital laws inclose all"}, {source: S7, locator: "special miracle"}], how_known: "Scored on his account of nature (P6). He is not a scientist (P30). The 1855 preface says the whole theory of the supernatural departs as a dream, that the vital laws inclose all that has happened, happens, or shall happen, and that any special miracle of affairs or persons is inadmissible. P40: a stated necessity that rules out exceptions is B 4, at most 0.7, with BELOW_THRESHOLD as the alternative. The page is a Gutenberg copy, so not 1.0. The poem Miracles still calls ordinary events miracles. That poem was left below the bar. The preface is the score. Alternative 3 if 'unspeakably perfect miracles' keeps a miracle inside the laws rather than ruling exceptions out.", alternatives: [{value: BELOW_THRESHOLD, note: "P40 names this alternative. If the preface is only a poet's manifesto, and the laws are not a claim that events cannot have exceptions, B stays below the bar.", cites: [{source: S7, locator: "soul of the poet"}]}, {value: 3, note: "If calling every motion and every spear of grass a miracle keeps a miracle in the account, B is 3. He says a special miracle is inadmissible, and that the vital laws inclose all.", cites: [{source: S7, locator: "perfect miracles"}]}], rationale: "LIO pole: what happens is inclosed by the vital laws, and a special miracle is inadmissible. The word miracle is then given back to ordinary events. Not a limited exception. The poem Miracles was not the score."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "He says he is at peace about God and about death. That is not a scored ledger of reward, punishment, or impersonal consequence."}
    D_authority: {value: UNKNOWN, how_known: "The poems read do not set revelation against observation. He is not a scientist, and silence is not a score (P19)."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Scored on the world's order (P7). Miracles puts the same word on hours, space, the sea, insects, and stars. That is one word, not a statement that the same natural rules govern them. No in-group exemption is stated. Not scored."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S1, locator: "Song of Myself 48"}], how_known: "A is 3 at 0.7. The false branch uses A only (P10).", rationale: "Not a mid-basin theist. God is in the objects, not a transcendent person at A 0 or 1.", note: "B is 4 at 0.7. He would plot dark and hollow."}
  statements:
    - text: "I hear and behold God in every object, yet understand God not in the least"
      cites: [{source: S1, locator: "Song of Myself, section 48"}]
      context: "Leaves of Grass, Song of Myself 48, after he tells mankind not to be curious about God."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Gutenberg eBook 1322. The same line is in the poets.org text labeled 1891-92. The Gutenberg title page does not print a year."
    - text: "I see something of God each hour of the twenty-four, and each moment then, In the faces of men and women I see God, and in my own face in the glass"
      cites: [{source: S1, locator: "Song of Myself, section 48"}]
      context: "The next lines. Line breaks in the file are not kept."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Gutenberg eBook 1322."
    - text: "As to me I know of nothing else but miracles"
      cites: [{source: S1, locator: "Miracles"}]
      context: "The poem Miracles. The lines after it list streets, the sea, bees, stars, and the moon, and say these are miracles."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Gutenberg eBook 1322. Not used to score B. The word is spread over ordinary events."
    - text: "The whole theory of the supernatural, and all that was twined with it or educed out of it, departs as a dream. What has ever happen'd—what happens, and whatever may or shall happen, the vital laws inclose all. They are sufficient for any case and for all cases—none to be hurried or retarded—any special miracle of affairs or persons inadmissible in the vast clear scheme where every motion and every spear of grass, and the frames and spirits of men and women and all that concerns them, are unspeakably perfect miracles, all referring to all, and each distinct and in its place."
      cites: [{source: S7, locator: "vital laws inclose all"}]
      date: "1855"
      context: "Preface to the first issue of Leaves of Grass, Brooklyn. The paragraph is about the poet and the faith of knowledge. The sentences on the supernatural and the vital laws are in his own prose."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Gutenberg eBook 8813, Complete Prose Works. The heading dates the preface 1855."
  changes_over_life: []
  coder_notes: "Coder's call: the Song of Myself 'I' is his published voice, not a disowned character (P42 is for fiction and a character's words). Coder's call: no code reaches 0.5. Coder's call: B 4 at 0.7 from the 1855 preface under P40. The poem Miracles stays unused for the score. The Gutenberg file's edition year is not on the title page. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "West Hills and Brooklyn are stated. No further ethnic label."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1855-1892", certainty: 0.7, cites: [{source: S2, locator: "1855"}, {source: S3, locator: "1892"}], how_known: "See working_years. Death is 26 March 1892."}
  age_at_first_lasting_contribution: {value: 36, certainty: 0.7, cites: [{source: S2, locator: "1819; 1855"}], how_known: "1855 minus 1819, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: "1855 preface: the vital laws inclose all, and any special miracle is inadmissible.", year: 1855, certainty: 0.7, cites: [{source: S7, locator: "1855"}], how_known: "The preface heading dates the text 1855. Song of Myself 48 was still not dated inside the span."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "The 1855 preface is the start of the span.", certainty: 0.7, cites: [{source: S7, locator: "1855"}], how_known: "The preface year."}
  worldview_during_major_work: {value: "In the Leaves of Grass text read here, he beholds God in every object. In the 1855 preface he says the vital laws inclose all that happens, and that a special miracle is inadmissible.", certainty: 0.7, cites: [{source: S1, locator: "section 48"}, {source: S7, locator: "1855"}], how_known: "The poem and the preface."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The poems are free verse, not a definition-to-consequence system.", certainty: 0.7, cites: [{source: S1, locator: "Song of Myself 48"}], how_known: "The form of the text read."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "partly", rationale: "God is in every object. He does not say God and Nature are one substance.", certainty: 0.7, cites: [{source: S1, locator: "in every object"}], how_known: "His line. Lane B only. Not a PANT score."}
  reading: "Lane B, as belief, not a finding. God in the objects is not the mid-basin shape, and it is not the full circle. The fear hypothesis is not applied."
  notes: "The miracle poem was not used to score B."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "In Song of Myself 48 he says he hears and beholds God in every object, sees God in faces, and is at peace about God and about death. No church is named in the poems read."
    cites: [{source: S1, locator: "Song of Myself 48"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in Brooklyn or Camden."
  practice_gap:
    gap: aligned
    evidence: "The poems state the God-in-objects stance they describe. No contrary adult text is in the pages read."
    cites: [{source: S1, locator: "section 48"}]

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S6, locator: "roster.csv rank 406"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Gutenberg file does not print an edition year on the title page. Poets.org labels section 48 as the 1891-92 text. The 1855 printing of these lines was not opened."
    - "The first edition had no author's name. Britannica says the cover had his portrait."
    - "Emerson's sentence is broken off in the Britannica extract. The letter was not opened."
  open_questions:
    - "The 1855 text of Song of Myself, if section 48 is not in it, would move the year of the lines."
    - "A prose sentence that identifies God with Nature could move the code."
    - "Whether the 1855 preface still stands in the later printings of Complete Prose Works."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Walt Whitman"
    citation: "Whitman, Walt. Leaves of Grass. Project Gutenberg eBook 1322. https://www.gutenberg.org/files/1322/1322-h/1322-h.htm Song of Myself section 48 and the poem Miracles."
    url: "https://www.gutenberg.org/files/1322/1322-h/1322-h.htm"
    accessed: 2026-12-08
    reliability_note: "His poems. The title page of this file does not print a year. The section 48 lines match the text poets.org labels as Leaves of Grass 1891-92. Not checked against a paper copy."
    source_quality: "unofficial web copy"
    used_for: [identity, worldview, timing, lane_b, religion_conformity]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Walt Whitman.' Britannica Scholars. https://kids.britannica.com/scholars/article/Walt-Whitman/76878"
    url: "https://kids.britannica.com/scholars/article/Walt-Whitman/76878"
    accessed: 2026-12-08
    reliability_note: "Used for the full name, the dates, the 1855 first edition, and the start of Emerson's sentence."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution]
  - id: S3
    type: secondary
    kind: "institutional page"
    author: "Library of Congress"
    citation: "Library of Congress. 'Today in History - May 31.' Walt Whitman, born May 31, 1819, West Hills, New York. First Leaves of Grass 1855. Ninth edition 1892. https://www.loc.gov/item/today-in-history/may-31/"
    url: "https://www.loc.gov/item/today-in-history/may-31/"
    accessed: 2026-12-08
    reliability_note: "A library history note. Used for the birth, the printing apprenticeship, the 1855 book, and the 1892 edition. It does not give the death day."
    source_quality: other
    used_for: [basics, contribution, childhood, timing]
  - id: S4
    type: secondary
    kind: "institutional page"
    author: "National Park Service"
    citation: "National Park Service. 'Walt Whitman.' Birth May 31, 1819, West Hills. Death March 26, 1892, Camden, NJ. https://www.nps.gov/people/walt-whitman.htm"
    url: "https://www.nps.gov/people/walt-whitman.htm"
    accessed: 2026-12-08
    reliability_note: "A park service biography. Used for the death date and place beside Britannica."
    source_quality: other
    used_for: [basics]
  - id: S5
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Walt Whitman.' Britannica Students. Second of six children. https://kids.britannica.com/students/article/Walt-Whitman/277731"
    url: "https://kids.britannica.com/students/article/Walt-Whitman/277731"
    accessed: 2026-12-08
    reliability_note: "A students article. Used only for the place in the family."
    source_quality: "reference entry"
    used_for: [childhood]
  - id: S6
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster). The PANT use_when is systems/PANT.md (decision S6)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-08
    reliability_note: "The study roster, and the study's own rule for the PANT code."
    source_quality: "study roster"
    used_for: [review, worldview]
  - id: S7
    type: primary
    kind: "published work by the subject"
    author: "Walt Whitman"
    year: 1855
    citation: "Whitman, Walt. Preface, 1855, to the first issue of Leaves of Grass. Complete Prose Works. Project Gutenberg eBook 8813. 'the vital laws inclose all'; 'any special miracle of affairs or persons inadmissible.' https://www.gutenberg.org/files/8813/8813-h/8813-h.htm"
    url: "https://www.gutenberg.org/files/8813/8813-h/8813-h.htm"
    accessed: 2026-12-26
    reliability_note: "His prose, read in a Gutenberg copy. The heading dates the preface 1855. Used for B."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing]
---

# Walt Whitman

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Walt Whitman, in full Walter Whitman, was born in West Hills, New York, on 31 May 1819 and died in Camden, New Jersey, on 26 March 1892 [S2, S4]. Leaves of Grass first appeared in 1855 [S2, S3]. In Song of Myself 48 he says he hears and beholds God in every object and does not understand God [S1]. In the 1855 preface he says the vital laws inclose all that happens, and that any special miracle is inadmissible [S7]. primary_system is below the bar. A 3 at 0.7 (alternative 4). B 4 at 0.7. mid_basin is false. He would plot dark and hollow. The chart image was not redrawn.

## Life and work

Britannica and the Library of Congress give the birth and the 1855 book [S2, S3]. He learned printing at twelve and later edited a newspaper [S3]. The Library of Congress dates a ninth edition of the book to 1892 [S3]. The death day is in Britannica and the National Park Service [S2, S4].

## Contribution and impact

The lasting work is Leaves of Grass [S2]. The coarse band of 1855 through 1892 is 19c. Emerson's praise is quoted only in part by Britannica, and the letter was not opened [S2].

## Childhood and education

A students article says he was the second of six children [S5]. The household religion is not in the pages read. He began learning printing at twelve [S3].

## Adult working worldview

Song of Myself 48 puts God in every object, in the day, and in faces, and says he does not understand God [S1]. That is not the circle the PANT rule requires, and it is not a church confession, so no code is scored [S1]. The poem Miracles calls ordinary hours, space, and the sea miracles, and asks what stranger miracles there are [S1]. That poem was not the score. The 1855 preface says the vital laws inclose all, and that a special miracle is inadmissible [S7]. B is 4 at 0.7.

## Heritage (context only)

No birth religion is named in the pages read.

## Timing

The span used is 1855 to 1892. He was 36 in 1855 [S2]. The preface is dated 1855 [S7]. The Gutenberg poetry file does not date section 48.

## Lane B notes (labeled belief model)

God in the objects, not stated as one substance with Nature [S1]. Not the mid-basin shape. Belief, not a finding.

## Open questions

Whether section 48 is in the 1855 printing. A prose sentence that identifies God with Nature could move the code.

## Research log

- 2026-12-08: Read Gutenberg eBook 1322 (Song of Myself 48 and Miracles), the Britannica scholars article, the Library of Congress May 31 note, the National Park Service page, and the Britannica students note on the family. Did not open the 1855 printing or Emerson's letter. Did not score a worldview code.
- 2026-12-26: Read the 1855 preface in Gutenberg eBook 8813. The vital-laws sentence and the special-miracle sentence are in that preface. B scored 4 at 0.7 under P40.
---
