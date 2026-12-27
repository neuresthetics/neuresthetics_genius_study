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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the ACM Turing Award page, the Weizmann profile, and the Royal Society. A UNKNOWN: no sentence of his on God was read. B UNKNOWN: the listed work is cryptography, and no statement of his on physical law was read. Would not plot. Draft, not reviewed."}

identity:
  id: shamir-adi
  display_name: "Adi Shamir"
  roster:
    canonical_name: "Adi Shamir"
    rank: 421
    F: 1
    models: [GPT]
    band: "single-source (1)"
    status: core
    field: cryptography
    field_bucket: computer science / AI
  full_name: {value: "Adi Shamir", certainty: 1.0, cites: [{source: S1, locator: "Adi Shamir"}, {source: S3, locator: "Adi Shamir"}], how_known: "ACM and the Royal Society agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters. The Hebrew printing was not opened."}
  aliases: []

basics:
  birth:
    date: {value: "1952-07-06", certainty: 0.7, cites: [{source: S1, locator: "July 6, 1952"}], how_known: "The ACM Turing Award page. One source. The Royal Society gives the year 1952 only."}
    place: {value: "Tel Aviv, Israel", modern_name: "Tel Aviv, Israel", polity_then: "Israel", certainty: 0.7, cites: [{source: S1, locator: "Tel Aviv, Israel"}], how_known: "ACM. One source."}
  death:
    date: {value: UNKNOWN, how_known: "The Weizmann profile lists him as professor. Living as of 2026-12-26."}
    place: {value: UNKNOWN, how_known: "Not applicable while living, on the pages used."}
  first_lasting_contribution_year: {value: 1977, certainty: 0.7, cites: [{source: S1, locator: "1977"}], how_known: "A method for obtaining digital signatures and public-key cryptosystems, 1977. ACM. One source. The paper was not opened."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1977"}], how_known: "1977 is in this bucket (P2)."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Israel"}], how_known: "Israel is Middle East and North Africa in regions.csv."}
  region_of_work: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S2, locator: "Weizmann"}], how_known: "The long post is at the Weizmann Institute. Israel is Middle East and North Africa. The MIT years are in North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S3, locator: "He"}], how_known: "The Royal Society uses he."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "public-key cryptosystems"}], how_known: "The 1977 paper named is in English. Held at 0.5."}
  occupations: {value: ["cryptographer", "computer scientist"], certainty: 0.7, cites: [{source: S1, locator: "cryptographer"}], how_known: "ACM."}

