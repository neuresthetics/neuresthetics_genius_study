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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Founders Online texts of the letters to Elizabeth Hamilton of 4 July and 10 July 1804. He hopes for a happy immortality from redeeming grace and divine mercy, tells her to fly to the bosom of her God, calls the scruples of a Christian the reason he will not fire, and says the will of a merciful God must be good. The letters affirm a merciful God and a hope of immortality. They do not say where God is. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica Kids. A stays below the bar: the 1802 letter proposes support of the Christian religion as a political object, and the deathbed communion is Bishop Moore's report. B UNKNOWN. Would not plot. Draft, not reviewed."}

identity:
  id: hamilton-alexander
  display_name: "Alexander Hamilton"
  roster:
    canonical_name: "Alexander Hamilton"
    rank: 443
    F: 1
    models: [GPT]
    band: "single-source (1)"
    status: core
    field: politics
    field_bucket: politics / law / military
  full_name: {value: "Alexander Hamilton", certainty: 0.7, cites: [{source: S1, locator: "Alexander Hamilton"}], how_known: "Britannica Kids. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases: []

basics:
  birth:
    date: {value: "1757-01-11", certainty: 0.5, cites: [{source: S1, locator: "1755/57"}], how_known: "Britannica Kids gives 11 January and the years 1755 or 1757. The year is held at 0.5. The 1911 Britannica, seen in search, gave 1757 and was not used as a second source here.", alternatives: [{value: "1755-01-11", note: "Britannica Kids prints 1755/57. The children's page seen in search said probably 1755.", cites: [{source: S1, locator: "1755/57"}]}]}
    place: {value: "Nevis, British West Indies", modern_name: "Nevis, Saint Kitts and Nevis", polity_then: "British West Indies", certainty: 0.7, cites: [{source: S1, locator: "Nevis"}], how_known: "Britannica Kids. One source."}
  death:
    date: {value: "1804-07-12", certainty: 0.7, cites: [{source: S1, locator: "July 12, 1804"}], how_known: "Britannica Kids. One source. He was shot on 11 July and died the next day."}
    place: {value: "New York, New York", modern_name: "New York, New York, United States", certainty: 0.7, cites: [{source: S1, locator: "New York, New York"}], how_known: "Britannica Kids. One source."}
  first_lasting_contribution_year: {value: 1774, certainty: 0.7, cites: [{source: S1, locator: "1774-75"}], how_known: "Britannica Kids says that in 1774-75 he wrote three influential pamphlets. The start of that range is 1774 (P12)."}
  era_bucket: {value: "1750 to 1849", certainty: 0.7, cites: [{source: S1, locator: "1774-75"}], how_known: "1774 is in this bucket (P2)."}
  region_of_birth: {value: "Latin America and Caribbean", certainty: 0.7, cites: [{source: S1, locator: "Nevis"}], how_known: "Saint Kitts and Nevis is Latin America and Caribbean in the region list."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "New York"}], how_known: "New York. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [English, French], certainty: 0.7, cites: [{source: S1, locator: "French"}], how_known: "The pamphlets and The Federalist are English. The article says he had fluent French and served as liaison with the French officers."}
  occupations: {value: ["statesman", "lawyer", "army officer"], certainty: 0.7, cites: [{source: S1, locator: "secretary of the treasury"}], how_known: "Britannica Kids."}

contribution:
  primary_domain: politics_statecraft
  era_bucket: 18c
  fields: {value: ["constitution", "public finance", "political writing"], certainty: 0.7, cites: [{source: S1, locator: "1787"}, {source: S1, locator: "1795"}], how_known: "From the 1774 pamphlets to the treasury, which he left on 31 January 1795. The coarse band is 18c."}
  lasting_original_contributions:
    - {value: "Three pamphlets of 1774-75 upholding the Continental Congress and attacking British policy", year: 1774, kind: work, lasting: "Britannica Kids says the pamphlets gave the first solid evidence of his precocity.", certainty: 0.7, cites: [{source: S1, locator: "1774-75"}], how_known: "Britannica Kids. The pamphlets were not opened."}
    - {value: "The Federalist, with James Madison and John Jay", year: 1787, kind: work, lasting: "Britannica Kids says the essays appeared from October 1787 to May 1788, and that Hamilton wrote at least two-thirds of them.", certainty: 0.7, cites: [{source: S1, locator: "October 1787"}], how_known: "Britannica Kids. The essays were not opened. Madison is on the roster. His person file was not opened."}
    - {value: "The treasury program as first secretary of the treasury, 1789-95", year: 1789, kind: work, lasting: "Britannica Kids says he was the foremost champion of a strong central government, and secretary from 1789 to 1795.", certainty: 0.7, cites: [{source: S1, locator: "1789-95"}], how_known: "Britannica Kids."}
  evidence_of_impact:
    - {value: "Britannica Kids says The Federalist became one of the classics of political writing.", kind: "standard textbook canon", certainty: 0.7, cites: [{source: S1, locator: "Federalist"}], how_known: "Britannica Kids."}
  major_works:
    - {value: "The Federalist", year: 1787, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1787"}], how_known: "Britannica Kids. Not opened."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Federalist and the treasury program are lasting original work in statecraft.", certainty: 0.7, cites: [{source: S1, locator: "Federalist"}], how_known: "Britannica Kids."}

