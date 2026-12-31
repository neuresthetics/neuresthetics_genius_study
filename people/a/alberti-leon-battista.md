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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read a web text of I libri della famiglia. A speaker says a liar grows less afraid of God, and that children should be filled with reverence and fear of God. The book is a dialogue among family speakers. The sentence is not scored as his own voice (P42). A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article by Joan Kelly-Gadol. A UNKNOWN: holy orders are an office, and no sentence of his on God was opened. B UNKNOWN: perspective is a method, and no statement on whether events have exceptions was read. Would not plot. Draft, not reviewed."}

identity:
  id: alberti-leon-battista
  display_name: "Leon Battista Alberti"
  roster:
    canonical_name: "Leon Battista Alberti"
    rank: 341
    F: 2
    models: [Claude, Gemini]
    band: "extended (2)"
    status: core
    field: polymath
    field_bucket: polymath
  full_name: {value: "Leon Battista Alberti", certainty: 0.7, cites: [{source: S1, locator: "Leon Battista Alberti"}], how_known: "The Britannica Kids article. One source. The article says Leo or Leon was a name adopted in later life, and that he was called Battista."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases:
    - {name: "Battista", kind: other, cites: [{source: S1, locator: "Battista"}]}

basics:
  birth:
    date: {value: "1404-02-14", certainty: 0.7, cites: [{source: S1, locator: "Feb. 14, 1404"}], how_known: "The Britannica Kids article. One source."}
    place: {value: "Genoa", modern_name: "Genoa, Italy", polity_then: "Republic of Genoa", certainty: 0.7, cites: [{source: S1, locator: "Genoa"}], how_known: "The article. One source."}
  death:
    date: {value: "1472-04-25", certainty: 0.7, cites: [{source: S1, locator: "April 25, 1472"}], how_known: "The article. One source."}
    place: {value: "Rome", modern_name: "Rome, Italy", certainty: 0.7, cites: [{source: S1, locator: "Rome"}], how_known: "The article. One source."}
  first_lasting_contribution_year: {value: 1435, certainty: 0.7, cites: [{source: S1, locator: "1435"}], how_known: "The article says he wrote On Painting in 1435, and that it set forth the rules of perspective. Della famiglia was begun in 1432 and finished in 1444. The dated lasting work used is 1435."}
  era_bucket: {value: "1400 to 1599", certainty: 0.7, cites: [{source: S1, locator: "1435"}], how_known: "1435 is in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Genoa"}], how_known: "Italy is Southern Europe."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Florence"}, {source: S1, locator: "Rome"}], how_known: "Florence and Rome. Italy is Southern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [Latin, Italian], certainty: 0.7, cites: [{source: S1, locator: "Latin"}, {source: S1, locator: "vernacular"}], how_known: "The article names Latin treatises and vernacular dialogues."}
  occupations: {value: ["humanist", "architect", "writer", "papal secretary"], certainty: 0.7, cites: [{source: S1, locator: "humanist, architect"}], how_known: "The article."}