contribution:
  primary_domain: computer_science
  era_bucket: 20c_late
  fields: {value: ["cryptography", "cryptanalysis"], certainty: 0.7, cites: [{source: S1, locator: "1977"}, {source: S1, locator: "differential cryptanalysis"}], how_known: "From the RSA paper to differential cryptanalysis. ACM dates the public book with Biham to 1993. The window 1977-1993 sits in 20c_late."}
  lasting_original_contributions:
    - {value: "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems, with Ronald Rivest and Leonard Adleman", year: 1977, kind: work, lasting: "ACM cites the 1977 paper as the practical public-key method.", certainty: 0.7, cites: [{source: S1, locator: "1977"}], how_known: "ACM. The paper was not opened."}
    - {value: "Differential cryptanalysis of the Data Encryption Standard, with Eli Biham", year: 1993, kind: work, lasting: "ACM says he and Biham are usually given credit for differential cryptanalysis, and dates their book to 1993.", certainty: 0.7, cites: [{source: S1, locator: "1993"}], how_known: "ACM. The book was not opened."}
  evidence_of_impact:
    - {value: "ACM Turing Award, 2002, with Rivest and Adleman.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "2002"}], how_known: "ACM."}
  major_works:
    - {value: "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems", year: 1977, kind: "paper or paper series", certainty: 0.7, cites: [{source: S1, locator: "1977"}], how_known: "ACM."}
  honours:
    - {value: "ACM Turing Award, 2002.", certainty: 0.7, cites: [{source: S1, locator: "2002"}], how_known: "ACM."}
    - {value: "Israel Prize, 2008.", certainty: 0.7, cites: [{source: S1, locator: "Israel Prize (2008)"}], how_known: "ACM."}
  definition_fit: {value: "clearly meets", rationale: "RSA and differential cryptanalysis are lasting original work in cryptography.", certainty: 0.7, cites: [{source: S1, locator: "useful in practice"}], how_known: "ACM."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe the household."}
  schooling:
    - {value: "Tel Aviv University, B.Sc. in mathematics, 1973.", stage: university, years: "to 1973", certainty: 0.7, cites: [{source: S1, locator: "1973"}], how_known: "ACM."}
    - {value: "Weizmann Institute, M.Sc. in computer science, 1975, and Ph.D., 1977.", stage: university, years: "1975-1977", certainty: 0.7, cites: [{source: S1, locator: "1977"}], how_known: "ACM."}
  early_mathematics: {value: "advanced mathematics", certainty: 0.7, cites: [{source: S1, locator: "mathematics"}], how_known: "The bachelor's degree was in mathematics. The school syllabus is not described."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1977-1993", certainty: 0.7, cites: [{source: S1, locator: "1977"}, {source: S1, locator: "1993"}], how_known: "From the RSA paper to the differential cryptanalysis book."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: JUDA, reason: "Not stated. Israeli birth is not a confession."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are cryptography. P16: a statement about nature is required, and pure mathematics alone does not score B. RSA rests on the difficulty of factoring large integers. That is a mathematical claim, not a statement about whether physical events have exceptions. No sentence of his on physical law was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not name a communal heritage beyond Israeli birth."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1977-1993", certainty: 0.7, cites: [{source: S1, locator: "1977"}, {source: S1, locator: "1993"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 25, certainty: 0.7, cites: [{source: S1, locator: "1952"}, {source: S1, locator: "1977"}], how_known: "1977 minus 1952."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Shamir"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "RSA and secret sharing are mathematical constructions.", certainty: 0.7, cites: [{source: S1, locator: "RSA"}], how_known: "ACM. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "Weizmann"}], how_known: "The doctorate is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Shamir"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A cryptographer with A and B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The cryptography papers are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Tel Aviv University", role: "student", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Tel Aviv University"}], how_known: "ACM."}
  - {value: "Weizmann Institute of Science", role: "professor", kind: "research institute", certainty: 1.0, cites: [{source: S1, locator: "Weizmann"}, {source: S2, locator: "Weizmann"}], how_known: "ACM and the Weizmann profile."}
  - {value: "Massachusetts Institute of Technology", role: "assistant professor", kind: university, certainty: 0.7, cites: [{source: S1, locator: "MIT"}], how_known: "ACM."}
collaborators:
  - {value: "Ron Rivest", roster_id: rivest-ron, relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Ronald Rivest"}], how_known: "ACM. He is on the roster as Ron Rivest."}
  - {value: "Leonard Adleman", roster_id: adleman-leonard, relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Leonard M. Adleman"}], how_known: "ACM. He is on the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 421"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Hebrew name was not opened."
  open_questions:
    - "A sentence of his that places or denies God. That could score A."
    - "A sentence of his on physical law or exceptions. That could score B."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "Association for Computing Machinery"
    citation: "ACM A.M. Turing Award. Adi Shamir. Born July 6, 1952, Tel Aviv, Israel. B.Sc. mathematics, Tel Aviv University, 1973. M.Sc. 1975 and Ph.D. 1977, Weizmann Institute. RSA paper, 1977, with Rivest and Adleman. Differential cryptanalysis book with Biham, 1993. Turing Award 2002. Israel Prize 2008. https://amturing.acm.org/award_winners/shamir_2327856.cfm"
    url: "https://amturing.acm.org/award_winners/shamir_2327856.cfm"
    accessed: 2026-12-26
    reliability_note: "The ACM laureate page. Used for the dates, the degrees, the papers, and the awards."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, institutions, collaborators]
  - id: S2
    type: secondary
    kind: institutional page
    author: "Weizmann Institute of Science"
    citation: "Weizmann Institute. Adi Shamir, Paul and Marlene Borman Professor of Applied Mathematics. Research in cryptography. https://www.wisdom.weizmann.ac.il/profile/scientists/shamir-profile.html"
    url: "https://www.wisdom.weizmann.ac.il/profile/scientists/shamir-profile.html"
    accessed: 2026-12-26
    reliability_note: "The institute profile. Used for the chair and the field."
    source_quality: "other"
    used_for: [basics, institutions]
  - id: S3
    type: secondary
    kind: institutional page
    author: "Royal Society"
    citation: "Royal Society. Professor Adi Shamir FRS. Born in Israel in 1952. Ph.D. Weizmann Institute, 1977. RSA, 1977, with Rivest and Adleman. Turing Award 2002. Israel Prize 2008. https://royalsociety.org/people/adi-shamir-13842/"
    url: "https://royalsociety.org/people/adi-shamir-13842/"
    accessed: 2026-12-26
    reliability_note: "The Royal Society fellow page. Used for the name, the birth year, and the pronoun."
    source_quality: "other"
    used_for: [identity, basics]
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

# Adi Shamir

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Adi Shamir was born in Tel Aviv on 6 July 1952 [S1]. The RSA paper appeared in 1977 [S1]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Tel Aviv University, the Weizmann Institute, and MIT [S1][S2].

## Contribution and impact

The span used is 1977-1993.

## Childhood and education

The childhood pages used do not describe the household. Tel Aviv University and the Weizmann Institute [S1].

## Adult working worldview

No sentence of his on God was opened. A and B are unknown. He would not plot.

## Heritage (context only)

The pages used do not name a communal heritage beyond Israeli birth.

## Timing

The age at the first lasting work is 25. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

RSA is a mathematical construction [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places or denies God. A sentence on physical law.

## Research log

- 2026-12-26: Read the ACM Turing Award page, the Weizmann profile, and the Royal Society page.
