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
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from the Britannica article body. The spirit essay is Lion's Roar, 1 March 1998. primary_system CHRIST at 0.7, secondary BUDDH at 0.7. A 1 at 0.7 (alt 2). B BELOW_THRESHOLD: mystery in nature is not a law of events. Would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "B moved from below the bar to 2 at 0.7. All About Love (1999) says forces beyond human desire or will alter circumstances and guide us, and she calls those forces divine spirit. She also says sufferings do not magically end. mid_basin has no branch and was not decided. Would plot dark and hollow."}

identity:
  id: hooks-bell
  display_name: "bell hooks"
  roster:
    canonical_name: "bell hooks"
    rank: 254
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Gloria Jean Watkins", certainty: 0.7, cites: [{source: S1, locator: "Also known as"}], how_known: "The Britannica article body gives Gloria Jean Watkins and the pen name bell hooks. She preferred the lowercase spelling."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Gloria Jean Watkins", kind: "birth name"}
    - {name: "bell hooks", kind: "pen or art name"}

basics:
  birth:
    date: {value: "1952-09-25", certainty: 0.7, cites: [{source: S1, locator: "September 25, 1952"}], how_known: "The Britannica article body. One source."}
    place: {value: "Hopkinsville, Kentucky", modern_name: "Hopkinsville, Kentucky, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Hopkinsville, Kentucky"}], how_known: "The article body."}
  death:
    date: {value: "2021-12-15", certainty: 0.7, cites: [{source: S1, locator: "December 15, 2021"}], how_known: "The article body. One source. The place is Berea, Kentucky."}
    place: {value: "Berea, Kentucky", modern_name: "Berea, Kentucky, United States", certainty: 0.7, cites: [{source: S1, locator: "Berea, Kentucky"}], how_known: "The article body."}
  first_lasting_contribution_year: {value: 1981, certainty: 0.7, cites: [{source: S1, locator: "published in 1981"}], how_known: "Ain't I a Woman was published in 1981. She began writing it at 19. The book is the earliest dated lasting work in the article."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1981"}], how_known: "1981 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Kentucky, U.S."}], how_known: "The United States is North America in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Stanford"}, {source: S1, locator: "Berea"}], how_known: "The schools and posts named are in the United States."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S1, locator: "she"}], how_known: "The article body uses she."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the books"}, {source: S2, locator: "the essay"}], how_known: "The books named and the essay are English."}
  occupations: {value: ["writer", "scholar", "teacher"], certainty: 0.7, cites: [{source: S1, locator: "scholar and activist"}], how_known: "The article body. She taught at several universities and was professor in residence at Berea from 2004."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_late
  fields: {value: ["feminist theory", "cultural criticism"], certainty: 0.7, cites: [{source: S1, locator: "1981"}, {source: S1, locator: "2012"}], how_known: "The dated books run from 1981 to Writing Beyond Race in 2012. Nineteen of those years are before 2000 and thirteen are from 2000 on, so the coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Ain't I a Woman: Black Women and Feminism", year: 1981, kind: work, lasting: "The article body calls it her first full-length book and the start of the work on race, gender, and class.", certainty: 0.7, cites: [{source: S1, locator: "1981"}], how_known: "The article body. The book was not opened. She is not a scientist (P30)."}
    - {value: "Writing Beyond Race: Living Theory and Practice", year: 2012, kind: work, lasting: "Named in the article as a later book. Not opened. It is the latest year the article gives.", certainty: 0.7, cites: [{source: S1, locator: "2012"}], how_known: "The article body."}
  evidence_of_impact:
    - {value: "The bell hooks Institute was founded at Berea College in 2014", kind: "institutional or technological lineage", certainty: 0.7, cites: [{source: S1, locator: "2014"}], how_known: "The article body."}
  major_works:
    - {value: "Ain't I a Woman: Black Women and Feminism", year: 1981, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1981"}], how_known: "The article body. Not opened."}
    - {value: "When the Spirit Moves You", year: 1998, kind: other, certainty: 0.7, cites: [{source: S2, locator: "1 March 1998"}], how_known: "Lion's Roar essay. Used for the scores. Not a theory of nature."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Ain't I a Woman and the later books are a lasting original account of race, gender, and class. The article marks that body of work.", certainty: 0.7, cites: [{source: S1, locator: "1981"}], how_known: "The article body."}

childhood:
  family_religion: {value: "Christian", certainty: 0.7, cites: [{source: S2, locator: "baptized"}], how_known: "The essay: baptized as a girl in the name of the father, the son, and the holy spirit, in a church more conservative than the Pentecostal meetings she was not allowed to attend. The denomination's name is not given. Childhood, not the adult code by itself."}
  family_religious_practice: {value: "She was not allowed to attend Pentecostal tent meetings. She went once with a friend.", certainty: 0.7, cites: [{source: S2, locator: "not allowed"}], how_known: "The essay."}
  parents_and_household: []
  household_circumstances: {value: "She grew up in a segregated Southern community, in the town of the essay.", certainty: 0.7, cites: [{source: S1, locator: "segregated community"}, {source: S2, locator: "the town I grew up in"}], how_known: "The article and the essay. The household is not described further."}
  schooling:
    - {value: "Stanford University, B.A. 1973; University of Wisconsin, M.A. 1976; University of California, Santa Cruz, Ph.D. 1983", stage: university, years: "to 1983", certainty: 0.7, cites: [{source: S1, locator: "Stanford"}], how_known: "The article body. English literature."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.7, cites: [{source: S2, locator: "the essay"}], how_known: "The essay of the childhood is English. Another home language is not named."}
  notable_events:
    - {value: "As a girl she attended one Pentecostal tent meeting and came away believing more deeply in a mystical force in the universe.", certainty: 0.7, cites: [{source: S2, locator: "mystical force"}], how_known: "The essay. The meeting is childhood. The adult sentences are later in the same essay."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1981-2012", certainty: 0.7, cites: [{source: S1, locator: "1981"}, {source: S1, locator: "2012"}], how_known: "From Ain't I a Woman to Writing Beyond Race, the dated books in the article. She died in 2021."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the 1998 essay she says she walked farther from father and son and closer to holy spirit, and that everywhere in nature she could see a mystery that human reason could not account for. She also describes Buddhist mindfulness as a way of hearing that mystery.", certainty: 0.7, cites: [{source: S2, locator: "holy spirit"}, {source: S2, locator: "human reason"}], how_known: "The Lion's Roar essay, her words."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "holy spirit"}, {source: S2, locator: "Christian faith"}], how_known: "She says she was steeped in Christian faith, that she prayed, and that she drew closer to holy spirit even as she walked away from father and son. That is a Christian confession with a stated limit. Alternative: the Buddhist paragraphs are the working practice and CHRIST is only the upbringing.", alternatives: [{value: BUDDH, note: "The essay also describes Buddhist mindfulness as the practice in which daily acts show the sacredness of all life. If that practice is the working system, the code is BUDDH and the holy spirit is the background.", cites: [{source: S2, locator: "Buddhist practice"}]}]}
  secondary_system: {value: BUDDH, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "Buddhist practice"}], how_known: "The same essay describes Buddhist practice as hers: mindful awareness of daily acts, and the sacredness of all life. It is a second published strand beside the holy spirit, not a school she founded."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Holy spirit, Christian prayer, and the scriptural line about the words of her mouth. She has walked away from father and son. The spirit remains the sentence she leads with."}
    - {code: BUDDH, reason: "She describes Buddhist practice as a way she learns to hear mystery. It is the secondary system, not the only one."}
    - {code: PANT, reason: "Against: mystery in nature and a holy spirit are not an identity of God and nature. The two-part test is not met."}
    - {code: DEISM, reason: "Against: she prays and cites scripture. She does not reject revelation (P27)."}
  lio_axes:
    A_locus: {value: 1, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "holy spirit"}, {source: S2, locator: "mystical force"}], how_known: "The essay. A holy spirit she will not deny, and a mystical force in the universe that calls and touches with divine spirit. Nature shows the mystery. She does not say the spirit is the world.", alternatives: [{value: 2, note: "If the mystical force in the universe, seen everywhere in nature, is the spirit and also the world, A is 2.", cites: [{source: S2, locator: "in the universe"}]}], rationale: "Leans interventionist: a holy spirit and a divine force that can call a person, not identical with the world. Nature is where she sees the mystery. The pole is not bare, because the force is in the universe she looks at."}
    B_cause: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S4, locator: "alter circumstances"}], how_known: "Scored on the account of nature (P6). She is not a scientist (P30). All About Love says forces beyond human desire or will alter circumstances and guide us, and she calls those forces divine spirit. The same chapter says sufferings do not magically end. The book was read in an unofficial web copy, so not 1.0. Alternative 1 if altering circumstances is the ordinary course and the magic sentence is only about grief. Alternative 3 if alter means only an inner change and not a change in events.", alternatives: [{value: 1, note: "If divine spirit altering circumstances is how events ordinarily go, B is 1. She also says sufferings do not magically end.", cites: [{source: S4, locator: "do not magically end"}]}, {value: 3, note: "If alter and guide are only spiritual direction, and circumstances are not physical events, B is 3. The sentence says circumstances.", cites: [{source: S4, locator: "alter circumstances"}]}], rationale: "Mixed. Divine spirit alters circumstances and guides persons. Suffering does not vanish by magic. She does not state a law of nature, and she does not put every event under a break in law. That is B 2."}
    C_ledger: {value: UNKNOWN, how_known: "Grace, fulfillment, and sacredness of daily life are in the essay. A ledger of reward or punishment of persons is not."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "human reason"}, {source: S2, locator: "scriptural admonition"}], how_known: "She says the mystery in nature could not be accounted for by human reason, and she prays a scriptural line for her words. Reason does not retire the spirit, and the verse does not retire what she sees. Alternative 1 if scripture and spirit outrank the failure of reason.", alternatives: [{value: 1, note: "If the holy spirit and the scriptural prayer outrank observation, and reason's failure is the point, D is 1.", cites: [{source: S2, locator: "let the words of my mouth"}]}], rationale: "D 2: reason cannot account for the mystery she sees in nature, and she still uses a scriptural prayer for the work of words. Neither is said to cancel the other."}
    E_scope: {value: UNKNOWN, how_known: "Scored on the world's order (P7). The essay's sacredness of all life is a moral and spiritual claim. It does not say whether physical events have an in-group exemption. That claim, if it is a ledger, would be C."}
  mid_basin: {value: TODO, how_known: "A is 1 at 0.7 and B is 2 at 0.7. The test has no branch for A at most 1 with B at 2 (P4, P6). Not scored true or false.", note: "The alternative B 1 would meet the false branch if it were the value. It is not the value. Not decided here."}
  statements:
    - text: "On my way to becoming feminist thinker, writer, and cultural critic I walked further and further away from father and son, but my steps always drew me closer to holy spirit. Its presence could never be rejected or denied. Everywhere I turned in nature I could see and feel the mystery — the wonder of that which could not be accounted for by human reason."
      cites: [{source: S2, locator: "holy spirit"}]
      date: "1998-03-01"
      context: "Lion's Roar essay When the Spirit Moves You, after she describes baptism and a Pentecostal tent meeting."
      axes: [A_locus, B_cause, D_authority]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "Read on the Lion's Roar page. The print magazine was not in hand. The em dash is the page's."
    - text: "I came away believing more deeply than ever before in a mystical force in the universe—a force that had the power to call us, to touch us with divine spirit."
      cites: [{source: S2, locator: "mystical force"}]
      date: "1998-03-01"
      context: "The same essay, on the one Pentecostal meeting she attended as a girl. The sentence is the belief she says she came away with."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "The meeting is childhood. The essay states the belief as one she carried."
    - text: "When I speak of the spiritual, I refer to the recognition within everyone that there is a place of mystery in our lives where forces that are beyond human desire or will alter circumstances and/or guide and direct us. I call these forces “divine spirit.”"
      cites: [{source: S4, locator: "alter circumstances"}]
      date: "1999"
      context: "All About Love, the chapter on spiritual life. She is defining the spiritual before she says that sufferings do not magically end."
      axes: [B_cause, A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read in an Internet Archive PDF of the book. The printed edition was not compared. The curly quotes are the PDF's."
    - text: "Our sufferings do not magically end; instead we are able to wisely alchemically recycle them."
      cites: [{source: S4, locator: "do not magically end"}]
      date: "1999"
      context: "The same chapter, after she says people hope pain will miraculously disappear."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "The limit on the magic reading. Same PDF."
  changes_over_life:
    - {value: "She says that on the way to the feminist work she walked farther from father and son and closer to holy spirit, and that in young adulthood she prayed for the right words.", certainty: 0.7, cites: [{source: S2, locator: "father and son"}], how_known: "The essay. The holy spirit is the phase scored. The walk away from father and son is the limit inside that phase, not a second score."}
  coder_notes: "Coder's call: CHRIST primary and BUDDH secondary, because the essay states both and leads with the holy spirit. Coder's call: A 1, not 2, because she does not say the spirit is the world. Coder's call: B 2 at 0.7 from All About Love. Divine spirit alters circumstances, and sufferings do not magically end. mid_basin stays TODO. The test has no branch. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "She grew up in a segregated Black community in the American South, on the article's account, and the pen name honors her great-grandmother.", certainty: 0.7, cites: [{source: S1, locator: "segregated community"}], how_known: "The article body. Context only."}
  religious_heritage_by_birth: {value: "Christian", certainty: 0.7, cites: [{source: S2, locator: "baptized"}], how_known: "The essay. The denomination is not named. Not the adult code by itself."}
  baptism_or_initiation: {value: "Baptized as a girl in the name of the father, the son, and the holy spirit.", certainty: 0.7, cites: [{source: S2, locator: "Baptized as a girl"}], how_known: "The essay. Childhood."}
  childhood_catechism: {value: UNKNOWN, how_known: "Baptism and a home-church song about grace are in the essay. A catechism text is not."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1981-2012", certainty: 0.7, cites: [{source: S1, locator: "1981"}, {source: S1, locator: "2012"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 29, certainty: 0.7, cites: [{source: S1, locator: "1952"}, {source: S1, locator: "1981"}], how_known: "1981 minus 1952, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4. A is 1. B is 2. D is 2."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The 1998 essay and the 1999 book are inside the span and do not score 3 or 4.", certainty: 0.7, cites: [{source: S2, locator: "1998"}, {source: S4, locator: "1999"}], how_known: "The essay and the book."}
  worldview_during_major_work: {value: "The 1998 essay is inside 1981-2012. It is the spirit and the Buddhist practice scored here. No later reversal was read.", certainty: 0.7, cites: [{source: S2, locator: "1998"}, {source: S1, locator: "2012"}], how_known: "The later books were not opened for a change of view."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is feminist and cultural criticism, not a definition-to-consequence account of nature.", certainty: 0.7, cites: [{source: S1, locator: "feminist"}], how_known: "The article body. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S1, locator: "English literature"}], how_known: "Literary study is recorded. A geometric training is not."}
  circle_present: {value: "partly", rationale: "She sees mystery in nature and a holy spirit she will not deny. She does not say they are one thing.", certainty: 0.7, cites: [{source: S2, locator: "in nature"}], how_known: "The essay. Lane B only."}
  reading: "Lane B, as belief, not a finding. A holy spirit that alters circumstances, with B at 2, is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The tent meeting is childhood. The adult sentences are in the same essay."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: mixed
    detail: "1998 essay: she remains with holy spirit and Christian prayer, and she describes Buddhist mindfulness as a practice she uses. She says she walked away from father and son."
    cites: [{source: S2, locator: "holy spirit"}]
  conformity_pressure:
    level: unknown
    evidence: "The essay and the article do not document a sanction for religious dissent in her adult years."
  practice_gap:
    gap: mixed
    evidence: "The essay matches a Christian spirit and a Buddhist practice, and it also says she walked farther from father and son. That walk cuts against a core Christian claim while the spirit and the prayer remain."
    cites: [{source: S2, locator: "father and son"}]

