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
    - {date: 2026-12-08, by: "Grok Bot", summary: "Record created. Life from Britannica. Notes on Nursing read in Gutenberg eBook 17366 (Harrison, London), including the footnote that God lays down physical laws and that their carrying out is certain. primary_system BELOW_THRESHOLD. A 0 at 0.7. B 4 at 0.7 (alt 3). E 3 at 0.5. C BELOW_THRESHOLD. D UNKNOWN. mid_basin true at 0.7. Would plot, dark and hollow. Draft, not reviewed."}

identity:
  id: nightingale-florence
  display_name: "Florence Nightingale"
  roster:
    canonical_name: "Florence Nightingale"
    rank: 294
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: medicine
    field_bucket: medicine
  full_name: {value: "Florence Nightingale", certainty: 0.7, cites: [{source: S1, locator: "title"}, {source: S2, locator: "byline"}], how_known: "The book and the Britannica scholars article."}
  native_name: {value: UNKNOWN, how_known: "The book is in English. No other form was in the pages read."}
  aliases: []

basics:
  birth:
    date: {value: "1820-05-12", certainty: 0.7, cites: [{source: S2, locator: "born May 12, 1820"}], how_known: "Britannica scholars: born May 12, 1820, Florence."}
    place: {value: "Florence", modern_name: "Florence, Italy", certainty: 0.7, cites: [{source: S2, locator: "Florence"}], how_known: "Britannica: Florence [Italy]. The polity name is not in that sentence."}
  death:
    date: {value: "1910-08-13", certainty: 0.7, cites: [{source: S2, locator: "died August 13, 1910"}], how_known: "Britannica scholars: died August 13, 1910, London."}
    place: {value: "London, England", modern_name: "London, United Kingdom", certainty: 0.7, cites: [{source: S2, locator: "London, England"}], how_known: "Britannica scholars."}
  first_lasting_contribution_year: {value: 1859, certainty: 0.7, cites: [{source: S3, locator: "Publication date 1859"}, {source: S4, locator: "first published in 1859"}], how_known: "Internet Archive dates the Harrison edition 1859. Britannica's women's-history note says Notes on Nursing was first published in 1859. The Crimean nursing is earlier practice. The book is the first public statement of the sanitary account read here."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S3, locator: "1859"}], how_known: "1859 is in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 0.7, cites: [{source: S2, locator: "Florence"}], how_known: "Italy is Southern Europe in regions.csv."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "London imprint"}, {source: S2, locator: "London"}], how_known: "The Harrison imprint is London, and she died in London. The Crimean work was in Turkey. The book and the school are the lasting English work. Coder's call: Northern Europe."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S2, locator: "British nurse"}, {source: S1, locator: "my sisters"}], how_known: "Britannica's grammar, and her address to 'my sisters' in the book."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the book"}], how_known: "The text read is English."}
  occupations: {value: ["nurse", "writer"], certainty: 0.7, cites: [{source: S2, locator: "nurse"}, {source: S1, locator: "title"}], how_known: "Britannica calls her a nurse, statistician, and social reformer. The book is the work read."}

