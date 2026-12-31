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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read De natura deorum 3.95 in the Plasberg Latin. He says that to Velleius Cotta's speech seemed truer, and that to him Balbus's speech seemed nearer to a likeness of the truth. That prefers one speech. It does not say where God is. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica scholars and the 1911 Britannica. At the end of De natura deorum he says Balbus's speech seemed nearer to a likeness of the truth. That prefers one speech. It does not place a God. A stays below the bar. B stays unknown. Would not plot. Draft, not reviewed."}

identity:
  id: cicero
  display_name: "Cicero"
  roster:
    canonical_name: "Cicero"
    rank: 267
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Marcus Tullius Cicero", certainty: 1.0, cites: [{source: S1, locator: "Marcus Tullius Cicero"}, {source: S2, locator: "Marcus Tullius Cicero"}], how_known: "Both pages."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the Latin name."}
  aliases: []

basics:
  birth:
    date: {value: "-106", certainty: 1.0, cites: [{source: S1, locator: "106 bce"}, {source: S2, locator: "106 B.C."}], how_known: "Both pages give 106 BCE. The 1911 Britannica adds 3 January. The year is the value used."}
    place: {value: "Arpinum, Latium", modern_name: "Arpino, Italy", polity_then: "Roman Republic", certainty: 1.0, cites: [{source: S1, locator: "Arpinum"}, {source: S2, locator: "Arpinum"}], how_known: "Both pages."}
  death:
    date: {value: "-43", certainty: 1.0, cites: [{source: S1, locator: "December 7, 43 bce"}, {source: S2, locator: "43 B.C."}], how_known: "Britannica scholars gives 7 December 43 BCE. The 1911 Britannica gives 43 BCE."}
    place: {value: "Formiae, Latium", modern_name: "Formia, Italy", polity_then: "Roman Republic", certainty: 0.7, cites: [{source: S1, locator: "Formiae"}], how_known: "Britannica scholars. One source."}
  first_lasting_contribution_year: {value: -80, certainty: 0.5, cites: [{source: S1, locator: "80 or early 79"}], how_known: "Britannica scholars says the defense of Sextus Roscius in 80 or early 79 established his reputation. The start year of that range is used (P12). Held at 0.5 because the page leaves the year open."}
  era_bucket: {value: "-500 to 499", certainty: 0.5, cites: [{source: S1, locator: "80 or early 79"}], how_known: "Both candidate years fall in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 1.0, cites: [{source: S1, locator: "Italy"}, {source: S2, locator: "Arpinum"}], how_known: "Arpinum is in modern Italy. Italy is Southern Europe."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Rome"}], how_known: "The public work is at Rome. Italy is Southern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He"}], how_known: "Britannica scholars uses he."}
  languages_of_work: {value: [Latin], certainty: 0.7, cites: [{source: S3, locator: "mihi Balbi"}], how_known: "The dialogue read is in Latin."}
  occupations: {value: ["orator", "statesman", "philosopher"], certainty: 0.7, cites: [{source: S1, locator: "statesman, lawyer, scholar, and writer"}], how_known: "Britannica scholars."}

