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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the family obituary, the AHA notice, and NCSE. A BELOW_THRESHOLD: he calls himself an agnostic and declines the claim that there is no God. B UNKNOWN: the listed work is history of science. Would not plot. Draft, not reviewed."}

identity:
  id: numbers-ronald
  display_name: "Ronald Numbers"
  roster:
    canonical_name: "Ronald Numbers"
    rank: 1203
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-history
    field_bucket: history
  full_name: {value: "Ronald L. Numbers", certainty: 1.0, cites: [{source: S1, locator: "Ronald L. Numbers"}, {source: S2, locator: "Ronald L. Numbers"}], how_known: "The family obituary and the AHA notice agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1942-06-03", certainty: 1.0, cites: [{source: S1, locator: "June 3, 1942"}, {source: S3, locator: "June 3, 1942"}], how_known: "The family obituary and NCSE agree."}
    place: {value: "Boulder, Colorado", modern_name: "Boulder, Colorado, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S3, locator: "Boulder, Colorado"}], how_known: "NCSE. One source. The family obituary does not name the birth place."}
  death:
    date: {value: "2023-07-24", certainty: 0.5, cites: [{source: S1, locator: "July 24, 2023"}, {source: S2, locator: "July 24, 2023"}], how_known: "The family obituary and the AHA notice give 24 July 2023. NCSE gives 23 July. Held at 0.5.", alternatives: [{value: "2023-07-23", cites: [{source: S3, locator: "July 23, 2023"}], note: "NCSE, citing the Wisconsin State Journal."}]}
    place: {value: "Madison, Wisconsin", modern_name: "Madison, Wisconsin, United States", certainty: 0.7, cites: [{source: S1, locator: "at his home"}], how_known: "The family obituary. The home is in Madison."}
  first_lasting_contribution_year: {value: 1976, certainty: 0.7, cites: [{source: S2, locator: "1976"}], how_known: "Prophetess of Health, Harper and Row, 1976. The AHA notice. One source. The book was not opened."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1976"}], how_known: "1976 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S3, locator: "Colorado"}], how_known: "Colorado is in the United States, North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Wisconsin"}], how_known: "The long post is at Wisconsin. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He taught"}], how_known: "The family obituary uses he."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S2, locator: "Prophetess of Health"}], how_known: "The books named are in English. Held at 0.5."}
  occupations: {value: ["historian of science"], certainty: 0.7, cites: [{source: S2, locator: "Historian of Science"}], how_known: "The AHA notice."}

