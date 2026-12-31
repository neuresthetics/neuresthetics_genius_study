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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read a teaching page of the fragments. Simplicius reports the apeiron and quotes the penalty sentence. Aristotle says the boundless surrounds and guides all things, and that this is the divine. Those are later reports (P42). A stays UNKNOWN. B stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article by James Evans. A UNKNOWN: the apeiron is not a locus of God in a sentence of his that was opened. B BELOW_THRESHOLD: the cosmology is known from later summaries, and the one fragment was not opened in Greek (P42). Would not plot. Draft, not reviewed."}

identity:
  id: anaximander
  display_name: "Anaximander"
  roster:
    canonical_name: "Anaximander"
    rank: 242
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Anaximander of Miletus", certainty: 0.7, cites: [{source: S1, locator: "Miletus"}], how_known: "The Britannica Kids scholars article. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English. The Greek form was not opened."}
  aliases: []

basics:
  birth:
    date: {value: "-610", certainty: 0.7, cites: [{source: S1, locator: "born 610 bce"}], how_known: "The article. One source."}
    place: {value: "Miletus", modern_name: "Miletus, Turkey", polity_then: "Ionia", certainty: 0.7, cites: [{source: S1, locator: "Miletus"}], how_known: "The article. One source. The polity is held with the place."}
  death:
    date: {value: "-546", certainty: 0.7, cites: [{source: S1, locator: "died 546 bce"}], how_known: "The article. One source."}
    place: {value: UNKNOWN, how_known: "The article does not name the place of death."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "The article dates the life and does not date the book. A floruit is not a composition year."}
  era_bucket: {value: UNKNOWN, how_known: "The first lasting year is UNKNOWN, so the fine bucket is not set."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "now in Turkey"}], how_known: "Miletus is in modern Turkey. Turkey is Middle East and North Africa."}
  region_of_work: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Miletus"}], how_known: "Miletus. The article also places a gnomon at Sparta."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: ["Ancient Greek"], certainty: 0.5, cites: [{source: S1, locator: "Greek philosopher"}], how_known: "Inferred from the Greek setting. The article does not name the language of the lost book."}
  occupations: {value: ["philosopher"], certainty: 0.7, cites: [{source: S1, locator: "Greek philosopher"}], how_known: "The article."}