institutions:
  - {value: "Stanford University", role: "B.A., English literature, 1973", kind: university, years: "to 1973", certainty: 0.7, cites: [{source: S1, locator: "Stanford"}], how_known: "The article body."}
  - {value: "Berea College", role: "professor in residence from 2004; the bell hooks Institute founded there in 2014", kind: university, years: "from 2004", certainty: 0.7, cites: [{source: S1, locator: "Berea"}], how_known: "The article body."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 254"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The denomination of the home church is not named. The baptismal formula is."
    - "Ain't I a Woman and the later books were not opened. The scores are from the 1998 essay."
    - "The Lion's Roar page was read. The print magazine was not in hand."
  open_questions:
    - "mid_basin has no branch (A 1 at 0.7, B 2 at 0.7). Not decided here."
    - "Compare the All About Love sentences with a printed edition. The web copy was not checked against one."
    - "The name of the home church, if a page states it. That would move the affiliation off mixed only if the Buddhist practice is then a second period."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Britannica Editors"
    citation: "Britannica Editors. 'bell hooks.' Encyclopaedia Britannica. Article body. https://www.britannica.com/biography/bell-hooks"
    url: "https://www.britannica.com/biography/bell-hooks"
    accessed: 2026-12-12
    reliability_note: "The article body, bylined Britannica Editors. Used for the life and the books. Not for the 1998 sentences."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, institutions]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "bell hooks"
    citation: "hooks, bell. 'When the Spirit Moves You.' Lion's Roar, 1 March 1998. https://www.lionsroar.com/when-the-spirit-moves-you/"
    url: "https://www.lionsroar.com/when-the-spirit-moves-you/"
    accessed: 2026-12-12
    reliability_note: "The magazine's page of her essay. The print issue was not in hand. Used for the spirit, the mystery in nature, the prayer, and the Buddhist practice."
    source_quality: "primary / own words"
    used_for: [childhood, worldview, religion_conformity, timing]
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
    kind: "published work by the subject"
    author: "bell hooks"
    year: 1999
    citation: "hooks, bell. All About Love: New Visions. New York: William Morrow, 1999. Chapter on spiritual life: divine spirit alters circumstances; sufferings do not magically end. Read as an Internet Archive PDF. https://archive.org/details/all-about-love-new-visions-bell"
    url: "https://archive.org/details/all-about-love-new-visions-bell"
    accessed: 2026-12-26
    reliability_note: "Her book, read in an unofficial web copy. The printed edition was not compared. Scores that rest on it stay at 0.7."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# bell hooks

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

