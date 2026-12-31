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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Wikisource translation of The Narrow Road of Oku. At Nikkō he wonders what kind of Buddha has appeared to protect poor pilgrims. At Shiogama he is impressed that shrines hold the miraculous manifestations of the gods. Those sentences name Buddha and the gods. They do not say where either is. The haiku were not scored. A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Poetry Foundation, the Academy of American Poets, and Britannica Kids. A UNKNOWN: no prose sentence of his on God was opened, and the haiku were not scored. B UNKNOWN: the listed work is poetry. Would not plot. Draft, not reviewed."}

identity:
  id: basho
  display_name: "Basho"
  roster:
    canonical_name: "Basho"
    rank: 505
    F: 1
    models: [Gemini]
    band: "single-source (1)"
    status: core
    field: poetry
    field_bucket: literature
  full_name: {value: "Matsuo Basho", certainty: 1.0, cites: [{source: S2, locator: "Matsuo Basho"}, {source: S3, locator: "Matsuo Basho"}], how_known: "The Academy of American Poets and Britannica Kids agree."}
  native_name: {value: UNKNOWN, how_known: "The Japanese printing was not opened."}
  aliases:
    - {name: "Matsuo Munefusa", kind: other, cites: [{source: S3, locator: "Matsuo Munefusa"}]}
    - {name: "Matsuo Kinsaku", kind: other, cites: [{source: S1, locator: "Matsuo Kinsaku"}]}

basics:
  birth:
    date: {value: "1644", certainty: 1.0, cites: [{source: S1, locator: "1644"}, {source: S2, locator: "1644"}, {source: S3, locator: "1644"}], how_known: "The three pages agree on the year. No day was used."}
    place: {value: "Ueno, Iga province, Japan", modern_name: "Iga, Mie, Japan", polity_then: "Tokugawa Japan", certainty: 0.5, cites: [{source: S2, locator: "Ueno, Japan"}, {source: S3, locator: "Ueno, Iga province"}, {source: S1, locator: "near Kyoto"}], how_known: "The Academy and Britannica Kids say Ueno. The Poetry Foundation says near Kyoto. Held at 0.5.", alternatives: [{value: "near Kyoto", cites: [{source: S1, locator: "near Kyoto"}], note: "The Poetry Foundation."}]}
  death:
    date: {value: "1694-11-28", certainty: 1.0, cites: [{source: S2, locator: "November 28, 1694"}, {source: S3, locator: "Nov. 28, 1694"}], how_known: "The Academy and Britannica Kids agree. The Poetry Foundation gives the year only."}
    place: {value: "Osaka", modern_name: "Osaka, Japan", certainty: 1.0, cites: [{source: S2, locator: "Osaka"}, {source: S3, locator: "Osaka"}], how_known: "The Academy and Britannica Kids agree."}
  first_lasting_contribution_year: {value: 1672, certainty: 0.7, cites: [{source: S2, locator: "1672"}], how_known: "The Seashell Game, 1672. The Academy of American Poets. One source. The Poetry Foundation also names the book. The book was not opened."}
  era_bucket: {value: "1600 to 1749", certainty: 0.7, cites: [{source: S2, locator: "1672"}], how_known: "1672 is in this bucket (P2)."}
  region_of_birth: {value: "East Asia", certainty: 1.0, cites: [{source: S2, locator: "Japan"}, {source: S3, locator: "Japan"}], how_known: "Japan is East Asia in regions.csv."}
  region_of_work: {value: "East Asia", certainty: 0.7, cites: [{source: S1, locator: "Edo"}], how_known: "The working life is in Japan. Japan is East Asia."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "his"}], how_known: "The Poetry Foundation uses his."}
  languages_of_work: {value: [Japanese], certainty: 0.5, cites: [{source: S3, locator: "Japanese literature"}], how_known: "The works named are Japanese. Held at 0.5."}
  occupations: {value: ["poet"], certainty: 0.7, cites: [{source: S3, locator: "haiku poet"}], how_known: "Britannica Kids."}

