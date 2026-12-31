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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Diogenes Laertius 7.134 in Greek and in the Hicks translation. Diogenes says the Stoics hold two principles, matter and the reason in it, which is God, and that Zeno laid this down in On Existence. The opening is the school's doctrine. The book does not survive. A and B stay below the bar (P42). Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Encyclopedia.com article by David Furley and the Britannica Kids scholars article on Stoicism by Jason Lewis Saunders. A and B stay BELOW_THRESHOLD: no writing of his survives, and Furley says the contributions of Zeno, Cleanthes, and Chrysippus are hard to disentangle (P42). Would not plot. Draft, not reviewed."}

identity:
  id: zeno-of-citium
  display_name: "Zeno of Citium"
  roster:
    canonical_name: "Zeno of Citium"
    rank: 411
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Zeno of Citium", certainty: 0.7, cites: [{source: S1, locator: "Zeno of Citium"}], how_known: "The Encyclopedia.com article by David Furley. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. The Greek form was not opened."}
  aliases:
    - {name: "Zeno the Phoenician", kind: other, cites: [{source: S1, locator: "the Phoneician"}]}

basics:
  birth:
    date: {value: "-335", certainty: 0.5, cites: [{source: S1, locator: "ca. 335 b.c."}], how_known: "Furley gives about 335 BC. Held at 0.5 because the year is approximate."}
    place: {value: "Citium, Cyprus", modern_name: "Larnaca, Cyprus", polity_then: "Citium", certainty: 0.7, cites: [{source: S1, locator: "Citium, Cyprus"}], how_known: "Furley. One source."}
  death:
    date: {value: "-263", certainty: 0.7, cites: [{source: S1, locator: "263 b.c."}], how_known: "Furley. One source."}
    place: {value: "Athens", modern_name: "Athens, Greece", polity_then: "Athens", certainty: 0.7, cites: [{source: S1, locator: "d. Athens"}], how_known: "Furley. One source."}
  first_lasting_contribution_year: {value: -300, certainty: 0.5, cites: [{source: S1, locator: "about 300 b.c."}], how_known: "Furley says he established his own school about 300 BC. The year is held at 0.5 because it is approximate, and because the school is the dated public start of the lasting teaching."}
  era_bucket: {value: "-500 to 499", certainty: 0.5, cites: [{source: S1, locator: "about 300 b.c."}], how_known: "About 300 BC is in this bucket (P2). Held at 0.5 with the year."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Cyprus"}], how_known: "Cyprus is Middle East and North Africa."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Athens"}], how_known: "Athens. Greece is Southern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "his"}], how_known: "The article uses his."}
  languages_of_work: {value: ["Ancient Greek"], certainty: 0.7, cites: [{source: S1, locator: "Greek"}], how_known: "Furley says his education was Greek and he taught in Athens."}
  occupations: {value: ["philosopher", "teacher"], certainty: 0.7, cites: [{source: S1, locator: "Philosophy"}], how_known: "The article."}