bell hooks, Gloria Jean Watkins, was born in Hopkinsville, Kentucky, on 25 September 1952, and died in Berea on 15 December 2021 [S1]. Ain't I a Woman was published in 1981 [S1]. In a 1998 essay she says she walked farther from father and son and closer to holy spirit, and that nature showed her a mystery reason could not account for [S2]. primary_system CHRIST at 0.7, with BUDDH secondary. A 1 at 0.7. In All About Love she says divine spirit alters circumstances, and that sufferings do not magically end [S4]. B 2 at 0.7. mid_basin has no branch. She would plot dark and hollow. The chart image was not redrawn.

## Life and work

Stanford, Wisconsin, Santa Cruz, and the later teaching posts are in the article [S1]. The essay is Lion's Roar, 1 March 1998 [S2].

## Contribution and impact

The first dated book is 1981. The latest year in the article is 2012 [S1]. The coarse band is 20c_late. The books were not opened. The essay is the text of the scores [S2].

## Childhood and education

She was baptized in the name of the father, the son, and the holy spirit, and she was not allowed to attend Pentecostal meetings. She went once [S2]. That childhood is the setting. The adult sentences are the walk away from father and son.

## Adult working worldview

She says the holy spirit's presence could not be denied, and that everywhere in nature she saw a mystery human reason could not account for [S2]. She also describes Buddhist mindfulness as a way of hearing that mystery, and she prayed a scriptural line for the right words [S2]. The 1998 mystery is not a law of events. In All About Love she says forces beyond human desire or will alter circumstances, and she calls those forces divine spirit. She also says sufferings do not magically end [S4]. B is 2. mid_basin stays TODO. The test has no branch.

## Heritage (context only)

The segregated Southern community and the great-grandmother's name are the article's account [S1]. They do not set the code.

## Timing

The span used is 1981 to 2012. She was 29 in 1981 [S1]. The essay is 1998, inside the span. No axis is at 3 or 4.

## Lane B notes (labeled belief model)

The work is criticism, not a geometric account of nature [S1]. She does not say the holy spirit is the world [S2]. Not a completed mid-basin case. Belief, not a finding.

## Open questions

mid_basin has no branch. A printed edition of All About Love. The name of the home church.

## Research log

- 2026-12-12: Read the Britannica article body and the Lion's Roar essay of 1 March 1998. Did not open Ain't I a Woman or the later books. Did not use a computer-generated transcript of a television conversation.
- 2026-12-26: Read the spiritual-life chapter of All About Love in an Internet Archive PDF. The sentences on divine spirit altering circumstances, and on sufferings not ending by magic, score B at 2. The printed edition was not compared.
