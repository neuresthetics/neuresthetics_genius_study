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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the HyperGeertz text of the Frazer lecture, Shifting Aims, Moving Targets. He says he has no particular religious background or, so far, commitment. That is a statement about commitment. It does not place God and does not deny God. A moves from unknown to below the bar. Scores otherwise unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica Kids, the Institute for Advanced Study page, and Encyclopedia.com. A UNKNOWN: the 2000 interview discusses other people's religion and does not state his own belief. B UNKNOWN: no sentence on physical events was read. Would not plot. Draft, not reviewed."}

identity:
  id: geertz-clifford
  display_name: "Clifford Geertz"
  roster:
    canonical_name: "Clifford Geertz"
    rank: 570
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: anthropology
    field_bucket: social science
  full_name: {value: "Clifford James Geertz", certainty: 1.0, cites: [{source: S1, locator: "Clifford James Geertz"}, {source: S3, locator: "Clifford James Geertz"}], how_known: "Britannica Kids and Encyclopedia.com."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases: []

basics:
  birth:
    date: {value: "1926-08-23", certainty: 1.0, cites: [{source: S1, locator: "Aug. 23, 1926"}, {source: S2, locator: "August 23, 1926"}], how_known: "Britannica Kids and the Institute page."}
    place: {value: "San Francisco, California", modern_name: "San Francisco, California, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "San Francisco"}, {source: S2, locator: "San Francisco"}], how_known: "Both sources."}
  death:
    date: {value: "2006-10-30", certainty: 1.0, cites: [{source: S1, locator: "Oct. 30, 2006"}, {source: S2, locator: "October 30, 2006"}], how_known: "Both sources."}
    place: {value: "Philadelphia, Pennsylvania", modern_name: "Philadelphia, Pennsylvania, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Philadelphia"}, {source: S3, locator: "Philadelphia"}], how_known: "Britannica Kids and Encyclopedia.com. The Institute page gives the date and not the city."}
  first_lasting_contribution_year: {value: 1960, certainty: 0.7, cites: [{source: S1, locator: "1960"}], how_known: "The Religion of Java is 1960 on the Britannica page. Earlier fieldwork was not used to start the year."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1960"}], how_known: "1960 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "U.S."}, {source: S2, locator: "California"}], how_known: "The United States is North America in the region list."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Princeton"}], how_known: "The long post is Princeton. Fieldwork in Java and Morocco was not the later base. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Britannica Kids. One source."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the books"}], how_known: "The books named are English."}
  occupations: {value: ["anthropologist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "anthropologist"}], how_known: "Britannica Kids."}

contribution:
  primary_domain: anthropology
  era_bucket: 20c_late
  fields: {value: ["interpretive anthropology", "religion"], certainty: 0.7, cites: [{source: S1, locator: "1960"}, {source: S3, locator: "2000"}], how_known: "From The Religion of Java in 1960 to Available Light in 2000, named by Encyclopedia.com. Most of those years are before 2000, so the coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The Religion of Java", year: 1960, kind: work, lasting: "Named by Britannica as a major work. The book was not opened.", certainty: 0.7, cites: [{source: S1, locator: "1960"}], how_known: "Britannica Kids. He is not a scientist under P30: the lasting work is anthropology."}
    - {value: "The Interpretation of Cultures", year: 1973, kind: work, lasting: "Encyclopedia.com calls it his most influential book.", certainty: 0.7, cites: [{source: S3, locator: "1973"}], how_known: "Encyclopedia.com. Not opened."}
  evidence_of_impact:
    - {value: "National Book Critics Circle Prize in Criticism, 1988, for Works and Lives.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "1988"}], how_known: "The Institute page."}
  major_works:
    - {value: "The Religion of Java", year: 1960, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1960"}], how_known: "Britannica Kids. Not opened."}
    - {value: "The Interpretation of Cultures", year: 1973, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1973"}], how_known: "Britannica Kids. Not opened."}
    - {value: "Islam Observed", year: 1968, kind: book, certainty: 0.7, cites: [{source: S3, locator: "1968"}], how_known: "Encyclopedia.com. Not opened for a sentence of his own belief."}
    - {value: "Available Light", year: 2000, kind: book, certainty: 0.7, cites: [{source: S3, locator: "2000"}], how_known: "Encyclopedia.com. Not opened."}
  honours:
    - {value: "National Book Critics Circle Prize in Criticism", year: 1988, certainty: 0.7, cites: [{source: S2, locator: "1988"}], how_known: "The Institute page."}
  definition_fit: {value: "clearly meets", rationale: "The interpretive anthropology and the books on Java, Bali, and Morocco are lasting original work.", certainty: 0.7, cites: [{source: S1, locator: "interpretive anthropology"}], how_known: "Britannica Kids."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not describe the childhood household church."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "San Francisco is the birthplace. The household is not described in the pages used."}
  schooling:
    - {value: "Antioch College, A.B. or B.A., 1950.", stage: university, years: "to 1950", certainty: 0.7, cites: [{source: S1, locator: "1950"}, {source: S2, locator: "1950"}], how_known: "Both pages. The Institute page says the degree was in philosophy."}
    - {value: "Harvard University, Ph.D., 1956.", stage: university, years: "to 1956", certainty: 0.7, cites: [{source: S1, locator: "1956"}, {source: S2, locator: "1956"}], how_known: "Both pages."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "San Francisco"}], how_known: "Inferred. Not named."}
  notable_events:
    - {value: "Service in the U.S. Navy, 1943-45.", certainty: 0.7, cites: [{source: S1, locator: "1943"}], how_known: "Britannica Kids."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1960-2000", certainty: 0.7, cites: [{source: S1, locator: "1960"}, {source: S3, locator: "2000"}], how_known: "From The Religion of Java to Available Light. He died in 2006."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the 2000 interview he says he does not think belief in the supernatural is necessarily part of religion, and that he does not want to put that distinction into people's heads. He is speaking of the people he studies. He does not state his own belief.", certainty: 0.7, cites: [{source: S4, locator: "supernatural"}], how_known: "(interview) The Micheelsen interview of 18 October 2000."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica page, the Institute page, Encyclopedia.com, and the 2000 interview. None has him state a creed, a denial of God, or a suspension of judgment about God. The books on religion were not opened for such a sentence."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: AGNOS, reason: "Not stated. The interview's skepticism is about definitions of religion, not about God."}
    - {code: ATHE, reason: "Not stated."}
    - {code: CHRIST, reason: "Not stated. Asad's charge that the definition is Christian is the interviewer's report of a critic, not Geertz's confession."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The Frazer lecture says he has no particular religious background or, so far, commitment (S6). That is a statement about commitment. It does not say where God is, or that there is no God. The 2000 interview discusses other people's religion. A stays below the bar.", note: "The Frazer lecture was the passage checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). The interview says interpretive explanation does not issue in laws like Boyle's. That is a remark about anthropology, not about whether physical events have exceptions. The sentence is in the Institute quotation from Local Knowledge, and the book was not opened."}
    C_ledger: {value: UNKNOWN, how_known: "No ledger was read."}
    D_authority: {value: UNKNOWN, how_known: "The interview ranks empirical work against a prior phenomenology. It does not rank revelation against observation."}
    E_scope: {value: UNKNOWN, how_known: "Scored on the world's order (P7). Nothing read on whether one order covers every kind of being."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19). A is below the bar.", note: "He would not plot."}
  statements:
    - text: "I do not think that belief in the supernatural is necessarily a part of religionóearly Buddhism would not be a religion in that sense."
      cites: [{source: S4, locator: "supernatural"}]
      date: "2000-10-18"
      context: "Interview with Arun Micheelsen at the Institute for Advanced Study. He is answering a question about his definition of religion, and about Asad's criticism."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read on the HyperGeertz page. The interview is about the people he studies. Not used to score A. The ó marks are the page's."
    - text: "I have myself no particular religious background or—so far anyway, and as I say, it's getting late—commitment."
      cites: [{source: S6, locator: "no particular religious background"}]
      context: "Frazer Lecture, Shifting Aims, Moving Targets. He is explaining why he studied religion."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "No religious commitment is not a denial of God and not a place for God."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. No religious commitment is not a locus. Coder's call: B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1960-2000", certainty: 0.7, cites: [{source: S1, locator: "1960"}, {source: S3, locator: "2000"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 34, certainty: 1.0, cites: [{source: S1, locator: "1926"}, {source: S1, locator: "1960"}], how_known: "1960 minus 1926, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No axis is scored.", certainty: 0.7, cites: [{source: S4, locator: "2000"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The 2000 interview is at the end of the span. The books were not opened for a statement of his own belief.", certainty: 0.5, cites: [{source: S4, locator: "2000"}], how_known: "The books not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is interpretive anthropology, and he says it does not issue in laws like Boyle's.", certainty: 0.7, cites: [{source: S2, locator: "Blurred Genres"}], how_known: "The Institute quotation. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S2, locator: "philosophy"}], how_known: "The philosophy degree is adulthood. A geometric form is not dated."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S4, locator: "supernatural"}], how_known: "The interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. An anthropologist of religion whose own axes are unscored is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The books on Islam are studies of other people. They were not used as his creed."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The life pages and the 2000 interview do not state an adult affiliation. The interview discusses religion as a subject of study."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his working years."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Antioch College", role: "A.B., 1950", kind: university, years: "to 1950", certainty: 0.7, cites: [{source: S2, locator: "Antioch"}], how_known: "The Institute page."}
  - {value: "Harvard University", role: "Ph.D., 1956", kind: university, years: "to 1956", certainty: 0.7, cites: [{source: S2, locator: "Harvard"}], how_known: "The Institute page."}
  - {value: "University of Chicago", role: "anthropology, 1960-70", kind: university, years: "1960-1970", certainty: 0.7, cites: [{source: S1, locator: "1960"}], how_known: "Britannica Kids."}
  - {value: "Institute for Advanced Study", role: "professor of social science from 1970; emeritus 2000", kind: "research institute", years: "1970-2000", certainty: 0.7, cites: [{source: S2, locator: "1970"}], how_known: "The Institute page."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 570"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The books on religion were not opened."
    - "The 2000 interview was read on a web page."
    - "No sentence of his own belief was found in the pages read."
  open_questions:
    - "Open Available Light, the autobiographical address, for a sentence on his own belief."
    - "Open The Religion of Java only if a preface states his own view. The ethnography itself is other people's religion."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Britannica Kids, Scholars. 'Clifford Geertz.' Born 23 August 1926, San Francisco. Died 30 October 2006, Philadelphia. The Religion of Java, 1960. https://kids.britannica.com/scholars/article/Clifford-Geertz/36294"
    url: "https://kids.britannica.com/scholars/article/Clifford-Geertz/36294"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. Used for the life and the books."
    source_quality: "reference entry"
    used_for: [identity, basics, childhood, contribution, timing, institutions]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "Institute for Advanced Study"
    citation: "Institute for Advanced Study. 'Clifford Geertz: Life.' Born 23 August 1926, San Francisco. Died 30 October 2006. https://www.ias.edu/geertz-life"
    url: "https://www.ias.edu/geertz-life"
    accessed: 2026-12-26
    reliability_note: "The Institute's life page. Used with Britannica for the dates, and for the posts."
    source_quality: "reference entry"
    used_for: [basics, childhood, contribution, institutions]
  - id: S3
    type: secondary
    kind: encyclopedia
    author: "Encyclopedia.com"
    citation: "Encyclopedia.com. 'Geertz, Clifford 1926-2006.' Born 23 August 1926, San Francisco. Died 30 October 2006, Philadelphia. Available Light, 2000. https://www.encyclopedia.com/arts/educational-magazines/geertz-clifford-1926-2006-clifford-james-geertz"
    url: "https://www.encyclopedia.com/arts/educational-magazines/geertz-clifford-1926-2006-clifford-james-geertz"
    accessed: 2026-12-26
    reliability_note: "A reference notice. Used for the death place and the later books."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution]
  - id: S4
    type: primary
    kind: other
    author: "Clifford Geertz"
    year: 2000
    citation: "Geertz, Clifford. Interview with Arun Micheelsen, Institute for Advanced Study, 18 October 2000. HyperGeertz text. http://hypergeertz.at/GeertzTexts/Interview_Micheelsen.htm"
    url: "http://hypergeertz.at/GeertzTexts/Interview_Micheelsen.htm"
    accessed: 2026-12-26
    reliability_note: "His interview, read on a web page. Used to show that the religion passage is about other people. Not used to score an axis."
    source_quality: "unofficial web copy"
    used_for: [worldview]
  - id: S5
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S6
    type: primary
    kind: "published work by the subject"
    author: "Clifford Geertz"
    citation: "Geertz, Clifford. 'Shifting Aims, Moving Targets.' Frazer Lecture. HyperGeertz text. http://hypergeertz.at/GeertzTexts/Shifting_Aims.htm"
    url: "http://hypergeertz.at/GeertzTexts/Shifting_Aims.htm"
    accessed: 2026-12-31
    reliability_note: "His lecture, read on a web page. Used for the sentence that he has no particular religious background or commitment. Not a locus and not a denial of God."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Clifford Geertz

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Clifford James Geertz was born in San Francisco on 23 August 1926 and died in Philadelphia on 30 October 2006 [S1] [S2]. The Religion of Java is 1960 [S1]. In a 2000 interview he discusses other people's religion [S4]. The Frazer lecture says he has no particular religious commitment [S6]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Antioch, Harvard, Chicago, and the Institute for Advanced Study [S1] [S2].

## Contribution and impact

The span used is 1960 to 2000. The coarse band is 20c_late.

## Childhood and education

The Navy service and the degrees are the life pages [S1] [S2]. The childhood church was not stated.

## Adult working worldview

The interview is about how to study religion [S4]. The Frazer lecture says he has no particular religious commitment [S6]. Neither text places God or denies God. He would not plot.

## Heritage (context only)

No heritage line was taken from the pages used.

## Timing

He was 34 in 1960. No axis is scored.

## Lane B notes (labeled belief model)

The work is interpretive anthropology [S2]. No circle was scored. Belief, not a finding.

## Open questions

The autobiographical address in Available Light.

## Research log

- 2026-12-26: Read Britannica Kids, the Institute life page, Encyclopedia.com, and the 2000 Micheelsen interview. The books were not opened.
- 2026-12-31: Read the Frazer lecture. No religious commitment is stated. A moves from unknown to below the bar.