contribution:
  primary_domain: philosophy
  era_bucket: ancient
  fields: {value: ["cosmology", "astronomy", "geography"], certainty: 0.7, cites: [{source: S1, locator: "cosmology"}], how_known: "The article. The dated window used for the coarse band is adult life, because the book is undated. The coarse band is ancient."}
  lasting_original_contributions:
    - {value: "A cosmology that derives the world from the apeiron, with a cylindrical earth and fiery rings for the sun and moon", year: UNKNOWN, kind: theory, lasting: "The article says he was the first to develop a cosmology, and that his effort to provide a rational explanation of the world had a lasting influence.", certainty: 0.7, cites: [{source: S1, locator: "first to develop a cosmology"}], how_known: "The article. The book is undated."}
    - {value: "A map of the known world, later corrected by Hecataeus", year: UNKNOWN, kind: work, lasting: "The article says he drew a map of the known world.", certainty: 0.7, cites: [{source: S1, locator: "map of the known world"}], how_known: "The article. Undated."}
  evidence_of_impact:
    - {value: "The article says his effort to provide a rational explanation of the world had a lasting influence.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "lasting influence"}], how_known: "The article."}
  major_works:
    - {value: "A book on astronomy, geography, and the nature of things, of which a short fragment survives", kind: book, certainty: 0.7, cites: [{source: S1, locator: "short fragment"}], how_known: "The article. Undated. The fragment was not opened in Greek."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The cosmology is lasting original work. The article marks the later influence.", certainty: 0.7, cites: [{source: S1, locator: "lasting influence"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The article does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The article does not describe the household."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "Said to have been a pupil or associate of Thales.", certainty: 0.5, cites: [{source: S1, locator: "pupil or associate of"}], how_known: "The article hedges the relation. Held at 0.5."}
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "The lasting contributions are undated, so the span is not set."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not quote a sentence of his on how the account of nature stands to the gods."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica Kids scholars article by James Evans. It reconstructs the cosmology from later writers. A later writer's summary is reported speech (P42). No confession of his was opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: HELLEN, reason: "The article calls him a Greek philosopher. That is not a scored system."}
    - {code: PANT, reason: "Against: the apeiron is not identified with God in a sentence of his that was opened."}
    - {code: ATHE, reason: "The article says Thales had dispensed with divine explanations. That is the article's comparison, not a denial of his."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Britannica Kids scholars article. It does not quote a sentence of his that says where God is, or that there is no God. The apeiron is described as the originating stuff. Aristotle's sentence that the boundless is the divine is a later report (P42). That is not a locus score.", cites: [{source: S3, locator: "this is the divine"}]}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). The article reconstructs natural causes for wind, rain, lightning, eclipses, and the origin of living things, and it quotes a figurative line about penalty and the disposition of time. Those reconstructions rest on later summaries, which are reported speech (P42). The fragment was not opened in Greek. The evidence is present and stays below the bar.", note: "A reading of the opened fragment, if scholars agree it is his, could score B."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "The article quotes a line about penalty and retribution according to the disposition of time. The article calls the wording figurative. The fragment was not opened. Not scored."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "all existing things must pay penalty and retribution to one another for their injustice, according to the disposition of time"
      cites: [{source: S1, locator: "disposition of time"}]
      context: "The Britannica article's English of the surviving fragment, which the article calls figurative."
      axes: [B_cause, C_ledger]
      kind: "written profession (public)"
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "Read in the article's English. The Greek was not opened. Not scored, because the quotation boundary and the sense are disputed in the scholarship the article does not settle."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. Coder's call: B stays below the bar, because the cosmology is known from later summaries (P42). He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The article calls him a Greek philosopher of Miletus.", certainty: 0.7, cites: [{source: S1, locator: "Greek philosopher"}], how_known: "The article. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "The lasting contributions are undated."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The first lasting year is UNKNOWN."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown and B stays below the bar.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was opened. The cosmology is known from later summaries.", certainty: 0.7, cites: [{source: S1, locator: "later Greek writers"}], how_known: "The article."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work places the earth as a cylinder and the sun and moon as rings.", certainty: 0.7, cites: [{source: S1, locator: "hollow rings"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The article does not say when the form was acquired. Lane B only."}
  circle_present: {value: "unclear", rationale: "No opened sentence of his identifies a God with the world, or denies one.", certainty: 0.5, cites: [{source: S1, locator: "apeiron"}], how_known: "The article. Lane B only."}
  reading: "Lane B, as belief, not a finding. A cosmology with A unknown and B below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The rings and the cylinder are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Britannica Kids scholars article does not state an adult religious affiliation of his."
  conformity_pressure:
    level: unknown
    evidence: "The article does not document a sanction for religious dissent in Miletus."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions: []
collaborators:
  - {value: "Thales of Miletus, named as pupil or associate", relation: "influenced by", certainty: 0.5, cites: [{source: S1, locator: "Thales of Miletus"}], how_known: "The article hedges the relation. Held at 0.5. Thales is on the roster; the file was not required for this draft."}
  - {value: "Hecataeus, who later corrected the map", relation: influenced, certainty: 0.7, cites: [{source: S1, locator: "Hecataeus"}], how_known: "The article. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 242"}], how_known: "The study roster. The roster note records a field tie: one model listed philosophy-science, and the philosophy identification is the one used here."}
  controversies:
    - {value: "The article says reconstructions rest on later writers, because only a short fragment survives.", certainty: 0.7, cites: [{source: S1, locator: "short fragment"}], how_known: "The article."}
  data_quality_flags:
    - "Life facts rest on one Britannica scholars article by James Evans."
    - "The surviving fragment was not opened in Greek."
    - "The cosmology is known from later summaries (P42)."
    - "The book is undated, so the span and the fine era bucket stay UNKNOWN."
  open_questions:
    - "The fragment, opened in a scholarly edition, if it settles B or C."
    - "A sentence of his on the gods. That could score A."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "James Evans"
    citation: "Evans, James. 'Anaximander.' Britannica Kids, Scholars. Born 610 BCE, Miletus. Died 546 BCE. Cosmology from the apeiron. https://kids.britannica.com/scholars/article/Anaximander/7394"
    url: "https://kids.britannica.com/scholars/article/Anaximander/7394"
    accessed: 2026-12-26
    reliability_note: "A signed Britannica article. One source for the life facts, so those stay at 0.7. Used for the life and the work. The cosmology summary is not used as his own words (P42)."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, timing, collaborators, heritage]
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
    type: secondary
    kind: other
    author: "Keith Dickson, teaching page"
    citation: "Dickson, Keith. 'Anaximander.' Teaching page with fragments from Simplicius, Aristotle, Hippolytus, and Aetius. https://web.ics.purdue.edu/~kdickson/anaximander.html"
    url: "https://web.ics.purdue.edu/~kdickson/anaximander.html"
    accessed: 2026-12-31
    reliability_note: "A teaching translation of later reports. Not his surviving book. Not used to score an axis (P42)."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Anaximander

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Anaximander was born in 610 BCE at Miletus and died in 546 BCE [S1]. He is credited with the first Greek cosmology, derived from the apeiron [S1]. Only a short fragment survives, and the rest is known from later writers [S1]. A is unknown. B stays below the bar. He would not plot. The chart image was not redrawn.

## Life and work

Miletus, a gnomon at Sparta, and a map of the known world [S1].

## Contribution and impact

The lasting work is the cosmology and the map. Both are undated. The coarse band is ancient.

## Childhood and education

The article does not describe the household. It says he was a pupil or associate of Thales [S1].

## Adult working worldview

No sentence of his on God was opened. A is unknown. The cosmology is known from later summaries. B stays below the bar. He would not plot.

## Heritage (context only)

The article calls him a Greek philosopher of Miletus [S1]. Context only.

## Timing

The first lasting year is unknown. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work uses a cylinder and rings [S1]. No circle was scored. Belief, not a finding.

## Open questions

The fragment, opened in a scholarly edition. A sentence of his on the gods.

## Research log

- 2026-12-26: Read the Britannica Kids scholars article by James Evans. The Greek fragment was not opened.
- 2026-12-31: Read a teaching page of the fragments. Later reports. A stays UNKNOWN. B stays below the bar.
