---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-26
  change_log:
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Intel notice, Physics Today, and Encyclopedia.com. A UNKNOWN: no sentence of his on God was read. B BELOW_THRESHOLD: the MOS work is named, and the papers were not opened; a device is not itself a theory (P33). Would not plot. Draft, not reviewed."}

identity:
  id: grove-andy
  display_name: "Andy Grove"
  roster:
    canonical_name: "Andy Grove"
    rank: 461
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: electrical engineering-business
    field_bucket: invention / engineering
  full_name: {value: "Andrew S. Grove", certainty: 0.7, cites: [{source: S1, locator: "Andrew S. Grove"}], how_known: "The Intel notice. One source. Encyclopedia.com gives Andrew Steven Grove."}
  native_name: {value: "András Gróf", certainty: 0.7, cites: [{source: S1, locator: "András Gróf"}], how_known: "The Intel notice. One source."}
  aliases:
    - {name: "Andy Grove", kind: other, cites: [{source: S1, locator: "Andy Grove"}]}

basics:
  birth:
    date: {value: "1936-09-02", certainty: 0.7, cites: [{source: S3, locator: "September 2, 1936"}], how_known: "Encyclopedia.com. One source. Intel gives the year only."}
    place: {value: "Budapest, Hungary", modern_name: "Budapest, Hungary", polity_then: "Hungary", certainty: 1.0, cites: [{source: S1, locator: "Budapest"}, {source: S3, locator: "Budapest"}], how_known: "Intel and Encyclopedia.com agree."}
  death:
    date: {value: "2016-03-21", certainty: 1.0, cites: [{source: S1, locator: "today"}, {source: S2, locator: "March 21"}], how_known: "Intel's notice is dated March 21, 2016, and says he passed away today. Physics Today says March 21."}
    place: {value: UNKNOWN, how_known: "The pages opened do not name the place of death."}
  first_lasting_contribution_year: {value: 1967, certainty: 0.7, cites: [{source: S3, locator: "1967"}], how_known: "Physics and Technology of Semiconductor Devices, 1967. Encyclopedia.com. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S3, locator: "1967"}], how_known: "1967 is in this bucket (P2)."}
  region_of_birth: {value: "Eastern Europe", certainty: 1.0, cites: [{source: S1, locator: "Hungary"}, {source: S3, locator: "Hungary"}], how_known: "Hungary is Eastern Europe."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Intel"}], how_known: "The Intel work is in California. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "his"}], how_known: "The Intel notice uses his."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S3, locator: "High Output Management"}], how_known: "The books named are in English. Held at 0.5."}
  occupations: {value: ["engineer", "business executive"], certainty: 0.7, cites: [{source: S1, locator: "engineer"}, {source: S3, locator: "Chairman"}], how_known: "Intel and Encyclopedia.com."}

contribution:
  primary_domain: engineering
  era_bucket: 20c_late
  fields: {value: ["semiconductor devices", "Intel management", "microprocessors"], certainty: 0.7, cites: [{source: S3, locator: "1967"}, {source: S1, locator: "1987"}], how_known: "From the 1967 textbook to the Intel years. The window sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Physics and Technology of Semiconductor Devices", year: 1967, kind: work, lasting: "Encyclopedia.com lists the textbook. Physics Today says his early MOS research helped set the stage for microprocessors.", certainty: 0.7, cites: [{source: S3, locator: "1967"}, {source: S2, locator: "MOS"}], how_known: "Encyclopedia.com and Physics Today. The book was not opened."}
    - {value: "High Output Management", year: 1983, kind: work, lasting: "Intel calls it one of the most highly regarded management books.", certainty: 0.7, cites: [{source: S1, locator: "1983"}], how_known: "The Intel notice. The book was not opened."}
    - {value: "Only the Paranoid Survive", year: 1996, kind: work, lasting: "Encyclopedia.com dates the book 1996. Intel dates it 1999.", certainty: 0.5, cites: [{source: S3, locator: "1996"}, {source: S1, locator: "1999"}], how_known: "The two pages disagree on the year. Held at 0.5."}
  evidence_of_impact:
    - {value: "Intel president from 1979 and chief executive from 1987.", kind: other, certainty: 0.7, cites: [{source: S1, locator: "1987"}], how_known: "The Intel notice."}
  major_works:
    - {value: "Physics and Technology of Semiconductor Devices", year: 1967, kind: book, certainty: 0.7, cites: [{source: S3, locator: "1967"}], how_known: "Encyclopedia.com."}
    - {value: "High Output Management", year: 1983, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1983"}], how_known: "The Intel notice."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The semiconductor textbook and the Intel leadership are lasting original work in engineering and business.", certainty: 0.7, cites: [{source: S1, locator: "influential figures"}], how_known: "The Intel notice."}

