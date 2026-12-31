---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the 2008 Macfarlane transcript and the Cabinet interview. He describes family observance without theological belief, and in Cabinet he says he is an atheist. Neither page says whether physical events, in his own account, have exceptions. B stays below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from his 2008 interview with Alan Macfarlane. A 4 at 0.7: he says he is an atheist. B stays below the bar. Would not plot. mid_basin is false because A is 4. Draft, not reviewed."}

identity:
  id: schaffer-simon
  display_name: "Simon Schaffer"
  roster:
    canonical_name: "Simon Schaffer"
    rank: 1245
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: "science studies-sociology"
    field_bucket: history
  full_name: {value: "Simon J. Schaffer", certainty: 0.5, cites: [{source: S3, locator: "Simon J. Schaffer"}], how_known: "The prize note uses the middle initial. One institutional page."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases: []

basics:
  birth:
    date: {value: "1955-01-01", certainty: 0.7, cites: [{source: S1, locator: "New Year's Day"}], how_known: "(interview) He tells Alan Macfarlane he was born in Southampton in 1955 on New Year's Day. One interview."}
    place: {value: "Southampton", modern_name: "Southampton, England", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "Southampton"}], how_known: "(interview) The same answer."}
  death:
    date: {value: UNKNOWN, how_known: "The Cambridge page lists him as emeritus. No death date was read."}
    place: {value: UNKNOWN, how_known: "No death date was read."}
  first_lasting_contribution_year: {value: 1980, certainty: 0.5, cites: [{source: S3, locator: "1980"}], how_known: "The Ph.D. on Newtonian cosmology is 1980. Leviathan and the Air-Pump is the book he is known for with Steven Shapin. Its year was not on the pages used, so 1980 is the year in hand, at 0.5."}
  era_bucket: {value: "1950 on", certainty: 0.5, cites: [{source: S3, locator: "1980"}], how_known: "1980 is in this bucket (P2). The book year, if earlier or later, is the same bucket."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Southampton"}], how_known: "England is in the United Kingdom, Northern Europe in the region list."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S3, locator: "Cambridge"}], how_known: "Cambridge, and a lectureship at Imperial College. UCLA is also named and is not the main span."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "his"}], how_known: "Macfarlane's questions and his answers. One interview."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S2, locator: "the interview"}], how_known: "The interviews are English."}
  occupations: {value: ["historian", "professor"], certainty: 0.7, cites: [{source: S4, locator: "Emeritus Professor"}], how_known: "The Cambridge department page."}

contribution:
  primary_domain: history
  era_bucket: 20c_late
  fields: {value: ["history of science"], certainty: 0.7, cites: [{source: S3, locator: "1980"}, {source: S3, locator: "2003"}], how_known: "From the 1980 thesis to the Cambridge professorship in 2003. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Leviathan and the Air-Pump, with Steven Shapin", year: UNKNOWN, kind: work, lasting: "The prize note names the Erasmus Prize of 2005, shared with Shapin, for this book.", certainty: 0.7, cites: [{source: S3, locator: "Erasmus Prize"}], how_known: "The prize biography. The book was not opened, and its year was not on that page."}
  evidence_of_impact:
    - {value: "Erasmus Prize, 2005, with Steven Shapin. Sarton Medal, 2013. Fellow of the British Academy.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S3, locator: "2005"}, {source: S3, locator: "2013"}], how_known: "The prize biography."}
  major_works:
    - {value: "Leviathan and the Air-Pump", year: UNKNOWN, kind: book, certainty: 0.7, cites: [{source: S3, locator: "Leviathan"}], how_known: "Named in the prize note. Not opened."}
  honours:
    - {value: "Erasmus Prize", year: 2005, certainty: 0.7, cites: [{source: S3, locator: "2005"}], how_known: "The prize biography."}
  definition_fit: {value: "clearly meets", rationale: "Leviathan and the Air-Pump is a lasting book in the history of science, and the prize note treats it as such.", certainty: 0.7, cites: [{source: S3, locator: "Erasmus Prize"}], how_known: "The prize biography."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "He describes his parents as a London, Jewish, left-wing couple. A household practice is not described."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father taught political science at Southampton, then at the University of Queensland, and later at Sussex.", role: father, certainty: 0.7, cites: [{source: S1, locator: "father"}], how_known: "(interview) He does not give the father's name in the lines used."}
    - {value: "Mother was a trainee librarian, later a librarian at the University of Queensland.", role: mother, certainty: 0.7, cites: [{source: S1, locator: "mother"}], how_known: "(interview)"}
  household_circumstances: {value: "The family left Southampton for Brisbane within ten months of his birth, as assisted migrants. They returned to Britain about a decade later.", certainty: 0.7, cites: [{source: S1, locator: "Brisbane"}], how_known: "(interview)"}
  schooling:
    - {value: "A-levels in physics, chemistry, and maths, then natural sciences at Cambridge, and a Ph.D. there in 1980.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "A-Levels"}, {source: S3, locator: "1980"}], how_known: "The 2008 interview and the prize note. The school name is not in the lines used."}
  early_mathematics: {value: other, certainty: 0.7, cites: [{source: S1, locator: "maths"}], how_known: "(interview) A-level maths. The syllabus is not described."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "A-levels in physics and chemistry, at his father's encouragement.", certainty: 0.7, cites: [{source: S1, locator: "physics"}], how_known: "(interview)"}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the interview"}], how_known: "The interview is in English. Another language is not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1980-2013", certainty: 0.5, cites: [{source: S3, locator: "1980"}, {source: S3, locator: "2013"}], how_known: "From the thesis to the Sarton Medal. He has kept working since. The end year is the last honour dated on the prize page, so it may be early. Certainty 0.5."}
  nominal_affiliations:
    - {value: "In the Cabinet interview he says he is an atheist.", certainty: 0.7, cites: [{source: S2, locator: "I'm an atheist"}], how_known: "(interview) The page does not give the day."}
  self_described_science_religion_relation: {value: "He says images of God are built from political realities. The rest of the answer is about eighteenth-century writers, not his own account of whether physical events have exceptions.", certainty: 0.7, cites: [{source: S2, locator: "images of God"}], how_known: "(interview)"}
  primary_system: {value: ATHE, basis: recorded_interview, certainty: 0.7, cites: [{source: S2, locator: "I'm an atheist"}], how_known: "(interview) He says he is an atheist. One interview, so not 1.0. The page has no date.", alternatives: []}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "He says he is an atheist, and that images of God are built from politics."}
    - {code: AGNOS, reason: "Against: he uses the word atheist, not a suspension."}
    - {code: CLASS_THEISM, reason: "Against: the engineer-God in the answer is the period's picture, which he is describing, not adopting."}
  lio_axes:
    A_locus: {value: 4, basis: recorded_interview, certainty: 0.7, cites: [{source: S2, locator: "I'm an atheist"}], how_known: "(interview) One interview, so not 1.0. He says he is an atheist, and that images of God are built up out of political realities rather than the other way around. That is no God outside the world, and none he puts in it.", alternatives: [], rationale: "At the pole of no God. The images he then describes are other people's political theology, not a God he affirms."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "(interview) Scored on the account of nature (P6). He is not a scientist (P30). The perpetual-motion answer is about what Leibniz, Bernoulli, and the Newtonians thought. He does not say whether physical events, in his own account, have exceptions.", note: "The eighteenth-century machine of the world is theirs."}
    C_ledger: {value: UNKNOWN, how_known: "Nothing read on reward or punishment of persons."}
    D_authority: {value: UNKNOWN, how_known: "The answer is a historian's account of other people's theology. It does not rank revelation against observation for his own questions."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S2, locator: "I'm an atheist"}], how_known: "(interview) A is 4 at 0.7. The false branch uses A only (P10). No named alternative fails it.", note: "B is below the bar. He would not plot. He is not a mid-basin theist."}
  statements:
    - text: "Since I'm an atheist, I tend to think that images of God are built up out of political realities and not the other way around."
      cites: [{source: S2, locator: "I'm an atheist"}]
      context: "Cabinet interview with Christopher Turner, by phone, on perpetual motion and eighteenth-century political theology. The page does not give the day."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "(interview) The magazine page. A recording was not heard."
  changes_over_life: []
  coder_notes: "Coder's call: A is 4 because he says he is an atheist. The engineer-God later in the answer is the period's picture. B stays below the bar. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "He describes his parents as a London, Jewish, left-wing couple.", certainty: 0.7, cites: [{source: S1, locator: "Jewish"}], how_known: "(interview) Heritage only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Jewish is how he describes the parents' milieu. A baptism or a synagogue is not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1980-2013", certainty: 0.5, cites: [{source: S3, locator: "1980"}, {source: S3, locator: "2013"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 25, certainty: 0.5, cites: [{source: S1, locator: "1955"}, {source: S3, locator: "1980"}], how_known: "1980 minus 1955, no month adjustment (P30). The book, if it is the first lasting work, was not dated on the pages used."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 4 at 0.7, but the Cabinet page does not give a year, and the earlier books were not opened for an earlier sentence."}
  lio_views_relative_to_major_work: {value: "unclear", rationale: "The interview is undated on the page. It reads as a working historian's aside.", certainty: 0.5, cites: [{source: S2, locator: "the interview"}], how_known: "No day on the page."}
  worldview_during_major_work: {value: "The Cabinet interview is the sentence used. Leviathan and the Air-Pump was not opened.", certainty: 0.5, cites: [{source: S2, locator: "the interview"}], how_known: "Earlier works not read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is a history of experiment, not a formal system.", certainty: 0.7, cites: [{source: S3, locator: "Leviathan"}], how_known: "The prize note. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S1, locator: "Cambridge"}], how_known: "The degree is adulthood. A geometric form is not dated."}
  circle_present: {value: "no", rationale: "He says he is an atheist. He does not identify God with the world.", certainty: 0.7, cites: [{source: S2, locator: "I'm an atheist"}], how_known: "The interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. An atheist aside is not the labeled circle. The fear hypothesis is not applied."
  notes: "The interview is Lane A. This block does not change it."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "He says he is an atheist, in the Cabinet interview."
    cites: [{source: S2, locator: "I'm an atheist"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in Britain in his working years."
  practice_gap:
    gap: aligned
    evidence: "The interview states the atheism. No contrary document was read."
    cites: [{source: S2, locator: "I'm an atheist"}]

institutions:
  - {value: "University of Cambridge", role: "natural sciences, Ph.D. 1980, professor of history and philosophy of science from 2003, later emeritus", kind: university, years: "to 1980", certainty: 0.7, cites: [{source: S3, locator: "1980"}, {source: S4, locator: "Emeritus"}], how_known: "The prize note and the department page."}
  - {value: "Imperial College London", role: "lecturer in history of science", kind: university, certainty: 0.7, cites: [{source: S3, locator: "Imperial"}], how_known: "The prize note. Years not given there."}
collaborators:
  - {value: "Steven Shapin, coauthor of Leviathan and the Air-Pump", relation: collaborator, certainty: 0.7, cites: [{source: S3, locator: "Shapin"}], how_known: "The prize note."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 1245"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Cabinet page does not give the day of the interview."
    - "Leviathan and the Air-Pump was not opened, and its year was not on the prize page."
  open_questions:
    - "A sentence of his on whether physical events have exceptions. That would move B."

sources:
  - id: S1
    type: primary
    kind: other
    author: "Simon Schaffer"
    citation: "Schaffer, Simon. Interview by Alan Macfarlane, 27 June to 2 July 2008. University of Cambridge, sms.cam.ac.uk/media/1130259. Transcript on the page."
    url: "https://sms.cam.ac.uk/media/1130259/"
    accessed: 2026-12-12
    reliability_note: "His answers in the filmed interview, as transcribed on the Cambridge page. The film was not watched. Life facts from this one interview stay at 0.7."
    source_quality: "newspaper interview"
    used_for: [basics, childhood, heritage]
  - id: S2
    type: primary
    kind: other
    author: "Simon Schaffer"
    citation: "Schaffer, Simon. Interview by Christopher Turner. \"Spin Doctors.\" Cabinet. https://cabinetmagazine.org/issues/51/schaffer_turner.php"
    url: "https://cabinetmagazine.org/issues/51/schaffer_turner.php"
    accessed: 2026-12-12
    reliability_note: "His answers on the magazine page. The page does not give the day. A recording was not heard."
    source_quality: "newspaper interview"
    used_for: [worldview, religion_conformity]
  - id: S3
    type: secondary
    kind: "institutional page"
    author: "European Society for the History of Science"
    citation: "European Society for the History of Science. \"Gustav Neuenschwander prize 2022,\" academic bio of Simon Schaffer. https://www.eshs.org/2022/06/08/gustav-neuenschwander-prize-2022/"
    url: "https://www.eshs.org/2022/06/08/gustav-neuenschwander-prize-2022/"
    accessed: 2026-12-12
    reliability_note: "A society prize note. It dates the thesis and the posts. It does not discuss God."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing, institutions, collaborators]
  - id: S4
    type: secondary
    kind: "institutional page"
    author: "University of Cambridge"
    citation: "University of Cambridge, Department of History and Philosophy of Science. Simon Schaffer. https://www.hps.cam.ac.uk/people/schaffer"
    url: "https://www.hps.cam.ac.uk/people/schaffer"
    accessed: 2026-12-12
    reliability_note: "The department page. It lists him as emeritus. It does not discuss God."
    source_quality: "reference entry"
    used_for: [basics, institutions]
  - id: S5
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-12
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Simon Schaffer

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Simon Schaffer was born in Southampton on New Year's Day, 1955 [S1]. The Ph.D. on Newtonian cosmology is 1980 [S3]. In a Cabinet interview he says he is an atheist, and that images of God are built from political realities [S2]. primary_system is ATHE. A is 4 at 0.7. B stays below the bar. mid_basin is false. He would not plot. The chart image was not redrawn.

## Life and work

The family moved to Brisbane within a year and returned to Britain about a decade later [S1]. Cambridge, Imperial College, and the Cambridge professorship from 2003 [S3].

## Contribution and impact

The span used is 1980 to 2013. The coarse band is 20c_late. The book with Shapin is the one the prize note treats as the lasting work [S3].

## Childhood and education

A-levels in physics, chemistry, and maths, then Cambridge [S1]. He describes his parents as a London, Jewish, left-wing couple [S1].

## Adult working worldview

He says he is an atheist [S2]. The engineer-God in the same answer is the eighteenth-century picture he is describing, not a God he affirms [S2]. A is 4. B stays below the bar. mid_basin is false because A is 4.

## Heritage (context only)

The parents' milieu is the heritage line [S1]. Nothing further was read.

## Timing

He was 25 in 1980 [S1] [S3]. The Cabinet page does not give a year. No dated axis at 3 or 4 was used for the timing year.

## Lane B notes (labeled belief model)

The work is a history of experiment [S3]. He does not identify God with the world [S2]. Belief, not a finding.

## Open questions

A sentence on whether physical events have exceptions, which would move B. The year of *Leviathan and the Air-Pump* was not on the prize page.

## Research log

- 2026-12-12: Read the 2008 Macfarlane interview transcript, the Cabinet interview, the 2022 prize biography, and the Cambridge department page. *Leviathan and the Air-Pump* was not opened.
- 2026-12-31: Re-read the Macfarlane transcript and the Cabinet interview. B stays below the bar. He would not plot.