contribution:
  primary_domain: philosophy
  era_bucket: ancient
  fields: {value: ["rhetoric", "Academic philosophy"], certainty: 0.7, cites: [{source: S1, locator: "Ciceronian rhetoric"}, {source: S1, locator: "Academic"}], how_known: "The dated window used starts at the Roscius defense. The coarse band is ancient."}
  lasting_original_contributions:
    - {value: "The defense of Sextus Roscius, and the oratory that followed", year: -80, kind: work, lasting: "Britannica scholars says the Roscius defense established his reputation, and that he is remembered as the greatest Roman orator.", certainty: 0.7, cites: [{source: S1, locator: "Sextus Roscius"}], how_known: "Britannica scholars. The year is the start of 80 or early 79."}
    - {value: "De natura deorum", year: -45, kind: work, lasting: "Britannica scholars lists the dialogue among the philosophical works of 45 to 44. The 1911 Britannica says he produced it after Caesar's murder.", certainty: 0.5, cites: [{source: S1, locator: "De natura deorum"}, {source: S2, locator: "de Nature Deorum"}], how_known: "The two pages do not give the same year. Held at 0.5. The first lasting year stays the earlier oratory."}
  evidence_of_impact:
    - {value: "Britannica scholars: remembered as the greatest Roman orator and the innovator of Ciceronian rhetoric.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "greatest Roman orator"}], how_known: "Britannica scholars."}
  major_works:
    - {value: "De natura deorum", year: -45, kind: book, certainty: 0.5, cites: [{source: S1, locator: "45-44"}], how_known: "Britannica scholars places it in 45-44."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The oratory and the philosophical dialogues are lasting original work.", certainty: 0.7, cites: [{source: S1, locator: "greatest Roman orator"}], how_known: "Britannica scholars."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages read do not state the family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Son of a wealthy family of Arpinum. The 1911 Britannica says the father was a Roman knight.", certainty: 0.7, cites: [{source: S1, locator: "wealthy family"}, {source: S2, locator: "Roman knight"}], how_known: "The two pages."}
  household_circumstances: {value: "A wealthy family, with property at Arpinum.", certainty: 0.7, cites: [{source: S1, locator: "wealthy family"}, {source: S2, locator: "property at Arpinum"}], how_known: "The two pages."}
  schooling:
    - {value: "Educated in Rome and in Greece. Studied under Philo of the Academy, and later at Athens and Rhodes.", stage: other, certainty: 0.7, cites: [{source: S1, locator: "Rome and in Greece"}, {source: S2, locator: "Philo"}], how_known: "The two pages."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "The poet Archias, who the 1911 Britannica says first inspired his love of literature.", certainty: 0.7, cites: [{source: S2, locator: "Archias"}], how_known: "The 1911 Britannica."}
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "-80 to -43", certainty: 0.5, cites: [{source: S1, locator: "80 or early 79"}, {source: S1, locator: "43 bce"}], how_known: "From the Roscius defense to his death. The start year is approximate."}
  nominal_affiliations:
    - {value: "Britannica scholars says he called himself an Academic, chiefly in his theory of knowledge.", certainty: 0.7, cites: [{source: S1, locator: "called himself an Academic"}], how_known: "Britannica scholars. The school's name is not itself a locus."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The closing sentence of the dialogue ranks two speeches. It does not rank science and religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "He says Balbus's speech seemed nearer to a likeness of the truth than Cotta's. Balbus is the Stoic speaker. Preferring that speech is not a confession of the Stoic God. The speeches of Balbus and Cotta are characters' words (P42). Britannica scholars says he was an agnostic most of his life. That is the article's judgment, not his sentence. Not coded.", note: "The closing preference is quoted. It does not settle a code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: STOIC, reason: "He prefers Balbus's speech. Against: a likeness of the truth is not a confession."}
    - {code: AGNOS, reason: "Britannica scholars uses agnostic. Against: that is the article's word, and the dialogue does not say he suspends judgment."}
    - {code: SCEPT, reason: "He calls himself an Academic. Against: the closing sentence prefers Balbus to the Academic speaker."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The closing sentence prefers Balbus's speech. It does not say where God is, or that there is no God. The Stoic theology in Book II is Balbus's speech, not scored as Cicero's (P42). A stays below the bar.", note: "The closing sentence is the passage checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). The closing sentence does not say whether events have exceptions. Balbus's providence speech is a character's (P42)."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence of his on divine reward or punishment was scored."}
    D_authority: {value: UNKNOWN, how_known: "The closing sentence does not rank revelation against observation."}
    E_scope: {value: UNKNOWN, how_known: "No sentence of his on whether one order covers every kind of being was scored (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is unknown. UNKNOWN takes precedence (P19).", note: "He would not plot."}
  statements:
    - text: "while I felt that that of Balbus approximated more nearly to a semblance of the truth."
      cites: [{source: S3, locator: "III.95"}]
      date: "-45"
      context: "De natura deorum, the last sentence. Cicero is the narrator. Velleius prefers Cotta. The Latin is: mihi Balbi ad veritatis similitudinem videretur esse propensior."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-26
      note: "Rackham's Loeb translation, read in an archive text. The preference does not place a God."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. Preferring Balbus is not a locus. B stays unknown. He would not plot. The character speeches were not scored as his."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Of Arpinum, a Roman knight's family.", certainty: 0.7, cites: [{source: S2, locator: "Arpinum"}], how_known: "The 1911 Britannica. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "-80 to -43", certainty: 0.5, cites: [{source: S1, locator: "80 or early 79"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 26, certainty: 0.5, cites: [{source: S1, locator: "106 bce"}, {source: S1, locator: "80 or early 79"}], how_known: "80 BCE is 26 years after 106 BCE, counting the BCE years (P30). The start year is approximate."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No statement was scored at 3 or 4.", certainty: 0.7, cites: [{source: S3, locator: "III.95"}], how_known: "The dialogue."}
  worldview_during_major_work: {value: "The dialogue is late, near the end of the span. The closing preference did not settle A.", certainty: 0.5, cites: [{source: S3, locator: "III.95"}], how_known: "The dialogue."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is oratory and philosophical dialogue.", certainty: 0.7, cites: [{source: S1, locator: "orator"}], how_known: "Britannica scholars. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S2, locator: "Philo"}], how_known: "Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was scored that identifies a God with the world.", certainty: 0.5, cites: [{source: S3, locator: "III.95"}], how_known: "Lane B only."}
  reading: "Lane B, as belief, not a finding. A preference between speeches, with no scored locus, is not the mid-basin shape."
  notes: "The dialogue is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: none_stated
    detail: "The closing sentence of De natura deorum was read. It prefers Balbus's speech and states no cult office and no confession."
    cites: [{source: S3, locator: "III.95"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "No adult affiliation was stated, so there is nothing to compare."

institutions:
  - {value: "Rome", role: "orator and consul", years: "-63", kind: other, certainty: 0.7, cites: [{source: S1, locator: "consul for 63"}], how_known: "Britannica scholars."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 267"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The year of De natura deorum differs between the two reference pages."
    - "The closing sentence was read in an archive text of Rackham's translation."
  open_questions:
    - "A sentence in his own narrative voice that places a God or denies one."
    - "De divinatione, if a sentence there is his rather than a speaker's."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "John Ferguson, Britannica Kids"
    citation: "Ferguson, John. Cicero. Britannica Kids, Scholars. Born 106 BCE, Arpinum. Died 7 December 43 BCE, Formiae. De natura deorum listed in 45-44. https://kids.britannica.com/scholars/article/Cicero/82616"
    url: "https://kids.britannica.com/scholars/article/Cicero/82616"
    accessed: 2026-12-26
    reliability_note: "The signed Britannica scholars article. The sentence that he was an agnostic is the article's judgment and was not used to score an axis."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Albert Curtis Clark, 1911 Britannica"
    citation: "Clark, Albert Curtis. Cicero. Encyclopaedia Britannica, 11th edition, 1911. Born at Arpinum on 3 January 106 BCE. Died 43 BCE. De natura deorum named among the works after Caesar's murder. https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Cicero"
    url: "https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Cicero"
    accessed: 2026-12-26
    reliability_note: "The 1911 Britannica, read on Wikisource."
    source_quality: "reference entry"
    used_for: [identity, basics, childhood, heritage, contribution]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Cicero, translated by H. Rackham"
    year: 1933
    citation: "Cicero. De natura deorum. Translated by H. Rackham. Loeb Classical Library, 1933. Book III, section 95: Balbus's speech approximated more nearly to a semblance of the truth. Archive text: https://archive.org/stream/cicero-in-28-volumes.-vol.-19-loeb-268/Cicero%20in%2028%20volumes.%20vol.19%20%5BLoeb%20268%5D_djvu.txt"
    url: "https://archive.org/stream/cicero-in-28-volumes.-vol.-19-loeb-268/Cicero%20in%2028%20volumes.%20vol.19%20%5BLoeb%20268%5D_djvu.txt"
    accessed: 2026-12-26
    reliability_note: "An archive text of the Loeb translation. The printed page was not compared. The Latin on the same page matches the closing sentence."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing, religion_conformity]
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

# Cicero

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Marcus Tullius Cicero was born at Arpinum in 106 BCE and died in 43 BCE [S1] [S2]. The Roscius defense is dated 80 or early 79 [S1]. At the end of De natura deorum he says Balbus's speech seemed nearer to a likeness of the truth [S3]. A stays below the bar. B stays unknown. He would not plot. The chart image was not redrawn.

## Life and work

Arpinum, Rome, the consulship, and the late dialogues [S1] [S2].

## Contribution and impact

The span used starts at the Roscius defense. The coarse band is ancient.

## Childhood and education

Rome and Greece [S1] [S2].

## Adult working worldview

The closing preference does not place a God [S3]. A stays below the bar. B stays unknown. He would not plot.

## Heritage (context only)

Arpinum [S2]. Context only.

## Timing

He was about 26 at the Roscius defense [S1].

## Lane B notes (labeled belief model)

The work is oratory and dialogue [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his that places a God or denies one.

## Research log

- 2026-12-26: Read Britannica scholars, the 1911 Britannica, and the closing sentence of De natura deorum in Rackham. The preference did not settle A. The character speeches were not scored as his. The chart image was not redrawn.
- 2026-12-31: Re-read 3.95 in the Plasberg Latin. Balbus seemed nearer a likeness of the truth. A stays below the bar.