contribution:
  primary_domain: philosophy
  era_bucket: ancient
  fields: {value: ["Stoicism", "ethics", "physics", "logic"], certainty: 0.5, cites: [{source: S1, locator: "about 300 b.c."}, {source: S1, locator: "263 b.c."}], how_known: "From the school about 300 BC to his death in 263 BC. The start year is held at 0.5. The coarse band is ancient."}
  lasting_original_contributions:
    - {value: "The founding of the Stoic school, with philosophy divided into logic, physics, and ethics", year: -300, kind: institution, lasting: "Saunders says later Stoics expanded rather than radically changed the views of the founder, and that Stoicism was the most influential of the schools through the first two centuries CE.", certainty: 0.5, cites: [{source: S2, locator: "founder, Zeno of Citium"}, {source: S1, locator: "about 300 b.c."}], how_known: "The two articles. The year is held at 0.5."}
  evidence_of_impact:
    - {value: "Saunders says Stoicism was the most influential of the schools from its founding through the first two centuries CE.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S2, locator: "most influential of the schools"}], how_known: "The Britannica article."}
  major_works:
    - {value: "Writings named by later sources, including the Republic; none survives complete", kind: book, certainty: 0.7, cites: [{source: S1, locator: "no complete work by Zeno"}], how_known: "Furley."}
  honours:
    - {value: "Public honors by the Athenians at the end of his life", certainty: 0.7, cites: [{source: S1, locator: "public honors"}], how_known: "Furley."}
  definition_fit: {value: "clearly meets", rationale: "The founding of Stoicism is lasting original work. The articles mark the later influence.", certainty: 0.7, cites: [{source: S2, locator: "most influential"}], how_known: "The articles."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "His father was a merchant called Mnaseas.", certainty: 0.7, cites: [{source: S1, locator: "Mnaseas"}], how_known: "Furley."}
  household_circumstances: {value: "Cyprus was colonized by Greeks and had many Phoenician inhabitants. Furley says Zeno is commonly called the Phoenician by ancient writers.", certainty: 0.7, cites: [{source: S1, locator: "Phoenician"}], how_known: "Furley."}
  schooling:
    - {value: "Studied in Athens with Polemo, Stilpo, and Crates.", stage: other, certainty: 0.7, cites: [{source: S1, locator: "Polemo"}], how_known: "Furley."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "Crates the Cynic, named as one of his teachers.", certainty: 0.7, cites: [{source: S1, locator: "Crates the Cynic"}], how_known: "Furley."}
  languages_in_childhood: {value: UNKNOWN, how_known: "Furley says his education was Greek. The childhood languages are not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "-300 to -263", certainty: 0.5, cites: [{source: S1, locator: "about 300 b.c."}, {source: S1, locator: "263 b.c."}], how_known: "From the school to his death. The start year is held at 0.5."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "No surviving sentence of his on how physics stands to the gods was opened."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Checked Furley's Encyclopedia.com article and Saunders's Britannica article on Stoicism. Both describe Stoic doctrine. Furley says no complete writing of Zeno survives, and that the contributions of Zeno, Cleanthes, and Chrysippus are hard to disentangle. A school summary is not scored as his code (P42).", note: "STOIC is the lead, and it is not scored."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: STOIC, reason: "The school he founded. Not scored, because no writing of his survives and the school doctrine is not disentangled."}
    - {code: PANT, reason: "Against scoring: the identification of God with the cosmos is reported of the Stoics, not opened in his words."}
    - {code: CYNIC, reason: "His first book is described as Cynic in inspiration. Not the working code."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "Saunders attributes to Zeno the doctrine that the fundamental substance is a divine fire, with reason inherent in matter. Furley says the active elements are referred to as God by the Stoics, and that the individual contributions are hard to disentangle. Diogenes 7.134 says the Stoics identify the active principle with God, and that Zeno laid the doctrine down in On Existence. The book does not survive. The evidence stays below the bar (P42).", note: "The report is Diogenes's, not a surviving sentence of Zeno's.", cites: [{source: S4, locator: "τὸν θεόν"}]}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). Saunders attributes to Zeno a belief in fated causality that necessarily binds all things. That is a reconstruction of the founder, and Furley does not disentangle it from later Stoics. No sentence of his was opened. The evidence stays below the bar (P42).", note: "The fate doctrine is the passage checked."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence of his on reward or punishment was opened."}
    D_authority: {value: UNKNOWN, how_known: "No sentence of his ranking revelation against observation was opened."}
    E_scope: {value: UNKNOWN, how_known: "Nothing opened on whether one order covers every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A and B stay below the bar, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A, B, and the code stay below the bar. No writing of his survives, and the school doctrine is not disentangled (P42). He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Furley says ancient writers commonly call him the Phoenician, and that his education was Greek.", certainty: 0.7, cites: [{source: S1, locator: "Phoneician"}], how_known: "Furley. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "-300 to -263", certainty: 0.5, cites: [{source: S1, locator: "about 300 b.c."}, {source: S1, locator: "263 b.c."}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 35, certainty: 0.5, cites: [{source: S1, locator: "ca. 335"}, {source: S1, locator: "about 300"}], how_known: "About 300 BC minus about 335 BC. Held at 0.5 because both years are approximate."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B stay below the bar.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "Stoic doctrine is described. No writing of his was opened.", certainty: 0.7, cites: [{source: S1, locator: "no complete writings"}], how_known: "Furley."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The lasting work is a school and a lost set of books. No geometric construction of his was read.", certainty: 0.5, cites: [{source: S1, locator: "school"}], how_known: "Furley. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "The school is said to identify God with the cosmos. That identification was not opened in his words.", certainty: 0.5, cites: [{source: S1, locator: "God"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A founder whose axes stay below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The school is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages read describe Stoic doctrine. They do not record a civic cult he stated in his own words."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his Athens."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "The Stoic school at the Stoa Poikile, Athens", role: "founder and teacher", kind: other, years: "from about 300 BC", certainty: 0.5, cites: [{source: S1, locator: "Stoa Poikile"}], how_known: "Furley. The start year is held at 0.5."}
collaborators:
  - {value: "Cleanthes of Assos, his successor", relation: "student or assistant", certainty: 0.7, cites: [{source: S1, locator: "Cleanthes"}], how_known: "Furley. No roster id was checked."}
  - {value: "Crates the Cynic, teacher", relation: teacher, certainty: 0.7, cites: [{source: S1, locator: "Crates the Cynic"}], how_known: "Furley. No roster id was checked."}
  - {value: "Polemo, head of the Academy, teacher", relation: teacher, certainty: 0.7, cites: [{source: S1, locator: "Polemo"}], how_known: "Furley. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 411"}], how_known: "The study roster."}
  controversies:
    - {value: "Furley says the individual contributions of Zeno, Cleanthes, and Chrysippus are hard to disentangle, because no complete writings survive.", certainty: 0.7, cites: [{source: S1, locator: "hard to disentangle"}], how_known: "Furley."}
  data_quality_flags:
    - "Life facts rest on Furley's Encyclopedia.com article, with the school doctrine from Saunders."
    - "The birth year is approximate and held at 0.5."
    - "No writing of his survives."
    - "The school doctrine was not scored as his own words (P42)."
  open_questions:
    - "A fragment attributed to Zeno by scholarly agreement, opened in a scholarly edition. That could score A or B."
    - "Whether the school year about 300 BC can be fixed more tightly."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "David Furley"
    citation: "Furley, David. 'Zeno of Citium.' Encyclopedia.com. Born Citium, Cyprus, about 335 BC. Died Athens, 263 BC. School about 300 BC. https://www.encyclopedia.com/people/philosophy-and-religion/philosophy-biographies/zeno-citium"
    url: "https://www.encyclopedia.com/people/philosophy-and-religion/philosophy-biographies/zeno-citium"
    accessed: 2026-12-26
    reliability_note: "A signed reference article. One source for the life facts. The birth year stays at 0.5 because it is approximate. Used for the life. Not used as his own words."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions, collaborators, heritage, review]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Jason Lewis Saunders"
    citation: "Saunders, Jason Lewis. 'Stoicism.' Britannica Kids, Scholars. Zeno of Citium as founder. Divine fire. Fated causality. https://kids.britannica.com/scholars/article/Stoicism/108675"
    url: "https://kids.britannica.com/scholars/article/Stoicism/108675"
    accessed: 2026-12-26
    reliability_note: "A signed Britannica article on the school. Used for the lasting influence and for the doctrines attributed to the founder. Not used as his own words (P42)."
    source_quality: "reference entry"
    used_for: [contribution, worldview]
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
  - id: S4
    type: secondary
    kind: other
    author: "Diogenes Laertius"
    citation: "Diogenes Laertius. Lives of Eminent Philosophers 7.134. Greek and English on https://laertius.humanisticadigitalia.eu/section/7.1.134"
    url: "https://laertius.humanisticadigitalia.eu/section/7.1.134"
    accessed: 2026-12-31
    reliability_note: "A later report of Stoic doctrine, naming Zeno's lost treatise. Not his surviving words. Not used to score an axis (P42)."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Zeno of Citium

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Zeno of Citium was born about 335 BC in Citium and died in 263 BC in Athens [S1]. He founded the Stoic school about 300 BC [S1]. No writing of his survives [S1]. A and B stay below the bar. He would not plot. The chart image was not redrawn.

## Life and work

Citium, Athens, and the Stoa Poikile [S1].

## Contribution and impact

The span used runs from the school about 300 BC to his death in 263 BC. The coarse band is ancient.

## Childhood and education

His father was the merchant Mnaseas. He studied in Athens with Polemo, Stilpo, and Crates [S1].

## Adult working worldview

Stoic doctrine is described, and no writing of his was opened. A and B stay below the bar. He would not plot.

## Heritage (context only)

Furley says ancient writers commonly call him the Phoenician [S1]. Context only.

## Timing

The age at the first lasting work is held at 0.5. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is a school [S1]. No circle was scored. Belief, not a finding.

## Open questions

A fragment attributed to him by scholarly agreement. A tighter date for the school.

## Research log

- 2026-12-26: Read Furley's Encyclopedia.com article and Saunders's Britannica article on Stoicism. No fragment was opened.
- 2026-12-31: Read Diogenes 7.134. School doctrine, book lost. A and B stay below the bar.