contribution:
  primary_domain: history
  era_bucket: 20c_late
  fields: {value: ["history of science", "history of medicine", "history of creationism"], certainty: 0.7, cites: [{source: S2, locator: "1976"}, {source: S2, locator: "1992"}], how_known: "From Prophetess of Health to The Creationists. The dated window 1976-1992 sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Prophetess of Health: A Study of Ellen G. White", year: 1976, kind: work, lasting: "The AHA notice calls it his first published book and a break with the Adventist account of White.", certainty: 0.7, cites: [{source: S2, locator: "1976"}], how_known: "The AHA notice. The book was not opened."}
    - {value: "The Creationists: From Scientific Creationism to Intelligent Design", year: 1992, kind: work, lasting: "The AHA notice records the Outler Prize for this study.", certainty: 0.7, cites: [{source: S2, locator: "1992"}], how_known: "The AHA notice. The book was not opened."}
  evidence_of_impact:
    - {value: "George Sarton Medal. Albert C. Outler Prize for The Creationists.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "Sarton Medal"}, {source: S2, locator: "Outler Prize"}], how_known: "The AHA notice. The Sarton year is not on that page."}
  major_works:
    - {value: "Prophetess of Health", year: 1976, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1976"}], how_known: "The AHA notice."}
    - {value: "The Creationists", year: 1992, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1992"}], how_known: "The AHA notice."}
  honours:
    - {value: "George Sarton Medal.", certainty: 0.7, cites: [{source: S2, locator: "Sarton Medal"}], how_known: "The AHA notice. Year not given there."}
  definition_fit: {value: "clearly meets", rationale: "Prophetess of Health and The Creationists are lasting original work in the history of science and religion.", certainty: 0.7, cites: [{source: S2, locator: "extraordinary scholarly impact"}], how_known: "The AHA notice."}

childhood:
  family_religion: {value: "Seventh-day Adventist. His father and grandfather were church leaders.", certainty: 0.7, cites: [{source: S2, locator: "Seventh-day Adventist family"}], how_known: "The AHA notice."}
  family_religious_practice: {value: "The family obituary calls the household strict.", certainty: 0.7, cites: [{source: S1, locator: "strict Seventh-day Adventist household"}], how_known: "The family obituary."}
  parents_and_household:
    - {value: "Father Raymond W. Numbers.", role: father, certainty: 0.7, cites: [{source: S1, locator: "Raymond W. Numbers"}], how_known: "The family obituary."}
    - {value: "Mother Lois Numbers, maiden name Branson.", role: mother, certainty: 0.7, cites: [{source: S1, locator: "Lois (Branson) Numbers"}], how_known: "The family obituary."}
  household_circumstances: {value: "He grew up in the United States and Jamaica.", certainty: 0.7, cites: [{source: S1, locator: "U.S and Jamaica"}], how_known: "The family obituary."}
  schooling:
    - {value: "Southern Missionary College, B.A. in mathematics and physics, 1963.", stage: university, years: "to 1963", certainty: 0.7, cites: [{source: S2, locator: "1963"}], how_known: "The AHA notice."}
    - {value: "Florida State University, M.A., 1965.", stage: university, years: "to 1965", certainty: 0.7, cites: [{source: S1, locator: "1965"}], how_known: "The family obituary."}
    - {value: "University of California, Berkeley, Ph.D. in the history of science, 1969.", stage: university, years: "to 1969", certainty: 0.7, cites: [{source: S1, locator: "1969"}], how_known: "The family obituary."}
  early_mathematics: {value: "advanced mathematics", certainty: 0.7, cites: [{source: S2, locator: "mathematics and physics"}], how_known: "The college degree included mathematics. The school syllabus is not described."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "College study of mathematics and physics.", certainty: 0.7, cites: [{source: S2, locator: "physics"}], how_known: "The AHA notice."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1976-1992", certainty: 0.7, cites: [{source: S2, locator: "1976"}, {source: S2, locator: "1992"}], how_known: "From Prophetess of Health to The Creationists."}
  nominal_affiliations:
    - {value: "In 2007 he says he does not have religious beliefs, declines the atheist claim that there is no God, and says agnostic would be best for him.", certainty: 0.7, cites: [{source: S4, locator: "agnostic"}], how_known: "(interview) The Salon interview."}
    - {value: "In 2008 he says that when he has to identify himself, he identifies himself as an agnostic.", certainty: 0.7, cites: [{source: S5, locator: "I identify myself as an agnostic"}], how_known: "(interview) Spectrum."}
  self_described_science_religion_relation: {value: "In the 2019 interview he says conflict does not capture any essential relationship between science and religion. That is a historian's claim about the past, not a score on whether events have exceptions.", certainty: 0.7, cites: [{source: S6, locator: "any essential relationship"}], how_known: "(interview) Faith and Leadership."}
  primary_system: {value: AGNOS, basis: recorded_interview, certainty: 0.7, cites: [{source: S4, locator: "agnostic"}, {source: S5, locator: "agnostic"}], how_known: "(interview) Two interviews. He calls himself an agnostic and declines the atheist claim. The 2007 and 2008 interviews are after the 1976-1992 span. P31: evidence from any adult year counts unless a change is documented. The change from Adventism is documented, and the agnostic label is the later phase.", alternatives: []}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: AGNOS, reason: "His own label in two interviews."}
    - {code: ATHE, reason: "Against: he says atheism is a belief that there is no God, and that he does not think he is an atheist."}
    - {code: CHRIST, reason: "Against: asked in 2019 whether he considers himself a Christian, he says no."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "(interview) P20 and P38: an agnostic with no stated disbelief stays BELOW_THRESHOLD. He says he does not have religious beliefs. Asked whether he is an atheist, he says he does not think so, because that is a belief that there is no God. He does not say that there is no God.", note: "The agnostic sentences are the evidence."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of history. In 2008 he says it was not appropriate for him as a historian to appeal to the supernatural. That is a rule of historical method, not a statement about whether physical events have exceptions."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "The historian's refusal to appeal to the supernatural is a method for history. It does not rank revelation against observation for questions of fact about nature."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A stays below the bar, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "I don't have any."
      cites: [{source: S4, locator: "I don't have any"}]
      context: "Salon interview, 2 January 2007, answering what his religious beliefs are now."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "(interview) The magazine page. A recording was not heard."
    - text: "I don't think so. I think that's a belief — that there's no God. I really wanted to have religious beliefs for a long time. I miss not having the certainty of religious knowledge that I grew up with. But after a number of years of trying to resolve these issues, I decided they're not resolvable. So I think the term “agnostic” would be best for me."
      cites: [{source: S4, locator: "there's no God"}]
      context: "The same interview, answering whether he is an atheist."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "(interview) The curly quotation marks are the page's."
    - text: "But when I have to identify myself, I identify myself as an agnostic."
      cites: [{source: S5, locator: "I identify myself as an agnostic"}]
      context: "Spectrum interview, republished in 2023 from 2008."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "(interview) The magazine page."
  changes_over_life:
    - {value: "Raised Seventh-day Adventist. The obituaries and his interviews describe a later departure from that church and an agnostic self-description.", certainty: 0.7, cites: [{source: S2, locator: "faith to agnosticism"}, {source: S5, locator: "agnostic"}], how_known: "The AHA notice is a secondary account of the change. The 2008 interview is his own later label."}
  coder_notes: "Coder's call: primary system AGNOS. A stays below the bar because he declines the claim that there is no God. B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not name a communal heritage beyond the Adventist family."}
  religious_heritage_by_birth: {value: "Seventh-day Adventist family.", certainty: 0.7, cites: [{source: S2, locator: "Seventh-day Adventist family"}], how_known: "The AHA notice. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1976-1992", certainty: 0.7, cites: [{source: S2, locator: "1976"}, {source: S2, locator: "1992"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 34, certainty: 0.7, cites: [{source: S1, locator: "1942"}, {source: S2, locator: "1976"}], how_known: "1976 minus 1942."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The agnostic sentences are a suspension."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. B is unknown.", certainty: 0.7, cites: [{source: S4, locator: "agnostic"}], how_known: "The interviews."}
  worldview_during_major_work: {value: "The agnostic interviews are 2007 and 2008, after the 1976-1992 span. The 1976 book is the documented break with the Adventist account.", certainty: 0.5, cites: [{source: S2, locator: "1976"}, {source: S4, locator: "2007"}], how_known: "The span and the interview dates."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history of science.", certainty: 0.7, cites: [{source: S2, locator: "Historian of Science"}], how_known: "The AHA notice. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S2, locator: "Berkeley"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "He suspends the question of God. He does not identify a God with the world, and he does not deny one.", certainty: 0.5, cites: [{source: S4, locator: "agnostic"}], how_known: "The interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. An agnostic suspension with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The interviews are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "In 2007 and 2008 he calls himself an agnostic and says he does not have religious beliefs."
    cites: [{source: S4, locator: "agnostic"}, {source: S5, locator: "agnostic"}]
  conformity_pressure:
    level: moderate
    evidence: "In 1974 the Loma Linda board voted not to retain him after Prophetess of Health. Loss of post."
    cites: [{source: S5, locator: "voted not to retain me"}]
  practice_gap:
    gap: mixed
    evidence: "He says he does not consider himself an Adventist, and that he remains a member of the Loma Linda University church because he promised friends he would not step down."
    cites: [{source: S5, locator: "still a member"}]

institutions:
  - {value: "Southern Missionary College", role: "student", kind: university, years: "to 1963", certainty: 0.7, cites: [{source: S2, locator: "Southern Missionary College"}], how_known: "The AHA notice."}
  - {value: "Florida State University", role: "student", kind: university, years: "to 1965", certainty: 0.7, cites: [{source: S1, locator: "Florida State"}], how_known: "The family obituary."}
  - {value: "University of California, Berkeley", role: "student", kind: university, years: "to 1969", certainty: 0.7, cites: [{source: S1, locator: "Berkeley"}], how_known: "The family obituary."}
  - {value: "Loma Linda University", role: "assistant professor", kind: university, years: "1970-1974", certainty: 0.7, cites: [{source: S2, locator: "1970-74"}], how_known: "The AHA notice."}
  - {value: "University of Wisconsin-Madison", role: "professor, later emeritus", kind: university, years: "1974-2013", certainty: 0.7, cites: [{source: S2, locator: "1974"}, {source: S1, locator: "2013"}], how_known: "The AHA notice and the family obituary."}
collaborators:
  - {value: "David C. Lindberg, coeditor of the Cambridge History of Science", relation: collaborator, roster_id: lindberg-david, certainty: 0.7, cites: [{source: S2, locator: "David C. Lindberg"}], how_known: "The AHA notice."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S7, locator: "roster.csv rank 1203"}], how_known: "The study roster."}
  controversies:
    - {value: "Prophetess of Health led to his departure from Loma Linda and a public dispute with the White Estate.", certainty: 0.7, cites: [{source: S5, locator: "White Estate"}], how_known: "Spectrum, his own account."}
  data_quality_flags:
    - "The death day is 24 July 2023 on the family obituary and the AHA notice, and 23 July on NCSE."
    - "The Sarton Medal year was not on the AHA page."
  open_questions:
    - "A sentence of his that says there is no God, or that places one. That could score A."
    - "A sentence of his on whether physical events have exceptions. That could score B."

sources:
  - id: S1
    type: secondary
    kind: other
    author: "Madison.com, family obituary"
    citation: "Madison.com. 'Ronald L. Numbers.' 30 July 2023. June 3, 1942 - July 24, 2023. Died at his home in Madison. Parents Raymond W. Numbers and Lois (Branson) Numbers. Florida State 1965. Berkeley Ph.D. 1969. Wisconsin from 1974, retired 2013. https://www.legacy.com/us/obituaries/madison/name/ronald-numbers-obituary?id=52584253"
    url: "https://www.legacy.com/us/obituaries/madison/name/ronald-numbers-obituary?id=52584253"
    accessed: 2026-12-26
    reliability_note: "A family obituary. Used for the birth and death dates, the parents, and the degrees."
    source_quality: "other"
    used_for: [identity, basics, childhood, institutions]
  - id: S2
    type: secondary
    kind: other
    author: "Judith Walzer Leavitt, American Historical Association"
    citation: "Leavitt, Judith Walzer. 'Ronald L. Numbers (1942-2023).' Perspectives on History, November 2023. Died 24 July 2023. Prophetess of Health, 1976. The Creationists, 1992. Loma Linda 1970-74. Wisconsin from 1974. https://www.historians.org/perspectives-article/ronald-l-numbers-1942-2023-historian-of-science-medicine-and-religion-aha-50-year-member-november-2023/"
    url: "https://www.historians.org/perspectives-article/ronald-l-numbers-1942-2023-historian-of-science-medicine-and-religion-aha-50-year-member-november-2023/"
    accessed: 2026-12-26
    reliability_note: "A signed memorial by a Wisconsin colleague. Used for the books, the posts, and the family religion. The agnosticism sentence is the author's, not his."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, worldview, institutions]
  - id: S3
    type: secondary
    kind: other
    author: "Glenn Branch, National Center for Science Education"
    citation: "Branch, Glenn. 'Ronald L. Numbers, the leading historian of creationism, dies at 81.' NCSE, 4 August 2023. Born in Boulder, Colorado, on June 3, 1942. Died on July 23, 2023. https://ncse.ngo/ronald-l-numbers-leading-historian-creationism-dies-81"
    url: "https://ncse.ngo/ronald-l-numbers-leading-historian-creationism-dies-81"
    accessed: 2026-12-26
    reliability_note: "An organizational notice. Used for the birth place. The death day disagrees with the family obituary."
    source_quality: "other"
    used_for: [basics]
  - id: S4
    type: primary
    kind: other
    author: "Ronald Numbers, interviewed by Steve Paulson"
    citation: "Paulson, Steve. 'Seeing the light — of science.' Salon, 2 January 2007. Numbers: 'I don't have any.' 'I think that's a belief — that there's no God.' 'the term \"agnostic\" would be best for me.' https://www.salon.com/2007/01/02/numbers_12/"
    url: "https://www.salon.com/2007/01/02/numbers_12/"
    accessed: 2026-12-26
    reliability_note: "A published interview. Used for the agnostic sentences. A recording was not heard."
    source_quality: "newspaper interview"
    used_for: [worldview, religion_conformity]
  - id: S5
    type: primary
    kind: other
    author: "Ronald Numbers, interviewed by Alita Byrd"
    citation: "Byrd, Alita. 'An Interview with Ronald Numbers.' Spectrum, republished 26 July 2023 from 2008. 'I identify myself as an agnostic.' Loma Linda board voted not to retain him. Still a member of the Loma Linda University church by promise. https://spectrummagazine.org/news/republished-2008-interview-ronald-numbers/"
    url: "https://spectrummagazine.org/news/republished-2008-interview-ronald-numbers/"
    accessed: 2026-12-26
    reliability_note: "A published interview. Used for the agnostic label, the loss of post, and the church membership."
    source_quality: "newspaper interview"
    used_for: [worldview, religion_conformity]
  - id: S6
    type: primary
    kind: other
    author: "Ronald Numbers, interviewed by Faith and Leadership"
    citation: "Faith and Leadership. 'Ronald Numbers: There is no inevitable conflict between science and religion.' 30 April 2019. Asked whether he considers himself a Christian, he says no, and that he came out as an agnostic. https://faithandleadership.com/ronald-numbers-there-no-inevitable-conflict-between-science-and-religion"
    url: "https://faithandleadership.com/ronald-numbers-there-no-inevitable-conflict-between-science-and-religion"
    accessed: 2026-12-26
    reliability_note: "A published interview. Used for the Christian question and the historian's claim about conflict."
    source_quality: "newspaper interview"
    used_for: [worldview]
  - id: S7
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

# Ronald Numbers

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Ronald Numbers was born on 3 June 1942 and died in July 2023 [S1][S3]. Prophetess of Health appeared in 1976 [S2]. He calls himself an agnostic and declines the claim that there is no God [S4]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Adventist schools, Berkeley, Loma Linda, and Wisconsin [S1][S2].

## Contribution and impact

The span used is 1976-1992. The coarse band is 20c_late.

## Childhood and education

A strict Adventist household [S1][S2]. Boulder on the NCSE notice [S3].

## Adult working worldview

He calls himself an agnostic and says atheism is a belief that there is no God [S4][S5]. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

The Adventist family is the heritage line [S2]. Context only.

## Timing

The age at the first lasting work is 34. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history of science [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. A sentence on whether events have exceptions.

## Research log

- 2026-12-26: Read the family obituary, the AHA notice, NCSE, and the 2007, 2008, and 2019 interviews.
