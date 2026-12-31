---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Opened La Suggestibilité (1900) on Project Gutenberg. The word Dieu does not occur. Religious reflections appear as the later content of a medium's messages, not as his own creed. A stays unknown. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article. A UNKNOWN: The Mind and the Brain rejects spiritualism as a doctrine of a soul separate from matter, and it does not deny God. B 3 at 0.5 from the intelligence scales (P35). Would not plot. Draft, not reviewed."}

identity:
  id: binet-alfred
  display_name: "Alfred Binet"
  roster:
    canonical_name: "Alfred Binet"
    rank: 237
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: psychology
    field_bucket: psychology / neuroscience
  full_name: {value: "Alfred Binet", certainty: 0.7, cites: [{source: S1, locator: "Alfred Binet"}], how_known: "The Britannica Kids article. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1857-07-08", certainty: 0.7, cites: [{source: S1, locator: "July 8, 1857"}], how_known: "The Britannica Kids article. One source."}
    place: {value: "Nice, France", modern_name: "Nice, France", polity_then: "France", certainty: 0.7, cites: [{source: S1, locator: "Nice, France"}], how_known: "The article. One source. A search page said Nice was then in the Kingdom of Sardinia. That page was not used as the life source."}
  death:
    date: {value: "1911-10-18", certainty: 0.7, cites: [{source: S1, locator: "October 18, 1911"}], how_known: "The article. One source."}
    place: {value: "Paris", modern_name: "Paris, France", certainty: 0.7, cites: [{source: S1, locator: "Paris"}], how_known: "The article. One source."}
  first_lasting_contribution_year: {value: 1903, certainty: 0.7, cites: [{source: S1, locator: "1903"}], how_known: "The article dates L'Étude expérimentale de l'intelligence to 1903. The intelligence scales with Simon begin in 1905."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1903"}], how_known: "1903 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "France"}], how_known: "France is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Paris"}], how_known: "Paris. France is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [French], certainty: 0.7, cites: [{source: S1, locator: "L'Année psychologique"}], how_known: "The journal and the book titles given are French."}
  occupations: {value: ["psychologist", "laboratory director"], certainty: 0.7, cites: [{source: S1, locator: "psychologist"}], how_known: "The article."}