contribution:
  primary_domain: literature
  era_bucket: early_modern
  fields: {value: ["haiku", "haibun", "renga"], certainty: 0.7, cites: [{source: S2, locator: "1672"}, {source: S3, locator: "1694"}], how_known: "From The Seashell Game to Oku no Hosomichi. The window 1672-1694 sits in early_modern."}
  lasting_original_contributions:
    - {value: "Kai Oi, The Seashell Game", year: 1672, kind: work, lasting: "The Academy and the Poetry Foundation name the book.", certainty: 1.0, cites: [{source: S1, locator: "1672"}, {source: S2, locator: "1672"}], how_known: "The Poetry Foundation and the Academy. The book was not opened."}
    - {value: "Oku no Hosomichi, The Narrow Road to the Deep North", year: 1694, kind: work, lasting: "Britannica Kids calls it one of the loveliest works of Japanese literature. The Academy dates the travel book 1694.", certainty: 1.0, cites: [{source: S2, locator: "1694"}, {source: S3, locator: "1694"}], how_known: "The Academy and Britannica Kids. The Poetry Foundation says it was first published in 1702. The 1694 date is the composition year those two pages use."}
  evidence_of_impact:
    - {value: "Britannica Kids calls him the supreme Japanese haiku poet.", kind: other, certainty: 0.7, cites: [{source: S3, locator: "supreme Japanese haiku poet"}], how_known: "Britannica Kids."}
  major_works:
    - {value: "The Seashell Game", year: 1672, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1672"}, {source: S2, locator: "1672"}], how_known: "The Poetry Foundation and the Academy."}
    - {value: "The Narrow Road to the Deep North", year: 1694, kind: book, certainty: 1.0, cites: [{source: S2, locator: "1694"}, {source: S3, locator: "1694"}], how_known: "The Academy and Britannica Kids."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The haiku and Oku no Hosomichi are lasting original work.", certainty: 0.7, cites: [{source: S3, locator: "accepted medium"}], how_known: "Britannica Kids."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: "The Academy says he was born to a family of samurai descent. The Poetry Foundation says a minor samurai and his wife.", certainty: 0.5, cites: [{source: S1, locator: "minor samurai"}, {source: S2, locator: "samurai descent"}], how_known: "The two pages are close and not identical. Held at 0.5."}
  schooling:
    - {value: "Service to Todo Yoshitada, and poetry with him. After Yoshitada's death in 1666 he left that service.", stage: other, years: "to 1666", certainty: 1.0, cites: [{source: S2, locator: "1666"}, {source: S3, locator: "1666"}], how_known: "The Academy and Britannica Kids."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "Todo Yoshitada.", certainty: 0.7, cites: [{source: S2, locator: "Todo Yoshitada"}], how_known: "The Academy."}
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1672-1694", certainty: 0.7, cites: [{source: S2, locator: "1672"}, {source: S3, locator: "1694"}], how_known: "From The Seashell Game to Oku no Hosomichi."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a prose sentence of his on how poetry stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Britannica Kids says he studied Zen philosophy. That is a scholar's sentence about study, not a confession of his that was opened. The haiku were not scored (P42)."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: BUDDH, reason: "The study of Zen is reported. His own confession was not opened. Not scored."}
    - {code: TAO, reason: "The Poetry Foundation says he studied Taoism. Not scored."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "No prose sentence of his on where God is, or on a Buddha, was opened. The haiku quoted by Britannica Kids were not scored, because a poem's speaker is not scored as the person's own voice without that check (P42)."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are poetry. He is not a scientist under P30. No prose sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No prose sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. The haiku were not scored. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Japanese, of samurai descent.", certainty: 0.7, cites: [{source: S2, locator: "samurai descent"}], how_known: "The Academy. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1672-1694", certainty: 0.7, cites: [{source: S2, locator: "1672"}, {source: S3, locator: "1694"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 28, certainty: 0.7, cites: [{source: S2, locator: "1644"}, {source: S2, locator: "1672"}], how_known: "1672 minus 1644. The birth day is not in the file."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S3, locator: "Basho"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No prose sentence of his on God or a Buddha was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The listed work is poetry. No geometric form of nature was read.", certainty: 0.5, cites: [{source: S3, locator: "haiku"}], how_known: "Britannica Kids. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S3, locator: "Basho"}], how_known: "The pages read. Lane B only."}
  circle_present: {value: "unclear", rationale: "No prose sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S3, locator: "Basho"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A poet with A and B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The poems are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation in his own words."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 505"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth place differs between Ueno and near Kyoto."
    - "The Japanese name was not opened."
  open_questions:
    - "A prose sentence of his on a Buddha or on God. That could score A."

sources:
  - id: S1
    type: secondary
    kind: other
    author: "Poetry Foundation"
    citation: "Poetry Foundation. Basho, 1644-1694. Born Matsuo Kinsaku near Kyoto. Seashell Game, 1672. Studied Chinese poetry and Taoism, and later Zen. Oku no Hosomichi. https://www.poetryfoundation.org/poets/basho"
    url: "https://www.poetryfoundation.org/poets/basho"
    accessed: 2026-12-26
    reliability_note: "The Poetry Foundation biography. Used for the life and the books. The Zen sentence is a scholar's report, not a scored confession."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood]
  - id: S2
    type: secondary
    kind: other
    author: "Academy of American Poets"
    citation: "Academy of American Poets. Matsuo Basho. Born in Ueno, Japan, in 1644. Todo Yoshitada. Death of Yoshitada, 1666. The Seashell Game, 1672. The Narrow Road to the Deep North, 1694. Died in Osaka on 28 November 1694. https://poets.org/poet/matsuo-basho"
    url: "https://poets.org/poet/matsuo-basho"
    accessed: 2026-12-26
    reliability_note: "The Academy biography. Used for the dates, the birth place, and the books."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, heritage]
  - id: S3
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Britannica Kids. Basho, Matsuo Basho, pseudonym of Matsuo Munefusa. Born 1644, Ueno, Iga province. Died 28 November 1694, Osaka. Oku no hosomichi, 1694. He studied Zen philosophy. https://kids.britannica.com/scholars/article/Basho/13602"
    url: "https://kids.britannica.com/scholars/article/Bash%C5%8D/13602"
    accessed: 2026-12-26
    reliability_note: "An unsigned Britannica Kids entry. Used for the dates and the books. The Zen sentence was not used to score A. P45 is for system records; this person file uses the page only for life facts that other pages also give, except the Zen study, which is noted and not scored."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood]
  - id: S4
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

# Basho

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Matsuo Basho was born in 1644 and died in Osaka on 28 November 1694 [S2][S3]. The Seashell Game is 1672 [S1][S2]. Oku no Hosomichi is 1694 [S2][S3]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Ueno, Edo, and the journeys [S1][S2][S3].

## Contribution and impact

The span used is 1672-1694.

## Childhood and education

A samurai household, and service to Todo Yoshitada [S1][S2].

## Adult working worldview

No prose sentence of his on God was opened. The haiku were not scored. A and B are unknown. He would not plot.

## Heritage (context only)

Japanese, of samurai descent [S2].

## Timing

The age at the first lasting work is 28. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The listed work is poetry [S3]. No circle was scored. Belief, not a finding.

## Open questions

A prose sentence on a Buddha or on God.

## Research log

- 2026-12-26: Read the Poetry Foundation, the Academy of American Poets, and Britannica Kids.
- 2026-12-31: Read the Wikisource Narrow Road. Buddha and the gods are named. A stays UNKNOWN.
