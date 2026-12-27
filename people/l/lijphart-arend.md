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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the UC San Diego profile, his 2023 curriculum vitae, and two 2020 interviews. A UNKNOWN: he left Christian Science and does not say where God is now. B UNKNOWN: the listed work is political science. Would not plot. Draft, not reviewed."}

identity:
  id: lijphart-arend
  display_name: "Arend Lijphart"
  roster:
    canonical_name: "Arend Lijphart"
    rank: 475
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: political science
    field_bucket: social science
  full_name: {value: "Arend Lijphart", certainty: 1.0, cites: [{source: S1, locator: "Arend Lijphart"}, {source: S2, locator: "AREND LIJPHART"}], how_known: "UC San Diego and the curriculum vitae agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases:
    - {name: "Arend d'Angremond Lijphart", kind: other, cites: [{source: S2, locator: "AREND LIJPHART"}]}

basics:
  birth:
    date: {value: "1936-08-17", certainty: 0.7, cites: [{source: S2, locator: "August 17, 1936"}], how_known: "His curriculum vitae. One source."}
    place: {value: "Apeldoorn, The Netherlands", modern_name: "Apeldoorn, Netherlands", polity_then: "Netherlands", certainty: 0.7, cites: [{source: S2, locator: "Apeldoorn"}], how_known: "His curriculum vitae. One source."}
  death:
    date: {value: UNKNOWN, how_known: "The December 2025 NRC interview describes him as living in San Francisco. Living as of 2026-12-26."}
    place: {value: UNKNOWN, how_known: "Not applicable while living, on the pages used."}
  first_lasting_contribution_year: {value: 1968, certainty: 0.7, cites: [{source: S4, locator: "1968"}], how_known: "The Politics of Accommodation, and the Dutch book Verzuiling, pacificatie en kentering, 1968. The 2020 interview lists both. One source. The books were not opened. UC San Diego names Democracy in Plural Societies, 1977, as a later book."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S4, locator: "1968"}], how_known: "1968 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S2, locator: "The Netherlands"}], how_known: "The Netherlands is Western Europe in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "University of California, San Diego"}], how_known: "The long later post is at UC San Diego. He also taught at Leiden. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S5, locator: "hij"}], how_known: "The NRC interview uses hij."}
  languages_of_work: {value: [English, Dutch], certainty: 0.5, cites: [{source: S4, locator: "The Politics of Accommodation"}, {source: S4, locator: "Verzuiling"}], how_known: "The 1968 books are named in English and Dutch. Held at 0.5."}
  occupations: {value: ["political scientist"], certainty: 0.7, cites: [{source: S1, locator: "Political Science"}], how_known: "UC San Diego."}