contribution:
  primary_domain: architecture
  era_bucket: medieval
  fields: {value: ["architecture", "perspective", "moral dialogue"], certainty: 0.7, cites: [{source: S1, locator: "1435"}, {source: S1, locator: "1468"}], how_known: "From On Painting in 1435 to De iciarchia in 1468. Every year of that window is before 1500, so the coarse band is medieval."}
  lasting_original_contributions:
    - {value: "On Painting, the rules of perspective", year: 1435, kind: work, lasting: "The article says the book set forth for the first time the rules for drawing a three-dimensional scene on a plane, and that the principles remain basic to perspective.", certainty: 0.7, cites: [{source: S1, locator: "1435"}], how_known: "The article. The book was not opened. He is not a scientist under P30: the listed work is a method of drawing."}
    - {value: "De re aedificatoria", year: 1452, kind: work, lasting: "The article says the treatise, dedicated in 1452, became a bible of Renaissance architecture.", certainty: 0.7, cites: [{source: S1, locator: "1452"}], how_known: "The article. The book was not opened."}
    - {value: "De iciarchia", year: 1468, kind: work, lasting: "The article calls it his final and finest dialogue, completed a few years before his death.", certainty: 0.7, cites: [{source: S1, locator: "1468"}], how_known: "The article."}
  evidence_of_impact:
    - {value: "The article says De re aedificatoria became a bible of Renaissance architecture.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "bible of Renaissance architecture"}], how_known: "The article."}
  major_works:
    - {value: "On Painting", year: 1435, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1435"}], how_known: "The article. Not opened."}
    - {value: "De re aedificatoria", year: 1452, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1452"}], how_known: "The article. Not opened."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Perspective and the architecture treatise are lasting original work. The article marks the standing.", certainty: 0.7, cites: [{source: S1, locator: "universal man"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The article does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father Lorenzo Alberti, managing the family's concerns in Genoa. Mother a Bolognese widow. Both sons were illegitimate. A Florentine stepmother was married in 1408.", role: parents, certainty: 0.7, cites: [{source: S1, locator: "Lorenzo"}], how_known: "The article."}
  household_circumstances: {value: "Born in Genoa while the Alberti were in exile from Florence. Raised in Venice.", certainty: 0.7, cites: [{source: S1, locator: "exile"}], how_known: "The article."}
  schooling:
    - {value: "Mathematical training from his father.", stage: home, certainty: 0.7, cites: [{source: S1, locator: "mathematical training"}], how_known: "The article."}
    - {value: "Boarding school in Padua from age 10 or 11.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "Padua"}], how_known: "The article."}
    - {value: "University of Bologna, doctorate in canon law, 1428.", stage: university, years: "to 1428", certainty: 0.7, cites: [{source: S1, locator: "1428"}], how_known: "The article."}
  early_mathematics: {value: "other", note: "The article says his father gave him mathematical training, and that mathematics led him into perspective. The level before 18 is not named.", certainty: 0.7, cites: [{source: S1, locator: "mathematical training"}], how_known: "The article."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "The later perspective work is adulthood."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events:
    - {value: "The father's death and the seizure of the legacy brought grief and impoverishment during the Bologna years.", certainty: 0.7, cites: [{source: S1, locator: "impoverishment"}], how_known: "The article."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1435-1468", certainty: 0.7, cites: [{source: S1, locator: "1435"}, {source: S1, locator: "1468"}], how_known: "From On Painting to De iciarchia. He died in 1472."}
  nominal_affiliations:
    - {value: "The article says he took holy orders, held the priory of Gangalandi, and later the rectory of Borgo San Lorenzo. It also says there is almost nothing in his later career to remind one that he was a churchman.", certainty: 0.7, cites: [{source: S1, locator: "holy orders"}], how_known: "The article. An office is not a confession."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not give a sentence of his on how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica Kids article. Holy orders are named. No sentence of his on God was opened. The books were not opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Holy orders and church benefices. An office is not a confession. Not scored."}
    - {code: CLASS_THEISM, reason: "Not stated on the page used."}
    - {code: DEISM, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Britannica Kids article. It does not give a sentence of his that says where God is, or that there is no God. I libri della famiglia has a speaker who says children should fear God. That is dialogue speech, not scored as his own voice (P42).", cites: [{source: S3, locator: "timore di Dio"}]}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist under P30: perspective is a method of drawing. No statement on whether events have exceptions was read. The books were not opened."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A, B, and the code stay unknown. Holy orders are an office. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "A Florentine merchant-banker family, in exile at his birth.", certainty: 0.7, cites: [{source: S1, locator: "Florence"}], how_known: "The article. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1435-1468", certainty: 0.7, cites: [{source: S1, locator: "1435"}, {source: S1, locator: "1468"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 31, certainty: 0.7, cites: [{source: S1, locator: "1404"}, {source: S1, locator: "1435"}], how_known: "1435 minus 1404, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work includes the rules of perspective.", certainty: 0.7, cites: [{source: S1, locator: "perspective"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "mathematical training"}], how_known: "The father taught mathematics in childhood. The perspective book is adulthood. Held at 0.5. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. Perspective with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "Holy orders are Lane A as an office. They are not a Lane B finding."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_catholic
    detail: "The article says he took holy orders and held church benefices. It does not quote a confession of his."
    cites: [{source: S1, locator: "holy orders"}]
  conformity_pressure:
    level: unknown
    evidence: "The article does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The office is stated. His own practice is not described beyond the article's remark that his interests were wholly secular."

institutions:
  - {value: "University of Bologna", role: "student, doctorate 1428", kind: university, years: "to 1428", certainty: 0.7, cites: [{source: S1, locator: "Bologna"}], how_known: "The article."}
  - {value: "Papal Chancery", role: "secretary by 1432, dismissed 1464", kind: "religious body", years: "1432-1464", certainty: 0.7, cites: [{source: S1, locator: "Papal Chancery"}], how_known: "The article."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 341"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on one Britannica article by Joan Kelly-Gadol."
    - "On Painting and De re aedificatoria were not opened."
    - "The contribution era_bucket is medieval because the dated window 1435-1468 ends before 1500."
  open_questions:
    - "A sentence of his on God. That could score A."
    - "Open De re aedificatoria for a sentence on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Joan Kelly-Gadol"
    citation: "Kelly-Gadol, Joan. 'Leon Battista Alberti.' Britannica Kids, Scholars. Born 14 February 1404, Genoa. Died 25 April 1472, Rome. On Painting, 1435. De re aedificatoria, dedicated 1452. De iciarchia, 1468. https://kids.britannica.com/scholars/article/Leon-Battista-Alberti/5446"
    url: "https://kids.britannica.com/scholars/article/Leon-Battista-Alberti/5446"
    accessed: 2026-12-26
    reliability_note: "A signed Britannica article. One source for the life facts, so those stay at 0.7. Used for the life and the work. Not used for a worldview score."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions, religion_conformity]
  - id: S2
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Leon Battista Alberti"
    citation: "Alberti, Leon Battista. I libri della famiglia. Web text. https://www.filosofico.net/albertifamiglia4libri.htm"
    url: "https://www.filosofico.net/albertifamiglia4libri.htm"
    accessed: 2026-12-31
    reliability_note: "A web text of the dialogue. The scholarly edition was not opened. Dialogue speech is not scored as his own voice (P42)."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Leon Battista Alberti

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Leon Battista Alberti was born on 14 February 1404 in Genoa and died on 25 April 1472 in Rome [S1]. On Painting is 1435 [S1]. No sentence of his on God was opened. A is unknown. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Genoa, Venice, Padua, Bologna, Florence, and Rome [S1].

## Contribution and impact

The span used is 1435 to 1468. The coarse band is medieval, because the window ends before 1500.

## Childhood and education

Exile, Venice, Padua, and Bologna [S1]. The household religion was not stated.

## Adult working worldview

Holy orders are named [S1]. No sentence of his on God was opened. A is unknown. B is unknown. He would not plot.

## Heritage (context only)

The Florentine family is context only [S1].

## Timing

He was 31 in 1435 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work includes perspective [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. De re aedificatoria.

## Research log

- 2026-12-26: Read the Britannica Kids scholars article by Joan Kelly-Gadol. The books were not opened.
- 2026-12-31: Read a web text of I libri della famiglia. The fear-of-God sentence is dialogue speech. A stays UNKNOWN.