contribution:
  primary_domain: psychology
  era_bucket: 20c_early
  fields: {value: ["intelligence testing", "experimental psychology", "child study"], certainty: 0.7, cites: [{source: S1, locator: "1903"}, {source: S1, locator: "1911"}], how_known: "From the 1903 study to the revision he was working on at his death in 1911. The coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "L'Étude expérimentale de l'intelligence", year: 1903, kind: work, lasting: "The article says the 1903 book is an investigation of the mental characteristics of his two daughters, developed into a study of two contrasted types.", certainty: 0.7, cites: [{source: S1, locator: "1903"}], how_known: "The article. The book was not opened."}
    - {value: "The Binet-Simon scales for measuring the intelligence of children, 1905 to 1911", year: 1905, kind: method, lasting: "The article says that between 1905 and 1911 he and Théodore Simon developed highly influential scales for the measurement of intelligence of children.", certainty: 0.7, cites: [{source: S1, locator: "1905"}], how_known: "The article. He is a scientist under P30 and the P35 addendum: the scales are testable claims about children's abilities."}
  evidence_of_impact:
    - {value: "The article says the scales were highly influential.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "highly influential"}], how_known: "The article."}
  major_works:
    - {value: "L'Étude expérimentale de l'intelligence", year: 1903, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1903"}], how_known: "The article. Not opened."}
    - {value: "The Mind and the Brain", year: 1905, kind: book, certainty: 0.5, cites: [{source: S2, locator: "The Mind and the Brain"}], how_known: "The English Wikisource text. The year of the French original was not on the chapter page, so the year is held at 0.5 and was not used to start the span."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The intelligence scales are lasting original work in psychology. The article marks the influence.", certainty: 0.7, cites: [{source: S1, locator: "highly influential"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Britannica article does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Nice is the birthplace. The household is not described on the page used."}
  schooling:
    - {value: "Abandoned a law career in 1878 for medico-scientific studies at the Salpêtrière.", stage: university, years: "from 1878", certainty: 0.7, cites: [{source: S1, locator: "1878"}], how_known: "The article. The earlier schooling is not named."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1903-1911", certainty: 0.7, cites: [{source: S1, locator: "1903"}, {source: S1, locator: "1911"}], how_known: "From the 1903 study to his death in 1911, while he was revising the scales."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The chapter read does not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica article, Book III, Chapter II of The Mind and the Brain, and La Suggestibilité (1900). The chapter rejects spiritualism as a doctrine that the soul is a substance independent of the body. La Suggestibilité does not use the word Dieu. Neither confesses a religion."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Against: rejecting a separate soul is not a denial of God in the chapter read."}
    - {code: CHRIST, reason: "Not stated on the pages used."}
    - {code: IDEAL, reason: "Against: the same chapter rejects idealism's claim that the mind creates the world."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Britannica article, the chapter on spiritualism and idealism, and La Suggestibilité (1900). None says where God is, or that there is no God. The religious reflections in La Suggestibilité are a medium's later messages, not his creed.", cites: [{source: S4, locator: "réflexions religieuses et morales"}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "1905"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30; P35 addendum). No sentence of his was read that says the order of nature has no exceptions or names one exception. The determinism sentence in the chapter describes spiritualism's contrast, and he says those objections are not from his point of view. P35: the scales are B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the scales are read as an exceptionless account of children's abilities, B is 4. The article does not say that.", cites: [{source: S1, locator: "1905"}]}], rationale: "Leans LIO, from the work alone: the scales treat children's reasoning as measurable by age-graded tasks. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "The chapter mentions a horror of death and a spiritualist hope of immortality. That is his description of spiritualism, not a ledger of his own."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "Such are the principal objections raised against spiritualism. These objections are derived from points of view which are not ours, and we have therefore no need to estimate their value."
      cites: [{source: S2, locator: "points of view which are not ours"}]
      context: "The Mind and the Brain, Book III, Chapter II, after he has described spiritualism and the objections to it, including the claim that corporeal phenomena are under a rigorous determinism."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read on Wikisource, the English translation. The sentence is why the determinism paragraph was not scored as his own account of nature."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. Rejecting spiritualism is not a locus. Coder's call: B 3 at 0.5 from the scales. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated on the Britannica page."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated on the pages used."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1903-1911", certainty: 0.7, cites: [{source: S1, locator: "1903"}, {source: S1, locator: "1911"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 46, certainty: 0.7, cites: [{source: S1, locator: "1857"}, {source: S1, locator: "1903"}], how_known: "1903 minus 1857, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work, which is not an LIO-type view. No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored B is an inference. A is unknown.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "The chapter rejects spiritualism and idealism. It does not settle a locus.", certainty: 0.7, cites: [{source: S2, locator: "spiritualism"}], how_known: "The chapter. The English year was not used to place it inside the span."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work measures children's abilities with graded tasks.", certainty: 0.7, cites: [{source: S1, locator: "scales"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1878"}], how_known: "The scientific studies begin in adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S2, locator: "spiritualism"}], how_known: "The chapter. Lane B only."}
  reading: "Lane B, as belief, not a finding. A measured psychology with the locus unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The chapter is Lane A for what it does and does not say."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Britannica article and the chapter read do not state an adult religious affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Salpêtrière Hospital", role: "medico-scientific studies, 1878 to 1891", kind: other, years: "1878-1891", certainty: 0.7, cites: [{source: S1, locator: "Salpêtrière"}], how_known: "The article."}
  - {value: "Sorbonne", role: "research laboratory, director from 1895 to 1911", kind: university, years: "1891-1911", certainty: 0.7, cites: [{source: S1, locator: "Sorbonne"}], how_known: "The article."}
collaborators:
  - {value: "Théodore Simon, co-developer of the intelligence scales", relation: collaborator, roster_id: simon-theodore, certainty: 0.7, cites: [{source: S1, locator: "Théodore Simon"}], how_known: "The article. The roster id is in person_ids.csv."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 237"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on one Britannica article."
    - "The Mind and the Brain was read in an English Wikisource chapter. The French text was not opened."
    - "La Suggestibilité was searched in the Project Gutenberg French text. The word Dieu does not occur."
    - "The polity of Nice at his birth was not settled from the life source used."
  open_questions:
    - "A sentence of his on God. That could score A."
    - "A sentence of his that states determinism as his own view of events. That could raise B."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Alfred Binet.' Britannica Kids, Scholars. Born 8 July 1857, Nice. Died 18 October 1911, Paris. L'Étude expérimentale de l'intelligence, 1903. Scales with Théodore Simon, 1905-1911. https://kids.britannica.com/scholars/article/Alfred-Binet/79226"
    url: "https://kids.britannica.com/scholars/article/Alfred-Binet/79226"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. One source for the life facts, so those stay at 0.7."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Alfred Binet"
    citation: "Binet, Alfred. The Mind and the Brain. Book III, Chapter II, Spiritualism and Idealism. English text, Wikisource. https://en.wikisource.org/wiki/The_Mind_and_the_Brain/Book_III/Chapter_II"
    url: "https://en.wikisource.org/wiki/The_Mind_and_the_Brain/Book_III/Chapter_II"
    accessed: 2026-12-26
    reliability_note: "An English translation on Wikisource. Used for what the chapter says about spiritualism, and for what it does not say about God."
    source_quality: "unofficial web copy"
    used_for: [worldview, contribution]
  - id: S4
    type: primary
    kind: "published work by the subject"
    author: "Alfred Binet"
    citation: "Binet, Alfred. La Suggestibilité. Paris, 1900. Project Gutenberg eBook 11453. https://www.gutenberg.org/files/11453/11453-h/11453-h.htm"
    url: "https://www.gutenberg.org/files/11453/11453-h/11453-h.htm"
    accessed: 2026-12-31
    reliability_note: "His own book, French text on Project Gutenberg. Searched for Dieu and religion. Used for what the book does not say about God."
    source_quality: "unofficial web copy"
    used_for: [worldview]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Alfred Binet

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alfred Binet was born on 8 July 1857 in Nice and died on 18 October 1911 in Paris [S1]. The intelligence scales with Théodore Simon run from 1905 to 1911 [S1]. The Mind and the Brain rejects spiritualism and does not deny God [S2]. A is unknown. B is 3 at 0.5 from the work. He would not plot. The chart image was not redrawn.

## Life and work

Nice, the Salpêtrière, and the Sorbonne laboratory [S1].

## Contribution and impact

The span used is 1903 to 1911. The coarse band is 20c_early.

## Childhood and education

The household religion was not stated. The law career was abandoned in 1878 [S1].

## Adult working worldview

No sentence of his on God was read. A is unknown. The scales support B 3 at 0.5. He would not plot.

## Heritage (context only)

No heritage line was taken from the pages used.

## Timing

He was 46 in 1903 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work measures children's abilities [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. A sentence that states determinism as his own view.

## Research log

- 2026-12-31: Opened La Suggestibilité (1900) on Project Gutenberg. The word Dieu does not occur. A stays unknown.
- 2026-12-26: Read the Britannica Kids scholars article and Wikisource, The Mind and the Brain, Book III, Chapter II. The determinism paragraph was not scored as his view, because he says those objections are not from his point of view.