contribution:
  primary_domain: medicine
  era_bucket: 19c
  fields: {value: ["nursing", "sanitary causes of disease"], certainty: 0.7, cites: [{source: S1, locator: "Health of Houses"}, {source: S2, locator: "nursing"}], how_known: "The dated work used here is Notes on Nursing (1859) and the school opened in 1860. Both years are inside 1800-1899."}
  lasting_original_contributions:
    - {value: "Notes on Nursing: the health of houses depends on air, water, drainage, cleanliness, and light, and foul air is a uniform cause of disease", year: 1859, kind: theory, lasting: "Britannica treats the book as still the statement of what nursing is. The archive copy is the 1859 Harrison edition.", certainty: 0.7, cites: [{source: S1, locator: "Chapter II"}, {source: S4, locator: "1859"}], how_known: "The book. She is a scientist for B (P30): a result about disease and air, which are natural systems."}
    - {value: "The Nightingale School of Nursing at St Thomas' Hospital, opened 1860", year: 1860, kind: work, lasting: "Britannica: the first scientifically based nursing school.", certainty: 0.7, cites: [{source: S2, locator: "opened 1860"}], how_known: "Britannica scholars. The school's own papers were not opened."}
  evidence_of_impact:
    - {value: "Order of Merit, 1907, the first woman awarded it", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "1907"}], how_known: "Britannica scholars."}
  major_works:
    - {value: "Notes on Nursing: What It Is, and What It Is Not", year: 1859, kind: book, certainty: 0.7, cites: [{source: S3, locator: "1859"}, {source: S1, locator: "title"}], how_known: "Harrison, London, read as Gutenberg eBook 17366. Archive.org dates that edition 1859."}
  honours:
    - {value: "Order of Merit", year: 1907, certainty: 0.7, cites: [{source: S2, locator: "1907"}], how_known: "Britannica scholars."}
  definition_fit: {value: "clearly meets", rationale: "The sanitary account of nursing and the school are lasting original work, not fame from the war alone.", certainty: 0.7, cites: [{source: S2, locator: "nursing school"}, {source: S1, locator: "the book"}], how_known: "Britannica and the book."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages read do not name the household religion. Adult sentences about God are not read back onto the household."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not described."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Not in the pages read."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1859-1860", certainty: 0.5, cites: [{source: S3, locator: "1859"}, {source: S2, locator: "1860"}], how_known: "From the book to the school. She lived until 1910. Later writings were not dated in the pages read, so the end might be later. Certainty 0.5 for that reason."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "God lays down physical laws, and their carrying out is certain. Expecting a miracle, which would break those laws, is expecting him to relieve us of responsibility.", certainty: 0.7, cites: [{source: S1, locator: "footnote to Providence"}], how_known: "Her footnote in Notes on Nursing."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The footnote states a God who lays down physical laws and carries them out with certainty. She does not name Christ, a creed, or a church in the pages read, so not CHRIST. She does not expect him to break the regular course, so not CLTHEI. She does not reject revelation, so not DEISM (P27). She does not argue to a simple immutable God, so not CLASS_THEISM. No code reaches 0.5."}
  secondary_system: {value: UNKNOWN, how_known: "No second system in the pages read."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Against as a scored code: God and Providence are in the book. Christ, scripture as a confession, and a church are not in the pages read. Grandmothers going to church is not her confession."}
    - {code: CLTHEI, reason: "Against: a miracle would be breaking his laws, and she says people are wrong to expect that in order to escape responsibility. He is not described as acting against the regular course."}
    - {code: DEISM, reason: "Against: P27. The pages read do not reject revelation."}
    - {code: CLASS_THEISM, reason: "Against: no argument from a simple, immutable, necessary being. The text is a God who lays down laws and teaches by them."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "footnote to Providence"}, {source: S1, locator: "laws which God has assigned"}], how_known: "Published book, read as a Gutenberg copy of the Harrison text, so not 1.0. Alternative 1 if 'God always justifies His ways' is read as presence in each illness.", alternatives: [{value: 1, note: "He teaches while people are not learning, and a body loses a finger or a life. If that is God inside the events rather than a lawgiver outside them, A is 1. The footnote still says he lays the laws down.", cites: [{source: S1, locator: "God always justifies His ways"}]}], rationale: "Transcendent pole: God lays down physical laws, and he has put minds in bodies in the world. The world is where he put them, not what he is."}
    B_cause: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "footnote to Providence"}], how_known: "Scored on her account of nature (P6). She is a scientist: the book states causes of disease in air and houses (P30). This sentence is hers, not only the inference. Web copy, so not 1.0. Alternative 3 if 'certain' is only about foreseeability and a miracle remains a live break.", alternatives: [{value: 3, note: "She defines a miracle as breaking his laws and says people keep expecting one. If that leaves the break possible, B is 3, not 4.", cites: [{source: S1, locator: "work a miracle"}]}], rationale: "LIO pole: the carrying out of his physical laws is certain, because otherwise the results of actions could not be foreseen. A miracle would be his breaking those laws, and she says the continual expectation of that is the mistake. No exception is stated as part of how events go."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "Responsibility, in the footnote, is the foreseeability of results under laws. That is not a scored ledger of reward, punishment, or impersonal moral consequence after death. Not guessed."}
    D_authority: {value: UNKNOWN, how_known: "She tells readers to look for the uniform cause instead of blaming Providence. That is not a statement that observation outranks revelation, or the reverse. She is a scientist, and working science does not score D (P19)."}
    E_scope: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "the same laws of health"}], how_known: "Scored on the world's order (P7). One book. Alternative 4 if the physical laws in the footnote are the same laws for every kind of thing. She does not say that.", alternatives: [{value: 4, note: "The footnote's physical laws are not limited in so many words to nursing. If they are the laws of events generally, E is 4.", cites: [{source: S1, locator: "physical laws"}]}], rationale: "The same laws of health obtain among the well and among the sick. Foul air is a uniform cause in a private house and in a hospital. No hidden exemption for one group is stated. She does not say the same rule covers stars and insects. Moral desert is not scored here."}
  mid_basin: {value: true, certainty: 0.7, cites: [{source: S1, locator: "footnote to Providence"}], how_known: "A is 0 and B is 4, both at 0.7 (P4). Both are required for the true branch.", rationale: "A God who lays down the laws, and laws whose carrying out is certain. Mid-basin. The code is below the bar. The axes do not wait on the code."}
  statements:
    - text: "God lays down certain physical laws. Upon His carrying out such laws depends our responsibility (that much abused word), for how could we have any responsibility for actions, the results of which we could not foresee—which would be the case if the carrying out of His laws were not certain. Yet we seem to be continually expecting that He will work a miracle— i.e. break His own laws expressly to relieve us of responsibility."
      cites: [{source: S1, locator: "footnote to the sentence on blaming Providence"}]
      date: "1859"
      context: "Notes on Nursing, chapter on the health of houses. The footnote is attached to the remark that families die off and nobody blames anyone but Providence."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Gutenberg eBook 17366, Harrison, London. The same footnote is in the Wikisource chapter. Not checked against a paper copy."
    - text: "neither mothers of families of any class, nor school-mistresses of any class, nor nurses of children, nor nurses of hospitals, are taught anything about those laws which God has assigned to the relations of our bodies with the world in which He has put them."
      cites: [{source: S1, locator: "preface material on the laws of life"}]
      context: "The opening argument that sanitary laws are not taught."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Gutenberg eBook 17366."
    - text: "The same laws of health or of nursing, for they are in reality the same, obtain among the well as among the sick."
      cites: [{source: S1, locator: "opening of the health-of-houses discussion"}]
      context: "She says breaking them has a less violent consequence among the well, and sometimes not."
      axes: [E_scope]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Gutenberg eBook 17366."
  changes_over_life: []
  coder_notes: "Coder's call: no worldview code reaches 0.5. The axes are scored from the footnote anyway. Coder's call: B 4 rather than 3, because the carrying out is called certain and a miracle is defined as breaking the laws. Coder's call: the first lasting year is 1859, the book, not the undated start of the Crimean work. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated in the pages read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1859-1860", certainty: 0.5, cites: [{source: S3, locator: "1859"}, {source: S2, locator: "1860"}], how_known: "Same span as working_years. Later papers were not dated here."}
  age_at_first_lasting_contribution: {value: 39, certainty: 0.7, cites: [{source: S2, locator: "1820"}, {source: S3, locator: "1859"}], how_known: "1859 minus 1820, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: "1859: the footnote in Notes on Nursing (age 39)", certainty: 0.5, cites: [{source: S1, locator: "footnote"}], how_known: "The footnote is the dated evidence. Earlier works not read. The Crimean letters were not opened."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1859 is the start of the span used here.", certainty: 0.7, cites: [{source: S1, locator: "1859"}], how_known: "The book is the first item of the span."}
  worldview_during_major_work: {value: "In Notes on Nursing she states a God who lays down physical laws and carries them out with certainty, and she treats a miracle as a break in those laws that people are wrong to expect.", certainty: 0.7, cites: [{source: S1, locator: "footnote"}], how_known: "The book is inside the span."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The book is a set of notes and a footnote, not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S1, locator: "the book"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "God lays the laws down and puts people in the world. He is not identified with the world.", certainty: 0.7, cites: [{source: S1, locator: "lays down"}, {source: S1, locator: "in which He has put them"}], how_known: "Her sentences."}
  reading: "Lane B, as belief, not a finding. A lawgiver whose laws are certain is the mid-basin shape. The fear hypothesis is not applied. Nothing in the pages read is a stated church affiliation set beside a contrary text."
  notes: "The code is below the bar. The axes are not."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The chapter states a God who lays down physical laws. It does not name a church or a Christian confession. The check was this book, not a wider search of her letters."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in her London years."
  practice_gap:
    gap: unknown
    evidence: "The affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Nightingale School of Nursing, St Thomas' Hospital, London", role: "founder", kind: other, years: "opened 1860", certainty: 0.7, cites: [{source: S2, locator: "1860"}], how_known: "Britannica scholars. Her title at the school is not given there."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 294"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The footnote was read in Gutenberg and on Wikisource, not in a paper copy of the 1859 Harrison edition."
    - "The span ends in 1860 because later writings were not dated. She died in 1910."
    - "Turkey in the Crimean years is not the region of the book. Region of work is Northern Europe."
  open_questions:
    - "A letter or Suggestions for Thought, if it names a church or rejects revelation, could move the code."
    - "A dated paper after 1860 would extend the span."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Florence Nightingale"
    citation: "Nightingale, Florence. Notes on Nursing: What It Is, and What It Is Not. London: Harrison, 59 Pall Mall. Project Gutenberg eBook 17366. https://www.gutenberg.org/files/17366/17366-h/17366-h.htm"
    url: "https://www.gutenberg.org/files/17366/17366-h/17366-h.htm"
    accessed: 2026-12-08
    reliability_note: "Her book. Read as an unofficial web copy of the Harrison text. The footnote on physical laws is in this file. Not checked against a paper copy."
    source_quality: "unofficial web copy"
    used_for: [identity, contribution, worldview, timing, lane_b]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Florence Nightingale.' Britannica Scholars. https://kids.britannica.com/scholars/article/Florence-Nightingale/55815"
    url: "https://kids.britannica.com/scholars/article/Florence-Nightingale/55815"
    accessed: 2026-12-08
    reliability_note: "The scholars edition of the encyclopedia article. Used for birth, death, the Crimean post, the 1860 school, and the 1907 Order of Merit."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, institutions]
  - id: S3
    type: secondary
    kind: database
    author: "Internet Archive"
    citation: "Internet Archive. Notes on nursing : what it is, and what it is not. Nightingale, Florence. London: Harrison, 59, Pall Mall. Publication date 1859. https://archive.org/details/notesonnursingnigh00nigh"
    url: "https://archive.org/details/notesonnursingnigh00nigh"
    accessed: 2026-12-08
    reliability_note: "Catalog date of the Harrison edition. Used for the year, with the Britannica women's-history note."
    source_quality: other
    used_for: [basics, contribution, timing]
  - id: S4
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Women's history at a glance.' Britannica Students. Says Notes on Nursing was first published in 1859. https://kids.britannica.com/students/article/womens-history-at-a-glance/610124"
    url: "https://kids.britannica.com/students/article/womens-history-at-a-glance/610124"
    accessed: 2026-12-08
    reliability_note: "A students article. Used only for the 1859 date of the book."
    source_quality: "reference entry"
    used_for: [basics, contribution]
  - id: S5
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