childhood:
  family_religion: {value: "The mother was the daughter of a French Huguenot physician.", certainty: 0.7, cites: [{source: S1, locator: "French Huguenot"}], how_known: "Britannica Kids. Childhood heritage, not the adult code."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father James Hamilton. Mother Rachel Fawcett Lavine. The father abandoned the family in 1765. The mother died in 1768.", role: parents, certainty: 0.7, cites: [{source: S1, locator: "1768"}], how_known: "Britannica Kids."}
  household_circumstances: {value: "After the father left, the mother kept a small shop. At 11 he worked as a clerk. After her death he became a ward of her relatives.", certainty: 0.7, cites: [{source: S1, locator: "1768"}], how_known: "Britannica Kids."}
  schooling:
    - {value: "Preparatory school in Elizabethtown, New Jersey. King's College, New York, from autumn 1773.", stage: university, years: "from 1773", certainty: 0.7, cites: [{source: S1, locator: "1773"}], how_known: "Britannica Kids. The studies were interrupted by the revolt."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1774-1795", certainty: 0.7, cites: [{source: S1, locator: "1774-75"}, {source: S1, locator: "1795"}], how_known: "From the pamphlets to the end of the treasury. He died in 1804. Later letters were not listed as lasting contributions."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The letter used here is about a political association. It does not say how science stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "In April 1802 he proposes a Christian Constitutional Society whose first object is the support of the Christian religion. That is a political plan. It does not confess a creed in his own voice beyond the name of the society. Bishop Moore's letter reports that Hamilton asked for communion and affirmed faith in God's mercy through Christ. That is reported speech. CHRIST is the candidate. It is not scored from the plan and the bishop's report alone.", note: "The 1802 letter is inside a political plan. The deathbed words are the bishop's report."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The 1802 plan names the Christian religion. The bishop reports a deathbed confession. Not scored from those alone."}
    - {code: DEISM, reason: "Not stated in the pages used."}
    - {code: ATHE, reason: "Against: the 1802 plan proposes support of the Christian religion."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The 1802 letter names the Christian religion as an object of a society. It does not say where God is. The July 1804 letters to his wife hope for immortality from divine mercy and speak of a merciful God (S5, S6). They do not say where God is (P20). The deathbed sentences are Bishop Moore's report of what Hamilton said, and reported speech cannot score an axis on its own.", note: "The plan, the 1804 letters, and the bishop's report are the evidence."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). The letter and the life page do not say whether physical events have exceptions."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "Bishop Moore reports that Hamilton expressed confidence in the mercy of God through the Redeemer. That is reported speech, and it is about mercy, not a stated ledger.", note: "The bishop's report."}
    D_authority: {value: UNKNOWN, how_known: "The letter does not rank revelation against observation."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar, and B is unknown. The test cannot come out true or false (P4).", note: "He would not plot."}
  statements:
    - text: "Let an Association be formed to be denominated, “The Christian Constitutional Society.” It’s objects to be 1st The support of the Christian Religion. 2nd The support of the Constitution of the United States."
      cites: [{source: S2, locator: "Christian Constitutional Society"}]
      date: "1802-04"
      context: "Letter to James A. Bayard, 16-21 April 1802. He is proposing a Federalist association. The editors note that historians disagree on whether the plan was mainly political."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "scholarly edition"
      verified_on: 2026-12-26
      note: "Read on Founders Online, from The Papers of Alexander Hamilton, volume 25. One private letter. Not used to score an axis."
    - text: "This letter, my very dear Eliza, will not be delivered to you, unless I shall first have terminated my earthly career; to begin, as I humbly hope from redeeming grace and divine mercy, a happy immortality."
      cites: [{source: S5, locator: "happy immortality"}]
      date: "1804-07-04"
      context: "Letter to Elizabeth Hamilton, to be delivered only if he died. After the 1774-1795 span. No change of view is documented, so the letter counts for the span (P31)."
      axes: [A_locus, C_ledger]
      kind: "private letter"
      verified_against: "scholarly edition"
      verified_on: 2026-12-31
      note: "Founders Online, Papers volume 26. Hope of immortality is not a place for God."
    - text: "The Scruples of a Christian have determined me to expose my own life to any extent rather than subject myself to the guilt of taking the life of another. [...] God's Will be done. The will of a merciful God must be good."
      cites: [{source: S6, locator: "Scruples of a Christian"}]
      date: "1804-07-10"
      context: "Second letter to Elizabeth Hamilton before the meeting with Burr. After the span. No change of view is documented."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "scholarly edition"
      verified_on: 2026-12-31
      note: "Founders Online. Some words are supplied from the JCH transcript, marked in the edition. A merciful God is not a stated place for God."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay below the bar. The 1802 plan names the Christian religion, and the deathbed words are the bishop's report. B is unknown. He would not plot. The Federalist was not opened. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Father of Scottish descent. Mother the daughter of a French Huguenot physician.", certainty: 0.7, cites: [{source: S1, locator: "Huguenot"}], how_known: "Britannica Kids. Context only."}
  religious_heritage_by_birth: {value: "The mother's father was a French Huguenot physician.", certainty: 0.7, cites: [{source: S1, locator: "Huguenot"}], how_known: "Britannica Kids. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1774-1795", certainty: 0.7, cites: [{source: S1, locator: "1774-75"}, {source: S1, locator: "1795"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 17, certainty: 0.5, cites: [{source: S1, locator: "1755/57"}, {source: S1, locator: "1774-75"}], how_known: "1774 minus 1757, no month adjustment (P30). If the birth year is 1755, the age is 19."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No axis is scored.", certainty: 0.7, cites: [{source: S2, locator: "1802"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The 1802 letter is after the span used. The Federalist was not opened for a sentence on God.", certainty: 0.5, cites: [{source: S2, locator: "1802"}], how_known: "The letter date."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The lasting work is constitutional argument and public finance, not a formal system of definition and consequence about nature.", certainty: 0.7, cites: [{source: S1, locator: "Federalist"}], how_known: "Britannica Kids. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S1, locator: "1773"}], how_known: "The college is before the pamphlets. A geometric form is not dated."}
  circle_present: {value: "unclear", rationale: "The letter names the Christian religion. It does not identify a God with the world, and it does not deny one.", certainty: 0.5, cites: [{source: S2, locator: "Christian Religion"}], how_known: "The letter. Lane B only."}
  reading: "Lane B, as belief, not a finding. A political plan that names religion, with the axes unscored, is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Huguenot grandfather is heritage. It is not the adult code."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The 1802 letter proposes support of the Christian religion. It does not name his own affiliation in a sentence of confession. The deathbed communion is Bishop Moore's report."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his working years."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation of his own to compare."

institutions:
  - {value: "King's College, New York", role: "student from 1773", kind: university, years: "from 1773", certainty: 0.7, cites: [{source: S1, locator: "1773"}], how_known: "Britannica Kids."}
  - {value: "United States Department of the Treasury", role: "secretary, 1789-95", kind: "government or state body", years: "1789-1795", certainty: 0.7, cites: [{source: S1, locator: "1789-95"}], how_known: "Britannica Kids."}
collaborators:
  - {value: "James Madison, collaborator on The Federalist", relation: collaborator, roster_id: madison-james, certainty: 0.7, cites: [{source: S1, locator: "James Madison"}], how_known: "Britannica Kids. The roster id was checked in person_ids.csv. No person file was opened."}
  - {value: "John Jay, collaborator on The Federalist", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "John Jay"}], how_known: "Britannica Kids. No roster id was checked for this name in this run."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 443"}], how_known: "The study roster."}
  controversies:
    - {value: "The birth year. Britannica Kids gives 1755/57.", certainty: 0.5, cites: [{source: S1, locator: "1755/57"}], how_known: "Named on the birth date."}
  data_quality_flags:
    - "The birth year is disputed. Certainty 0.5."
    - "The Federalist was not opened."
    - "The deathbed words were read in Bishop Moore's letter, not in a sentence of Hamilton's."
    - "Madison's roster id was taken from person_ids.csv. His person file was not opened."
  open_questions:
    - "A sentence of his that confesses a faith, or that places God. That could score A."
    - "Open The Federalist for a sentence on providence or on events."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Britannica Kids"
    citation: "Britannica Kids, Scholars. 'Alexander Hamilton.' Born 11 January 1755/57, Nevis. Died 12 July 1804, New York. Pamphlets 1774-75. The Federalist, October 1787 to May 1788. Treasury, 1789-95. https://kids.britannica.com/scholars/article/Alexander-Hamilton/39033"
    url: "https://kids.britannica.com/scholars/article/Alexander-Hamilton/39033"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. The page fetched does not print a byline in the text used. Used for the life and the work."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions, collaborators]
  - id: S2
    type: primary
    kind: letter
    author: "Alexander Hamilton"
    year: 1802
    citation: "Hamilton, Alexander. Letter to James A. Bayard, 16-21 April 1802. Founders Online, National Archives. The Papers of Alexander Hamilton, vol. 25, ed. Harold C. Syrett. New York: Columbia University Press, 1977, pp. 605-610. https://founders.archives.gov/documents/Hamilton/01-25-02-0321"
    url: "https://founders.archives.gov/documents/Hamilton/01-25-02-0321"
    accessed: 2026-12-26
    reliability_note: "His letter, read in the National Archives edition. One private letter. Not used to score an axis."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
  - id: S3
    type: secondary
    kind: letter
    author: "Benjamin Moore"
    year: 1804
    citation: "Moore, Benjamin. Letter to William Coleman, 12 July 1804. Founders Online. https://founders.archives.gov/documents/Hamilton/01-26-02-0001-0268"
    url: "https://founders.archives.gov/documents/Hamilton/01-26-02-0001-0268"
    accessed: 2026-12-26
    reliability_note: "The bishop's account of the deathbed. Reported speech. Not used to score an axis."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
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
  - id: S5
    type: primary
    kind: letter
    author: "Alexander Hamilton"
    year: 1804
    citation: "Hamilton, Alexander. Letter to Elizabeth Hamilton, 4 July 1804. Founders Online, National Archives. The Papers of Alexander Hamilton, vol. 26, ed. Harold C. Syrett. New York: Columbia University Press, 1979, p. 293. https://founders.archives.gov/documents/Hamilton/01-26-02-0001-0248"
    url: "https://founders.archives.gov/documents/Hamilton/01-26-02-0001-0248"
    accessed: 2026-12-31
    reliability_note: "His letter, read in the National Archives edition. Hope of immortality and divine mercy. Not a place for God."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
  - id: S6
    type: primary
    kind: letter
    author: "Alexander Hamilton"
    year: 1804
    citation: "Hamilton, Alexander. Letter to Elizabeth Hamilton, 10 July 1804. Founders Online, National Archives. The Papers of Alexander Hamilton, vol. 26, ed. Harold C. Syrett. New York: Columbia University Press, 1979, pp. 307-308. https://founders.archives.gov/documents/Hamilton/01-26-02-0001-0262"
    url: "https://founders.archives.gov/documents/Hamilton/01-26-02-0001-0262"
    accessed: 2026-12-31
    reliability_note: "His letter, read in the National Archives edition. Bracketed words are from the JCH transcript. Scruples of a Christian, and a merciful God. Not a place for God."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
---

# Alexander Hamilton

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alexander Hamilton was born on 11 January, in 1755 or 1757, on Nevis, and died on 12 July 1804 in New York [S1]. The pamphlets are 1774-75, and The Federalist ran from October 1787 to May 1788 [S1]. In April 1802 he proposed a society whose first object was the support of the Christian religion [S2]. Bishop Moore reports a deathbed request for communion [S3]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Nevis, New York, the army, the Convention, and the treasury [S1].

## Contribution and impact

The span used is 1774 to 1795. The coarse band is 18c.

## Childhood and education

The mother died in 1768. King's College from 1773 [S1].

## Adult working worldview

The 1802 letter names the Christian religion as a political object [S2]. The July 1804 letters to his wife speak of divine mercy, a happy immortality, and a merciful God [S5] [S6]. They do not place God. The deathbed words are the bishop's [S3]. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

The Huguenot grandfather is context only [S1].

## Timing

He was 17 in 1774 if the birth year is 1757. No axis is scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is statecraft [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his that confesses a faith. The Federalist.

## Research log

- 2026-12-26: Read Britannica Kids, the Founders Online text of the letter to Bayard, and Bishop Moore's letter of 12 July 1804. The Federalist was not opened.
- 2026-12-31: Read the Founders Online letters to Elizabeth Hamilton of 4 and 10 July 1804. A merciful God, and no locus. A stays below the bar.
