---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-08)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-08
  last_updated: 2026-12-08
  change_log:
    - {date: 2026-12-08, by: "Grok Bot", summary: "Record created. Life from Britannica scholars and the 1911 Britannica on Wikisource. The Turning Point of My Life read in Gutenberg eBook 70. primary_system BELOW_THRESHOLD. A 0 at 0.5 (alt BELOW_THRESHOLD). B 2 at 0.5 (alt 4). D 4 at 0.5. E BELOW_THRESHOLD. C BELOW_THRESHOLD. mid_basin BELOW_THRESHOLD. Would plot, faded. What Is Man is a dialogue and was not scored (P42). Draft, not reviewed."}

identity:
  id: twain-mark
  display_name: "Mark Twain"
  roster:
    canonical_name: "Mark Twain"
    rank: 355
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: literature
    field_bucket: literature
  full_name: {value: "Samuel Langhorne Clemens", certainty: 0.7, cites: [{source: S2, locator: "pseudonym of Samuel Langhorne Clemens"}, {source: S3, locator: "Samuel Langhorne Clemens"}], how_known: "Britannica scholars and the 1911 Britannica."}
  native_name: {value: UNKNOWN, how_known: "The name is English. No other form was in the pages read."}
  aliases:
    - {name: "Mark Twain", kind: "pen or art name"}

basics:
  birth:
    date: {value: "1835-11-30", certainty: 0.7, cites: [{source: S2, locator: "November 30, 1835"}, {source: S3, locator: "30th of November 1835"}], how_known: "Britannica scholars and the 1911 Britannica agree."}
    place: {value: "Florida, Missouri", modern_name: "Florida, Missouri, United States of America", certainty: 0.7, cites: [{source: S2, locator: "Florida, Missouri"}, {source: S3, locator: "Florida, Missouri"}], how_known: "Both."}
  death:
    date: {value: "1910-04-21", certainty: 0.7, cites: [{source: S2, locator: "April 21, 1910"}, {source: S3, locator: "21st of April 1910"}], how_known: "Both. Redding, Connecticut."}
    place: {value: "Redding, Connecticut", modern_name: "Redding, Connecticut, United States of America", certainty: 0.7, cites: [{source: S2, locator: "Redding, Connecticut"}, {source: S3, locator: "Redding, Connecticut"}], how_known: "Both."}
  first_lasting_contribution_year: {value: 1869, certainty: 0.7, cites: [{source: S2, locator: "The Innocents Abroad (1869)"}, {source: S3, locator: "1869"}], how_known: "Both date The Innocents Abroad to 1869. His essay says that book was the link that put him in the literary guild."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S2, locator: "1869"}], how_known: "1869 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Missouri, U.S."}], how_known: "The United States is North America in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "U.S."}, {source: S1, locator: "the essay"}], how_known: "The books and the essay are the American work. He also traveled. The lasting books Britannica names are from the American career."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "the article"}], how_known: "Britannica's grammar."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the essay"}], how_known: "The essay and the books are English."}
  occupations: {value: ["writer", "lecturer"], certainty: 0.7, cites: [{source: S2, locator: "humorist, journalist, lecturer, and novelist"}], how_known: "Britannica scholars."}