# Florence Nightingale

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Florence Nightingale was born in Florence on 12 May 1820 and died in London on 13 August 1910 [S2]. Notes on Nursing (1859) states the sanitary conditions of houses, and a footnote says God lays down physical laws whose carrying out is certain [S1, S3]. primary_system is below the bar. A 0 at 0.7. B 4 at 0.7 (alternative 3). E 3 at 0.5. mid_basin true at 0.7. She would plot, dark and hollow. The chart image was not redrawn.

## Life and work

Britannica gives the birth in Florence and the death in London, and the charge of nursing in Turkey during the Crimean War [S2]. The Nightingale School at St Thomas' Hospital opened in 1860 [S2]. She was the first woman awarded the Order of Merit, in 1907 [S2].

## Contribution and impact

The lasting statement read here is the book: air, water, drainage, cleanliness, and light, and foul air as a uniform cause [S1]. The archive and a Britannica note date the Harrison edition to 1859 [S3, S4]. The coarse band of 1859 through 1860 is 19c.

## Childhood and education

The pages read do not describe the household or the schooling.

## Adult working worldview

In the book she says God has assigned laws to the relations of our bodies with the world in which he has put them [S1]. The footnote says he lays down certain physical laws, that their carrying out is certain, and that a miracle would be his breaking those laws to relieve us of responsibility [S1]. That is a God outside the world, and laws without a stated exception. She does not name a church or reject revelation in the pages read, so no code is scored [S1].

## Heritage (context only)

No birth religion is named in the pages read.

## Timing

The span used is 1859 to 1860. She was 39 in 1859 [S2, S3]. Later writings were not dated here. The footnote falls at the start of the span.

## Lane B notes (labeled belief model)

A lawgiver and certain laws. Not the circle. Belief, not a finding. The missing code does not change the axes.

## Open questions

A letter or Suggestions for Thought that names a church, or rejects revelation, could move the code. A dated paper after 1860 would extend the span.

## Research log

- 2026-12-08: Read Gutenberg eBook 17366 (Harrison text), the Wikisource chapter that carries the same footnote, the Britannica scholars article, the archive record of the 1859 edition, and the Britannica students note that dates the book 1859. Did not open Suggestions for Thought or the Crimean letters.
---