contribution:
  primary_domain: politics_statecraft
  era_bucket: 20c_late
  fields: {value: ["comparative politics", "consociational democracy", "electoral systems"], certainty: 0.7, cites: [{source: S4, locator: "1968"}, {source: S1, locator: "1999"}], how_known: "From the 1968 accommodation books to Patterns of Democracy. The window 1968-1999 sits in 20c_late."}
  lasting_original_contributions:
    - {value: "The Politics of Accommodation: Pluralism and Democracy in the Netherlands", year: 1968, kind: work, lasting: "The 2020 interview treats the 1968 books as the start of the consociational argument.", certainty: 0.7, cites: [{source: S4, locator: "1968"}], how_known: "The 2020 interview book list. The book was not opened."}
    - {value: "Democracy in Plural Societies: A Comparative Exploration", year: 1977, kind: work, lasting: "UC San Diego lists the book among the works that made him the leading authority on consociationalism.", certainty: 1.0, cites: [{source: S1, locator: "1977"}, {source: S4, locator: "1977"}], how_known: "UC San Diego and the 2020 interview. The book was not opened."}
    - {value: "Patterns of Democracy: Government Forms and Performance in Thirty-Six Countries", year: 1999, kind: work, lasting: "UC San Diego lists the 1999 book and the 2012 second edition.", certainty: 1.0, cites: [{source: S1, locator: "1999"}, {source: S4, locator: "1999"}], how_known: "UC San Diego and the 2020 interview. The book was not opened."}
  evidence_of_impact:
    - {value: "Johan Skytte Prize in Political Science. President of the American Political Science Association, 1995-96.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Johan Skytte Prize"}, {source: S1, locator: "1995-96"}], how_known: "UC San Diego. The Skytte year is not on that page."}
  major_works:
    - {value: "The Politics of Accommodation", year: 1968, kind: book, certainty: 0.7, cites: [{source: S4, locator: "1968"}], how_known: "The 2020 interview."}
    - {value: "Democracy in Plural Societies", year: 1977, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1977"}, {source: S4, locator: "1977"}], how_known: "UC San Diego and the 2020 interview."}
    - {value: "Patterns of Democracy", year: 1999, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1999"}, {source: S4, locator: "1999"}], how_known: "UC San Diego and the 2020 interview."}
  honours:
    - {value: "Johan Skytte Prize in Political Science.", certainty: 0.7, cites: [{source: S1, locator: "Johan Skytte Prize"}], how_known: "UC San Diego. Year not given there."}
  definition_fit: {value: "clearly meets", rationale: "The accommodation books and Patterns of Democracy are lasting original work in comparative politics.", certainty: 0.7, cites: [{source: S1, locator: "leading authority on consociationalism"}], how_known: "UC San Diego."}

childhood:
  family_religion: {value: "Christian Science. He says he grew up as a Christian Scientist. NRC says his mother was active in the local Christian Science congregation.", certainty: 0.7, cites: [{source: S3, locator: "opgroeide als Christian Scientist"}, {source: S5, locator: "Christian Science-kerkgemeente"}], how_known: "(interview) The 2020 interview and the 2025 NRC interview."}
  family_religious_practice: {value: UNKNOWN, how_known: "The pages describe the church teaching. They do not describe household practice beyond his growing up in it."}
  parents_and_household:
    - {value: "NRC says his father sat on the Heerde council for the VVD.", role: father, certainty: 0.7, cites: [{source: S5, locator: "gemeenteraad in Heerde"}], how_known: "NRC. The father's name was not on the page."}
    - {value: "NRC says his mother was active in the local Christian Science congregation.", role: mother, certainty: 0.7, cites: [{source: S5, locator: "Christian Science-kerkgemeente"}], how_known: "NRC. The mother's name was not on the page."}
  household_circumstances: {value: "He says he grew up on the Veluwe. NRC names Heerde.", certainty: 0.7, cites: [{source: S3, locator: "Veluwe"}, {source: S5, locator: "Heerde"}], how_known: "(interview) The 2020 interview and NRC."}
  schooling:
    - {value: "Gymnasium, Apeldoorn, diploma B, 1955.", stage: "grammar or secondary school", years: "to 1955", certainty: 0.7, cites: [{source: S2, locator: "Gymnasium, Apeldoorn, Netherlands, 1955"}], how_known: "His curriculum vitae."}
    - {value: "Principia College, Elsah, Illinois, B.A., 1958.", stage: university, years: "to 1958", certainty: 0.7, cites: [{source: S2, locator: "Principia College"}], how_known: "His curriculum vitae. He later calls it the Christian Science college."}
    - {value: "Yale University, M.A., 1959, and Ph.D., 1963.", stage: university, years: "1959-1963", certainty: 1.0, cites: [{source: S1, locator: "Yale University, 1963"}, {source: S2, locator: "Yale University, 1963"}], how_known: "UC San Diego and the curriculum vitae."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages. He grew up in the Netherlands."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1968-1999", certainty: 0.7, cites: [{source: S4, locator: "1968"}, {source: S1, locator: "1999"}], how_known: "From the 1968 books to Patterns of Democracy."}
  nominal_affiliations:
    - {value: "In 2020 he says he grew up as a Christian Scientist, attended a Christian Science college, and has not been a Christian Scientist for a long time. He says he and his wife left when they were about 25.", certainty: 0.7, cites: [{source: S3, locator: "geen Christian Scientist meer"}, {source: S4, locator: "Daarna echter geen Christian Scientist meer"}], how_known: "(interview) The 2020 interviews."}
  self_described_science_religion_relation: {value: "In 2020 he says Christian Science presents itself as science as well as a faith, and that unfalsifiable truths drove him toward inductive work. That is a remark about method, not a statement about physical law.", certainty: 0.7, cites: [{source: S3, locator: "niet alleen als geloof ziet, maar ook als wetenschap"}], how_known: "(interview) The 2020 interview."}
  primary_system: {value: UNKNOWN, how_known: "He describes Christian Science teaching in the third person and says he left it. He does not name a later system, and he does not say there is no God."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Against as the adult code: he says he has not been a Christian Scientist for a long time. Christian Science is the childhood church, not a stated adult confession."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "(interview) He reports the Christian Science claim that God is good and almighty, and that evil does not exist. He presents that as the church's teaching. He does not say where God is now, or that there is no God. Leaving the church is not a locus."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of political science. He is not a scientist under P30. The childhood church's claim that illness is an illusion is reported as that church's teaching, not as his adult account of nature. No sentence of his on whether physical events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "The preference for induction over unfalsifiable church truths is a remark about political science method. It does not rank revelation against observation for facts about nature."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "Ik ben als Christian Scientist opgegroeid en in Amerika waar ik ook op een Christian Science college heb gezeten. Daarna echter geen Christian Scientist meer!"
      cites: [{source: S4, locator: "geen Christian Scientist meer"}]
      context: "Email reply quoted at the start of the 8 November 2020 interview."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "(interview) The interviewer's page. A recording was not heard."
    - text: "Mijn vrouw en ik zijn er, net als jullie, uitgestapt toen we ongeveer 25 jaar waren."
      cites: [{source: S3, locator: "ongeveer 25 jaar"}]
      context: "Interview part 2, 22 November 2020."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "(interview) Leaving the church. Not a denial of God."
  changes_over_life:
    - {value: "He says he left Christian Science with his wife at about age 25. The major work begins in 1968, after that departure.", certainty: 0.7, cites: [{source: S3, locator: "ongeveer 25 jaar"}], how_known: "(interview) The 2020 interview."}
  coder_notes: "Coder's call: A and B stay unknown. The Christian Science sentences describe a church he left. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Dutch. He holds Dutch and United States citizenship.", certainty: 0.7, cites: [{source: S2, locator: "U.S. and Netherlands Citizenship"}], how_known: "His curriculum vitae. Context only."}
  religious_heritage_by_birth: {value: "Christian Science, on his own account of his childhood.", certainty: 0.7, cites: [{source: S3, locator: "Christian Scientist"}], how_known: "(interview) Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1968-1999", certainty: 0.7, cites: [{source: S4, locator: "1968"}, {source: S1, locator: "1999"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 32, certainty: 0.7, cites: [{source: S2, locator: "1936"}, {source: S4, locator: "1968"}], how_known: "1968 minus 1936."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S3, locator: "Lijphart"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "He says he had already left Christian Science. No later locus was stated.", certainty: 0.7, cites: [{source: S3, locator: "ongeveer 25 jaar"}], how_known: "(interview) The departure is before the 1968 books."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The listed work is comparative politics. No sentence of his was read that treats nature as a geometric order.", certainty: 0.5, cites: [{source: S1, locator: "comparative politics"}], how_known: "UC San Diego. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Lijphart"}], how_known: "The pages read. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S3, locator: "Lijphart"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A political scientist with A and B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The political-science books are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: none_stated
    detail: "The 2020 interviews were checked. He says he is no longer a Christian Scientist and does not name another church."
    cites: [{source: S3, locator: "geen Christian Scientist meer"}, {source: S4, locator: "geen Christian Scientist meer"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is none_stated, so there is nothing to compare."

institutions:
  - {value: "Principia College", role: "student", kind: university, certainty: 0.7, cites: [{source: S2, locator: "Principia College"}], how_known: "His curriculum vitae."}
  - {value: "Yale University", role: "student", kind: university, certainty: 1.0, cites: [{source: S1, locator: "Yale"}, {source: S2, locator: "Yale"}], how_known: "UC San Diego and the curriculum vitae."}
  - {value: "University of California, Berkeley", role: "assistant professor", kind: university, certainty: 0.7, cites: [{source: S2, locator: "University of California, Berkeley"}], how_known: "His curriculum vitae."}
  - {value: "Leiden University", role: "professor", kind: university, certainty: 0.7, cites: [{source: S2, locator: "University of Leiden"}], how_known: "His curriculum vitae."}
  - {value: "University of California, San Diego", role: "professor emeritus", kind: university, certainty: 1.0, cites: [{source: S1, locator: "San Diego"}, {source: S2, locator: "San Diego"}], how_known: "UC San Diego and the curriculum vitae."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S6, locator: "roster.csv rank 475"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The 1968 books were not opened. The first lasting year rests on the interview book list."
  open_questions:
    - "A sentence of his that places or denies God after leaving Christian Science. That could score A."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "UC San Diego Department of Political Science"
    citation: "UC San Diego. Arend Lijphart, Professor Emeritus of Political Science. Ph.D. Yale University, 1963. Democracy in Plural Societies, 1977. Patterns of Democracy, 1999, 2nd ed. 2012. Johan Skytte Prize. APSA president 1995-96. https://polisci.ucsd.edu/people/faculty/faculty-directory/emeriti-faculty/lijphart-profile.html"
    url: "https://polisci.ucsd.edu/people/faculty/faculty-directory/emeriti-faculty/lijphart-profile.html"
    accessed: 2026-12-26
    reliability_note: "The department profile. Used for the doctorate, the later books, and the honours."
    source_quality: "other"
    used_for: [identity, contribution, childhood, institutions]
  - id: S2
    type: primary
    kind: other
    author: "Arend Lijphart"
    citation: "Lijphart, Arend. Curriculum vitae, November 2023. Born August 17, 1936, Apeldoorn, The Netherlands. Gymnasium Apeldoorn 1955. Principia College B.A. 1958. Yale M.A. 1959, Ph.D. 1963. https://polisci.ucsd.edu/_files/al-cv-november-2023.pdf"
    url: "https://polisci.ucsd.edu/_files/al-cv-november-2023.pdf"
    accessed: 2026-12-26
    reliability_note: "His own curriculum vitae. Used for the birth date, the birth place, and the posts."
    source_quality: "primary / own words"
    used_for: [identity, basics, childhood, institutions, heritage]
  - id: S3
    type: secondary
    kind: other
    author: "Renske Doorenspleet"
    citation: "Doorenspleet, Renske. Ik ben een pacificatie-gelovige. Interview with Arend Lijphart, part 2, 22 November 2020. He grew up as a Christian Scientist, left with his wife at about 25, and describes the church's teaching that God is good and almighty. https://renskedoorenspleet.nl/ik-ben-een-pacificatie-gelovige-interview-met-arend-lijphart-deel-2/"
    url: "https://renskedoorenspleet.nl/ik-ben-een-pacificatie-gelovige-interview-met-arend-lijphart-deel-2/"
    accessed: 2026-12-26
    reliability_note: "The interviewer's published transcript. Used for the childhood church and the departure. The God sentences are his report of church teaching."
    source_quality: "newspaper interview"
    used_for: [childhood, worldview, religion_conformity, heritage]
  - id: S4
    type: secondary
    kind: other
    author: "Renske Doorenspleet"
    citation: "Doorenspleet, Renske. Samen vreedzaam verdeeld zijn. Interview with Arend Lijphart, part 1, 8 November 2020. He writes that he grew up as a Christian Scientist and is no longer one. Book list includes The Politics of Accommodation, 1968, Democracy in Plural Societies, 1977, and Patterns of Democracy, 1999. https://renskedoorenspleet.nl/interview-met-al-deel-1/"
    url: "https://renskedoorenspleet.nl/interview-met-al-deel-1/"
    accessed: 2026-12-26
    reliability_note: "The interviewer's published page, quoting his email. Used for the departure sentence and the 1968 books."
    source_quality: "newspaper interview"
    used_for: [basics, contribution, worldview, religion_conformity]
  - id: S5
    type: secondary
    kind: other
    author: "Milo van Bokkum, NRC"
    citation: "van Bokkum, Milo. Politicoloog Arend Lijphart: De VS waren nooit echt democratisch. NRC, 11 December 2025. He is 89 and lives in San Francisco. His mother was active in the local Christian Science congregation. He left that community as a twenty-year-old. https://www.nrc.nl/nieuws/2025/12/11/de-vs-waren-nooit-echt-democratisch-a4914538"
    url: "https://www.nrc.nl/nieuws/2025/12/11/de-vs-waren-nooit-echt-democratisch-a4914538"
    accessed: 2026-12-26
    reliability_note: "A newspaper interview. Used for the living status, the family church, and the pronoun."
    source_quality: "newspaper interview"
    used_for: [basics, childhood]
  - id: S6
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

# Arend Lijphart

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Arend Lijphart was born in Apeldoorn on 17 August 1936 [S2]. The accommodation books appeared in 1968 [S4]. Patterns of Democracy appeared in 1999 [S1]. In 2020 he says he left Christian Science at about 25 [S3][S4]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Principia, Yale, Berkeley, Leiden, and UC San Diego [S1][S2].

## Contribution and impact

The span used is 1968-1999.

## Childhood and education

He grew up as a Christian Scientist on the Veluwe [S3][S5]. Gymnasium, Principia, and Yale [S2].

## Adult working worldview

He describes Christian Science teaching and says he left that church. He does not say where God is now. A and B are unknown. He would not plot.

## Heritage (context only)

Dutch, with a Christian Science childhood [S2][S3].

## Timing

The age at the first lasting work is 32. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The listed work is comparative politics [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God after the departure from Christian Science.

## Research log

- 2026-12-26: Read the UC San Diego profile, the November 2023 curriculum vitae, the two 2020 interviews, and the December 2025 NRC interview.