contribution:
  primary_domain: literature
  era_bucket: 19c
  fields: {value: ["travel narrative", "fiction"], certainty: 0.7, cites: [{source: S2, locator: "1869; 1885"}], how_known: "The dated window used here is The Innocents Abroad (1869) through the 1910 essay. 1869-1899 is the greater part. 1900-1910 is eleven years. The earlier band wins."}
  lasting_original_contributions:
    - {value: "The Innocents Abroad", year: 1869, kind: work, lasting: "Britannica: the travel narrative that brought international fame.", certainty: 0.7, cites: [{source: S2, locator: "1869"}], how_known: "Britannica. The book was not opened for the scores."}
    - {value: "Adventures of Huckleberry Finn", year: 1885, kind: work, lasting: "Britannica names it among the adventure stories of boyhood.", certainty: 0.7, cites: [{source: S2, locator: "1885"}], how_known: "Britannica. Not opened. Fiction was not scored (P42)."}
    - {value: "The Turning Point of My Life", year: 1910, kind: work, lasting: "A first-person essay in What Is Man? and Other Essays. The scores are from it.", certainty: 0.7, cites: [{source: S1, locator: "The Turning Point of My Life"}], how_known: "Gutenberg eBook 70. He died in April 1910. The essay is in that collection."}
  evidence_of_impact:
    - {value: "Britannica: international fame for the travel narratives and the boyhood stories, and one of America's best-known writers", kind: "assessment by a later major figure", certainty: 0.7, cites: [{source: S2, locator: "international fame"}], how_known: "Britannica scholars."}
  major_works:
    - {value: "The Innocents Abroad", year: 1869, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1869"}], how_known: "Britannica. Not read for the scores."}
    - {value: "The Turning Point of My Life", year: 1910, kind: other, certainty: 0.7, cites: [{source: S1, locator: "section III"}], how_known: "In the Gutenberg collection What Is Man? and Other Essays."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The travel book and the novels are lasting original work. Britannica treats them as the fame.", certainty: 0.7, cites: [{source: S2, locator: "international fame"}], how_known: "Britannica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not in the pages read."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not described."}
  parents_and_household:
    - {value: "His father was a country merchant from Tennessee", role: father, certainty: 0.7, cites: [{source: S3, locator: "country merchant"}], how_known: "The 1911 Britannica. The father's name is not in that sentence."}
  household_circumstances: {value: "The family moved soon after his birth to Hannibal, Missouri.", certainty: 0.7, cites: [{source: S3, locator: "Hannibal"}], how_known: "The 1911 Britannica."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.7, cites: [{source: S3, locator: "Hannibal"}], how_known: "The childhood the 1911 article describes is in Missouri. English is the language of that account."}
  notable_events:
    - {value: "He says the reason he is in the literary profession is that he had the measles when he was twelve", age: "12", certainty: 0.7, cites: [{source: S1, locator: "measles when I was twelve"}], how_known: "His essay. The chain of circumstance starts there."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1869-1910", certainty: 0.7, cites: [{source: S2, locator: "1869"}, {source: S1, locator: "the essay"}, {source: S2, locator: "1910"}], how_known: "From The Innocents Abroad to the 1910 essay. He died on 21 April 1910. The period does not run past that year."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The essay does not tie a science to the Deity. The dialogue What Is Man was not scored."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The 1910 essay speaks of a Deity who issued Adam's temperament as a command, and of a later command the temperament could not obey. He does not confess Christ or a church. He does not say there is no God. He does not reject revelation in so many words. Not CHRIST, not ATHE, not DEISM. The dialogue What Is Man is a character's voice and was not used (P42). No code reaches 0.5."}
  secondary_system: {value: UNKNOWN, how_known: "No second system in the essay."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Against: the essay uses the Deity and Adam. It does not confess Christ or a church."}
    - {code: ATHE, reason: "Against: he writes of a Deity who issued the first command. He does not deny that Deity in the essay."}
    - {code: DEISM, reason: "Against: P27. The essay does not reject revelation."}
    - {code: DETERM, reason: "Lead only. Circumstance and temperament compel the events. DETERM was not scored. The file does not treat that code as reached from this one essay."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "the Deity ever issued"}], how_known: "One essay, and the Deity is inside a chain that ends as a joke about the literary guild. Alternative below the bar if the Deity is only a device.", alternatives: [{value: BELOW_THRESHOLD, note: "The Garden of Eden passage is the punch line of a circumstance-chain. If the Deity is a prop in that joke, A is not scored.", cites: [{source: S1, locator: "literary guild"}]}], rationale: "Interventionist pole, at a low certainty: a Deity issued the first command to a human being, Adam's temperament. The world is not said to be that Deity."}
    B_cause: {value: 2, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "law of temperament"}], how_known: "Scored on his account of nature (P6). He is not a scientist (P30). One essay. The law he states is the law of temperament, which is part of nature, not the whole of it. That is B 2. Alternative 4 if circumstance and temperament are his whole account of events and cannot be broken.", alternatives: [{value: 4, note: "He says the law of temperament cannot be disobeyed and takes precedence of all other authorities, and that circumstance does the planning for us all. If that is an exceptionless order of events, B is 4.", cites: [{source: S1, locator: "CAN'T be obeyed"}]}], rationale: "Lawfulness that covers temperament: the tiger's law is to kill, the sheep's is not to kill, and a later command that violates temperament cannot be obeyed. Circumstance and temperament plan human events. He does not state a law for stars, tides, or stones. Not B 4. Not B 3: no single limited exception is named. The coverage is the part."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "Hell fire is named as something that would not move an asbestos temperament. That is not his ledger of reward or punishment. Not guessed."}
    D_authority: {value: 4, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "takes precedence"}], how_known: "One essay. Alternative 2 if the Deity's command and the temperament law are two domains.", alternatives: [{value: 2, note: "A Deity issues commands, and temperament has a law. If each keeps its own domain, D is 2. He says the temperament law takes precedence of all other authorities.", cites: [{source: S1, locator: "the Deity"}]}], rationale: "The law of temperament is supreme and takes precedence of all other authorities. A later command, including the command to leave the fruit alone, cannot be obeyed when it violates that law. Revelation or a divine command does not outrank it in the essay."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Scored on the world's order (P7). The law in the essay is the law of temperaments, tiger, sheep, and man. He does not say the same natural rule holds for stars and insects. Not scored from the part."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 0 at 0.5 and B is 2 at 0.5. The true branch needs both at 0.7, and B 2 is not at least 3. If both certainties were 0.7, A at most 1 with B at 2 would fall between the branches. At 0.5 the test is below the bar (P4)."}
  statements:
    - text: "Adam's TEMPERAMENT was the first command the Deity ever issued to a human being on this planet. And it was the only command Adam would NEVER be able to disobey."
      cites: [{source: S1, locator: "section III"}]
      date: "1910"
      context: "The Turning Point of My Life, first person. He has just said the real turning point was the Garden of Eden."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Gutenberg eBook 70. The small capitals in TEMPERAMENT and NEVER are in the file. What Is Man, the dialogue in the same volume, was not quoted."
    - text: "The law of the tiger's temperament is, Thou shalt kill; the law of the sheep's temperament is Thou shalt not kill. To issue later commands requiring the tiger to let the fat stranger alone, and requiring the sheep to imbue its hands in the blood of the lion is not worth while, for those commands CAN'T be obeyed. They would invite to violations of the law of temperament, which is supreme, and takes precedence of all other authorities."
      cites: [{source: S1, locator: "section III"}]
      date: "1910"
      context: "The next sentences of the same essay."
      axes: [B_cause, D_authority]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Gutenberg eBook 70."
  changes_over_life: []
  coder_notes: "Coder's call: the dialogue What Is Man is a character's voice and is not scored (P42). The Turning Point essay is first person and is scored, at 0.5, because the Deity sits inside a joke about the literary guild. Coder's call: B 2, because the law he states is the law of temperament, which is part of nature. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Missouri and a Tennessee merchant father are stated. No further ethnic label."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated in the pages read."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1869-1910", certainty: 0.7, cites: [{source: S2, locator: "1869"}, {source: S2, locator: "1910"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 34, certainty: 0.7, cites: [{source: S2, locator: "1835; 1869"}], how_known: "1869 minus 1835, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 0 and B is 2. Neither is a 3 or a 4. No LIO-type year was entered."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored values are A 0 and B 2. The essay does not state an exceptionless order of the world.", certainty: 0.5, cites: [{source: S1, locator: "section III"}], how_known: "The essay. Earlier books were not read for this point."}
  worldview_during_major_work: {value: "In the 1910 essay, at the end of the span, a Deity's first command is temperament, and that law cannot be disobeyed.", certainty: 0.5, cites: [{source: S1, locator: "1910"}], how_known: "One essay, late in the span. The novels were not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The essay is a narrative chain, not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S1, locator: "the essay"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "A Deity issues a command. He is not identified with the world.", certainty: 0.5, cites: [{source: S1, locator: "the Deity"}], how_known: "The essay. Lane B only."}
  reading: "Lane B, as belief, not a finding. A commanding Deity and a law of temperament are not the circle. The fear hypothesis is not applied."
  notes: "The dialogue was not used."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "1910 essay, first person: a Deity issued Adam's temperament as a command, and the law of temperament takes precedence of later commands."
    cites: [{source: S1, locator: "section III"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his American years."
  practice_gap:
    gap: aligned
    evidence: "The essay states the Deity and the temperament law it describes. No contrary adult text was scored. The dialogue was not used as a contrary text."
    cites: [{source: S1, locator: "the essay"}]

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 355"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Deity passage is the end of a comic chain about how he became a writer. A and B are 0.5 for that reason."
    - "What Is Man is a dialogue in the same Gutenberg volume. It was not scored."
    - "The novels were not opened."
  open_questions:
    - "A prose page, not a joke, that says whether the Deity is real for him."
    - "The printing date of The Turning Point of My Life, if it is not 1910."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Mark Twain"
    citation: "Twain, Mark (Samuel Langhorne Clemens). 'The Turning Point of My Life,' in What Is Man? and Other Essays. Project Gutenberg eBook 70. https://www.gutenberg.org/files/70/70-h/70-h.htm The file's title page gives Samuel Langhorne Clemens, 1835-1910."
    url: "https://www.gutenberg.org/files/70/70-h/70-h.htm"
    accessed: 2026-12-08
    reliability_note: "His essay, read as an unofficial web copy. The dialogue What Is Man in the same file was not used."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing, lane_b, religion_conformity, contribution]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Mark Twain.' Britannica Scholars. https://kids.britannica.com/scholars/article/Mark-Twain/73929 Born 30 November 1835, Florida, Missouri. Died 21 April 1910, Redding, Connecticut. The Innocents Abroad, 1869."
    url: "https://kids.britannica.com/scholars/article/Mark-Twain/73929"
    accessed: 2026-12-08
    reliability_note: "The scholars article. Used for the life and the 1869 book."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing]
  - id: S3
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica, 1911"
    citation: "1911 Encyclopaedia Britannica, 'Twain, Mark.' Wikisource. https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Twain,_Mark Born 30 November 1835, Florida, Missouri. Died 21 April 1910, Redding. The Innocents Abroad, 1869."
    url: "https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Twain,_Mark"
    accessed: 2026-12-08
    reliability_note: "A contemporary encyclopedia article, read on Wikisource. Used beside the modern Britannica for the dates and the move to Hannibal."
    source_quality: "reference entry"
    used_for: [identity, basics, childhood, contribution]
  - id: S4
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-08
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Mark Twain

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Mark Twain, Samuel Langhorne Clemens, was born in Florida, Missouri, on 30 November 1835 and died in Redding, Connecticut, on 21 April 1910 [S2, S3]. In the 1910 essay The Turning Point of My Life he says a Deity's first command was Adam's temperament, and that the law of temperament cannot be disobeyed [S1]. primary_system is below the bar. A 0 at 0.5. B 2 at 0.5. He would plot, faded. The chart image was not redrawn.

## Life and work

Britannica dates The Innocents Abroad to 1869 and names Huckleberry Finn in 1885 [S2]. The 1911 article says the family moved to Hannibal and that the 1869 book made his name [S3].

## Contribution and impact

The first year used here is 1869 [S2]. The coarse band of 1869 through 1910 is 19c. The scores are from the 1910 essay, not from the novels [S1].

## Childhood and education

The 1911 article says his father was a country merchant and that the family moved to Hannibal [S3]. He says he had the measles at twelve [S1]. The childhood religion is not in the pages read.

## Adult working worldview

In the essay he says circumstance and temperament made his career, and that the first command the Deity issued was Adam's temperament, the only command Adam could never disobey [S1]. The law of a tiger's temperament is to kill, and a later command that breaks that law cannot be obeyed [S1]. That law takes precedence of all other authorities [S1]. The Deity is inside a chain that ends as a joke about the literary guild, so the certainties are 0.5. The dialogue What Is Man, in the same volume, is a character's voice and was not scored [S1].

## Heritage (context only)

No birth religion is named in the pages read.

## Timing

The span used is 1869 to 1910. He was 34 in 1869 [S2]. The essay is at the end of the span. He died in April 1910 [S2].

## Lane B notes (labeled belief model)

A Deity who commands, and a law of temperament. Not the circle. Belief, not a finding.

## Open questions

A page in his own voice, outside the joke, on whether the Deity is his. The novels were not read.

## Research log

- 2026-12-08: Read The Turning Point of My Life in Gutenberg eBook 70. Did not score the dialogue What Is Man. Read the Britannica scholars article and the 1911 Britannica on Wikisource for the life and for 1869. Did not open the novels.
---