childhood:
  family_religion: {value: "Encyclopedia.com says he was born into a not religious Jewish family.", certainty: 0.7, cites: [{source: S3, locator: "not religious Jewish family"}], how_known: "Encyclopedia.com. One source."}
  family_religious_practice: {value: UNKNOWN, how_known: "The page says the family was not religious. It does not describe practice."}
  parents_and_household:
    - {value: "Son of George, a dairyman, and Maria, a bookkeeper.", certainty: 0.7, cites: [{source: S3, locator: "George"}], how_known: "Encyclopedia.com."}
  household_circumstances: {value: "Encyclopedia.com says he and his mother hid under false names with a Christian family during the 1944 roundups.", certainty: 0.7, cites: [{source: S3, locator: "false names"}], how_known: "Encyclopedia.com."}
  schooling:
    - {value: "City College of New York, B.S., 1960.", stage: university, years: "1957-1960", certainty: 0.7, cites: [{source: S3, locator: "1960"}], how_known: "Encyclopedia.com. Intel says he studied chemical engineering there."}
    - {value: "Ph.D., 1963. Intel and the Encyclopedia.com header say Berkeley. The Encyclopedia.com narrative says Stanford.", stage: university, years: "to 1963", certainty: 0.5, cites: [{source: S1, locator: "Berkeley"}, {source: S3, locator: "Stanford"}], how_known: "The pages disagree. Held at 0.5."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages. Hungarian is not stated."}
  notable_events:
    - {value: "Fled Hungary in 1956 and immigrated to the United States.", certainty: 0.7, cites: [{source: S1, locator: "1956-7"}], how_known: "The Intel notice."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1967-1996", certainty: 0.5, cites: [{source: S3, locator: "1967"}, {source: S3, locator: "1996"}], how_known: "From the semiconductor textbook to Only the Paranoid Survive. The end year is held at 0.5 because Intel dates that book 1999."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened.", note: "The family is described as not religious. That is heritage, not his adult code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: JUDA, reason: "The Jewish family. Not stated as an adult confession."}
    - {code: ATHE, reason: "Not stated on the pages opened."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). Physics Today names early MOS research. Encyclopedia.com lists the 1967 textbook. A device is not itself a theory or result about natural systems (P33). The papers were not opened, and no sentence of his on law and exception was read. B stays below the bar.", note: "The MOS sentence was the passage checked."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "B stays below the bar. He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A stays unknown. Coder's call: B stays below the bar. The MOS work was not opened, and P33 keeps a device from scoring B by itself. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born András Gróf in Budapest.", certainty: 0.7, cites: [{source: S1, locator: "András Gróf"}], how_known: "The Intel notice. Context only."}
  religious_heritage_by_birth: {value: "Not religious Jewish family, on Encyclopedia.com.", certainty: 0.7, cites: [{source: S3, locator: "Jewish family"}], how_known: "Encyclopedia.com. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1967-1996", certainty: 0.5, cites: [{source: S3, locator: "1967"}, {source: S3, locator: "1996"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 31, certainty: 0.7, cites: [{source: S3, locator: "1936"}, {source: S3, locator: "1967"}], how_known: "1967 minus 1936."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown and B stays below the bar.", certainty: 0.7, cites: [{source: S2, locator: "MOS"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The 1967 book is a textbook on semiconductor devices. The papers were not opened.", certainty: 0.5, cites: [{source: S3, locator: "1967"}], how_known: "Encyclopedia.com. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "chemical engineering"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Grove"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. An engineer with A unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Intel notice is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation."
  conformity_pressure:
    level: unknown
    evidence: "Encyclopedia.com records persecution as a Jew in wartime Hungary. That is persecution by descent. The pages do not document a later sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "City College of New York", role: "student", kind: university, years: "to 1960", certainty: 0.7, cites: [{source: S3, locator: "City College"}], how_known: "Encyclopedia.com."}
  - {value: "Fairchild Semiconductor", role: "researcher", kind: commercial, years: "1963-1968", certainty: 0.7, cites: [{source: S1, locator: "Fairchild"}], how_known: "The Intel notice."}
  - {value: "Intel Corporation", role: "president, then chief executive, then chairman", kind: commercial, years: "1968-2005", certainty: 0.7, cites: [{source: S1, locator: "Intel"}], how_known: "The Intel notice."}
collaborators:
  - {value: "Gordon Moore", relation: "mentor or employer", certainty: 0.7, cites: [{source: S1, locator: "Gordon Moore"}], how_known: "The Intel notice."}
  - {value: "Robert Noyce", relation: collaborator, roster_id: noyce-robert, certainty: 0.7, cites: [{source: S1, locator: "Robert Noyce"}], how_known: "The Intel notice."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 461"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Intel and the Encyclopedia.com header place the Ph.D. at Berkeley. The Encyclopedia.com narrative places it at Stanford."
    - "Encyclopedia.com dates Only the Paranoid Survive 1996. Intel dates it 1999."
    - "The death place was not on the pages opened."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."
    - "The MOS papers, opened. That could bear on B under P30 and P33."
    - "The death place."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "Intel Corporation"
    citation: "Intel Corporation. 'Andrew S. Grove 1936-2016.' 21 March 2016. Born András Gróf in Budapest. Ph.D. Berkeley, 1963. President 1979. CEO 1987. High Output Management, 1983. Only the Paranoid Survive, 1999. https://www.intc.com/news-events/press-releases/detail/284/andrew-s-grove-1936-2016"
    url: "https://www.intc.com/news-events/press-releases/detail/284/andrew-s-grove-1936-2016"
    accessed: 2026-12-26
    reliability_note: "The company's notice. Used for the death day, the birthplace, the Berkeley doctorate, and the Intel posts."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: secondary
    kind: other
    author: "Physics Today"
    citation: "Physics Today. 'Andrew S. Grove.' 22 March 2016. Died on March 21 at the age of 79. Early research into MOS devices. https://physicstoday.aip.org/obituaries/andrew-s-grove"
    url: "https://physicstoday.aip.org/obituaries/andrew-s-grove"
    accessed: 2026-12-26
    reliability_note: "A short obituary note. Used for the death day and the MOS sentence."
    source_quality: "other"
    used_for: [basics, contribution, worldview]
  - id: S3
    type: tertiary
    kind: encyclopedia
    author: "Encyclopedia.com"
    citation: "Encyclopedia.com. 'Grove, Andy.' Born September 2, 1936, Budapest. City College, B.S., 1960. Physics and Technology of Semiconductor Devices, 1967. Only the Paranoid Survive, 1996. Not religious Jewish family. https://www.encyclopedia.com/people/social-sciences-and-law/business-leaders/andrew-s-grove"
    url: "https://www.encyclopedia.com/people/social-sciences-and-law/business-leaders/andrew-s-grove"
    accessed: 2026-12-26
    reliability_note: "A reference entry. The header and the narrative disagree on the doctoral university. Used for the birth day, the family, and the 1967 book."
    source_quality: "reference entry"
    used_for: [basics, contribution, childhood, heritage]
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

# Andy Grove

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Andrew S. Grove was born on 2 September 1936 in Budapest and died on 21 March 2016 [S1][S2][S3]. Physics and Technology of Semiconductor Devices appeared in 1967 [S3]. A is unknown. B stays below the bar. He would not plot. The chart image was not redrawn.

## Life and work

City College, Fairchild, and Intel [S1][S3].

## Contribution and impact

The span used is 1967-1996. The coarse band is 20c_late.

## Childhood and education

Encyclopedia.com says the family was a not religious Jewish family [S3]. City College, then a doctorate in 1963 [S1][S3].

## Adult working worldview

No sentence of his on God was opened. A is unknown. B stays below the bar. He would not plot.

## Heritage (context only)

The Jewish family is the heritage line [S3]. Context only.

## Timing

The age at the first lasting work is 31. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The 1967 book is a textbook on devices [S3]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. The MOS papers. The death place.

## Research log

- 2026-12-26: Read the Intel notice, the Physics Today note, and Encyclopedia.com.
