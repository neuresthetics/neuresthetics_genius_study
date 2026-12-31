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
    - {date: 2026-12-31, by: "Grok Bot", summary: "B stays 3 at 0.5. The basis moves from the TED talk to The Quark and the Jaguar: whatever actually happens in nature can be described within the framework of science. He does not say there are no exceptions, and 'in a sense' hedges the paranormal sentence, so certainty stays 0.5. The book and the talk agree, so B support is corroborated. A stays 4 at 0.5 from the talk alone. He would plot faded and hollow."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel biographical note and the Physics Today obituary. In the 2007 TED talk he says the laws of the particles are valid throughout the universe, that history is the fundamental law plus accidents, and that there is not something supernatural beyond that. A 4 at 0.5. B 3 at 0.5. He would plot faded and hollow. Draft, not reviewed."}

identity:
  id: gell-mann-murray
  display_name: "Murray Gell-Mann"
  roster:
    canonical_name: "Murray Gell-Mann"
    rank: 362
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: physics
    field_bucket: physics
  full_name: {value: "Murray Gell-Mann", certainty: 1.0, cites: [{source: S1, locator: "Murray Gell-Mann"}, {source: S2, locator: "Murray Gell-Mann"}], how_known: "The Nobel note and the Physics Today obituary."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1929-09-15", certainty: 1.0, cites: [{source: S1, locator: "15th September 1929"}, {source: S2, locator: "15 September 1929"}], how_known: "The Nobel note and the Physics Today obituary."}
    place: {value: "New York City", modern_name: "New York City, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "New York City"}], how_known: "The Nobel note. Physics Today says Manhattan. One place, two wordings."}
  death:
    date: {value: "2019-05-24", certainty: 1.0, cites: [{source: S1, locator: "24 May 2019"}, {source: S2, locator: "24 May 2019"}], how_known: "The Nobel addendum and the Physics Today obituary."}
    place: {value: "Santa Fe, New Mexico", certainty: 0.7, cites: [{source: S2, locator: "Santa Fe, New Mexico"}], how_known: "The Physics Today obituary. One source."}
  first_lasting_contribution_year: {value: 1953, certainty: 0.5, cites: [{source: S3, locator: "summer of 1953"}, {source: S2, locator: "In 1954"}], how_known: "Edge says the renormalization-group work was completed in the summer of 1953. Physics Today dates the Gell-Mann and Low paper to 1954. The earlier year is used, at 0.5, with 1954 as the alternative (P25).", alternatives: [{value: 1954, note: "Physics Today dates the renormalization-group paper to 1954.", cites: [{source: S2, locator: "In 1954"}]}]}
  era_bucket: {value: "1950 on", certainty: 0.5, cites: [{source: S3, locator: "summer of 1953"}], how_known: "1953 and 1954 are both in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "New York City"}, {source: S2, locator: "Manhattan"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "California Institute of Technology"}], how_known: "Chicago, Caltech, and Santa Fe. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "He"}], how_known: "The Physics Today obituary uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "The Quark and the Jaguar"}], how_known: "The book named is in English."}
  occupations: {value: ["physicist", "professor"], certainty: 1.0, cites: [{source: S1, locator: "Professor"}, {source: S2, locator: "theoretical elementary-particle physics"}], how_known: "The Nobel note and the Physics Today obituary."}

contribution:
  primary_domain: physics
  era_bucket: 20c_late
  fields: {value: ["particle physics", "quantum chromodynamics"], certainty: 0.7, cites: [{source: S2, locator: "Eightfold Way"}, {source: S2, locator: "quantum chromodynamics"}], how_known: "From the eightfold way to quantum chromodynamics. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The renormalization group, with Francis Low", year: 1953, kind: theory, lasting: "Physics Today says the idea is fundamental to quantum field theory and statistical mechanics.", certainty: 0.5, cites: [{source: S3, locator: "summer of 1953"}, {source: S2, locator: "renormalization group"}], how_known: "Edge dates the completed work to 1953. Physics Today dates the paper to 1954."}
    - {value: "The eightfold way, the SU(3) classification of hadrons", year: 1961, kind: theory, lasting: "Physics Today says it predicted the omega-minus, found in 1964.", certainty: 0.7, cites: [{source: S2, locator: "In 1961"}], how_known: "The Physics Today obituary. Yuval Ne'eman reached a similar scheme."}
    - {value: "Quarks as the constituents of strongly interacting particles", year: 1964, kind: theory, lasting: "The Nobel addendum says the idea has been confirmed by experiment.", certainty: 1.0, cites: [{source: S1, locator: "quarks"}, {source: S2, locator: "in 1964"}], how_known: "The Nobel addendum and the Physics Today obituary. George Zweig proposed the same building blocks."}
    - {value: "Quantum chromodynamics, with Bardeen, Fritzsch, and Leutwyler", year: 1971, kind: theory, lasting: "Physics Today says the quarks then became real particles of the standard model.", certainty: 0.7, cites: [{source: S2, locator: "in 1971"}], how_known: "The Physics Today obituary."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physics, 1969", kind: "honours in lifetime", certainty: 1.0, cites: [{source: S1, locator: "Nobel Prize in Physics"}, {source: S2, locator: "1969 Nobel Prize"}], how_known: "The Nobel page and the Physics Today obituary."}
  major_works:
    - {value: "The Quark and the Jaguar", year: 1994, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1994"}], how_known: "The Nobel addendum."}
  honours:
    - {value: "Nobel Prize in Physics", year: 1969, certainty: 1.0, cites: [{source: S1, locator: "1969"}, {source: S2, locator: "1969"}], how_known: "Two sources."}
  definition_fit: {value: "clearly meets", rationale: "The eightfold way, quarks, and quantum chromodynamics are lasting original work. The Nobel award marks the recognition.", certainty: 0.7, cites: [{source: S2, locator: "architect of theoretical elementary-particle physics"}], how_known: "The Physics Today obituary."}

childhood:
  family_religion: {value: "Physics Today says he was born into a Jewish Ukrainian immigrant family.", certainty: 0.7, cites: [{source: S2, locator: "Jewish Ukrainian immigrant family"}], how_known: "The Physics Today obituary. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "A Jewish Ukrainian immigrant family in Manhattan.", certainty: 0.7, cites: [{source: S2, locator: "Manhattan"}], how_known: "The Physics Today obituary."}
  household_circumstances: {value: UNKNOWN, how_known: "The pages read do not describe the household beyond the family origin."}
  schooling:
    - {value: "Columbia Grammar and Preparatory School, valedictorian at 14.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S2, locator: "age 14"}], how_known: "The Physics Today obituary."}
    - {value: "Yale University.", stage: university, certainty: 0.5, cites: [{source: S1, locator: "1948"}, {source: S2, locator: "1947"}], how_known: "The Nobel note dates the Yale degree to 1948. Physics Today dates the BS to 1947. The dispute is real, so 0.5.", alternatives: [{value: "Yale, BS, 1947", note: "Physics Today.", cites: [{source: S2, locator: "1947"}]}]}
    - {value: "Massachusetts Institute of Technology, Ph.D., 1951.", stage: university, years: "to 1951", certainty: 1.0, cites: [{source: S1, locator: "Ph.D. in 1951"}, {source: S2, locator: "PhD from MIT in 1951"}], how_known: "Two sources."}
  early_mathematics: {value: UNKNOWN, how_known: "The pages read do not state the level before about 18."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1953-1971", certainty: 0.5, cites: [{source: S3, locator: "summer of 1953"}, {source: S2, locator: "in 1971"}], how_known: "From the renormalization-group year used here to the quantum chromodynamics year. The start is 0.5 because 1954 is the alternative."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the Edge conversation he says his interest in Indian religious traditions was academic, and that he would not embrace any religion. In the TED talk he says there is not something supernatural beyond the physics.", certainty: 0.7, cites: [{source: S3, locator: "not that I would embrace any religion"}, {source: S4, locator: "there isn't"}], how_known: "His own words in the Edge conversation and the TED transcript."}
  primary_system: {value: ATHE, basis: recorded_interview, certainty: 0.5, cites: [{source: S4, locator: "there isn't"}, {source: S3, locator: "not that I would embrace any religion"}], how_known: "(interview) The TED talk says there is not something supernatural beyond the account in the book. The Edge conversation says he would not embrace any religion. He does not say atheist. Certainty 0.5 because the denial is of the supernatural, not a self-label. Alternative BELOW_THRESHOLD if refusing a religion is not positive naturalism.", alternatives: [{value: BELOW_THRESHOLD, note: "If 'there isn't' only means emergence needs no extra ingredient, and refusing a religion is not a code, the system stays below the bar.", cites: [{source: S4, locator: "there isn't"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "He says there is not something supernatural beyond the physics, and that he would not embrace any religion. Held at 0.5 because he does not say atheist."}
    - {code: AGNOS, reason: "Against: he does not suspend judgment. He says there isn't."}
    - {code: JUDA, reason: "The family origin. Not his adult affiliation."}
  lio_axes:
    A_locus: {value: 4, basis: recorded_interview, certainty: 0.5, support: single, cites: [{source: S4, locator: "there isn't"}], how_known: "(interview) The TED transcript. One talk. Asked, in his report, whether there is something more beyond the physics, he says people presumably mean something supernatural, and 'Anyway, there isn't.' He does not place a God in the world or outside it. Certainty 0.5 because the sentence denies a supernatural addition and does not say there is no God. Alternative BELOW_THRESHOLD if the sentence only refuses an extra ingredient for emergence.", alternatives: [{value: BELOW_THRESHOLD, note: "If 'there isn't' means only that life and mind need no extra ingredient, and not that there is no God, A stays below the bar.", cites: [{source: S4, locator: "there isn't"}]}], rationale: "At the pole of no transcendent person. He says there is not something supernatural beyond the physics. Not a stated place for a God."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.5, support: corroborated, cites: [{source: S6, locator: "whatever actually happens"}, {source: S4, locator: "fundamental law"}, {source: S4, locator: "chance outcomes"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30). The Quark and the Jaguar says that if a phenomenon is genuine it cannot be paranormal, that whatever actually happens in nature can be described within the framework of science, and that a confirmed novelty is met by modifying the laws. The TED talk agrees: particle laws hold throughout the universe, and history is the fundamental law plus accidents. He does not say there are no exceptions, so not 4. Certainty stays 0.5: the book says 'in a sense,' the laws are open to revision, and the web PDF was not compared with the 1994 printing. Alternative 4 if 'whatever actually happens' means no event outside law. Alternative 2 if the accidents are live exceptions.", alternatives: [{value: 4, note: "If 'whatever actually happens in nature can be described within the framework of science' means no event falls outside law, B is 4. He also says the laws are modified when something new is confirmed.", cites: [{source: S6, locator: "whatever actually happens"}]}, {value: 2, note: "If the accidents are exceptions that cover a large part of the history, B is 2. He still says the laws are valid throughout the universe.", cites: [{source: S4, locator: "valid throughout the universe"}]}], rationale: "Leans LIO, on nature: whatever happens can be described within science, and the particle laws hold throughout the universe. The stated limits are chance and the revision of laws. Not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "He says beauty is a criterion for choosing a theory, and that experiments that disagreed were wrong. He does not rank revelation against observation."}
    E_scope: {value: 4, basis: recorded_interview, certainty: 0.5, support: single, cites: [{source: S4, locator: "valid throughout the universe"}], how_known: "(interview) Scored on the world's order (P7). He says the laws of these particles are valid throughout the universe. One talk, so 0.5. Alternative BELOW_THRESHOLD if the sentence covers only particle laws and not every kind of being.", alternatives: [{value: BELOW_THRESHOLD, note: "If 'these particles' limits the claim to particle physics, E stays below the bar.", cites: [{source: S4, locator: "valid throughout the universe"}]}], rationale: "At the LIO pole for the world's order: the particle laws are valid throughout the universe. He does not name a hidden exception for a group."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 4 at 0.5. The false branch uses A, and A is under the 0.7 bar (P4, P10).", note: "He would plot faded and hollow."}
  statements:
    - text: "And the laws of these particles are valid throughout the universe,"
      cites: [{source: S4, locator: "valid throughout the universe"}]
      date: "2007"
      context: "TED talk, Beauty, truth and ... physics?, March 2007. The official transcript."
      axes: [B_cause, E_scope]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "The TED transcript page. The recording was not heard."
    - text: "So what that means is that the history of the universe is not determined just by the fundamental law. It's the fundamental law and this incredibly long series of accidents, or chance outcomes, that are there in addition."
      cites: [{source: S4, locator: "chance outcomes"}]
      date: "2007"
      context: "The same talk, after he says the theory predicts probabilities."
      axes: [B_cause]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "The TED transcript page."
    - text: "People keep asking that when they read my book, \"The Quark and the Jaguar,\" and they say, \"Isn't there something more beyond what you have there?\" Presumably, they mean something supernatural. Anyway, there isn't."
      cites: [{source: S4, locator: "there isn't"}]
      date: "2007"
      context: "The close of the same talk."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "The TED transcript page."
    - text: "At the time I was interested in India and in the various religious traditions of India — not that I would embrace any religion — my interest was merely academic."
      cites: [{source: S3, locator: "not that I would embrace any religion"}]
      date: "2003"
      context: "Edge conversation, The Making of a Physicist. He is explaining the joke in the name eightfold way."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "The Edge print page. Used for the affiliation, not as the A score."
    - text: "Whatever actually happens in nature can be described within the framework of science."
      cites: [{source: S6, locator: "whatever actually happens"}]
      date: "1994"
      context: "The Quark and the Jaguar, chapter 18, after he asks how a genuine phenomenon can be paranormal. The same paragraph says a confirmed novelty is met by enlarging or modifying the laws."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Read in a web PDF of the Santa Fe Institute Press edition. The 1994 printing was not compared."
  changes_over_life: []
  coder_notes: "2026-12-31: B basis is now the book, with the talk in support. Value and certainty stay 3 at 0.5. A stays 4 at 0.5 from the talk. He would plot faded and hollow."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Jewish Ukrainian immigrant family.", certainty: 0.7, cites: [{source: S2, locator: "Jewish Ukrainian immigrant family"}], how_known: "The Physics Today obituary. Context only."}
  religious_heritage_by_birth: {value: "Jewish family origin.", certainty: 0.7, cites: [{source: S2, locator: "Jewish Ukrainian immigrant family"}], how_known: "The Physics Today obituary. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1953-1971", certainty: 0.5, cites: [{source: S3, locator: "summer of 1953"}, {source: S2, locator: "in 1971"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 24, certainty: 0.5, cites: [{source: S1, locator: "1929"}, {source: S3, locator: "1953"}], how_known: "1953 minus 1929. The year is 0.5, so the age is 0.5 (P30)."}
  first_evidence_of_lio_type_views: {value: "2007, the TED talk: laws valid throughout the universe, and no supernatural something more.", year: 2007, certainty: 0.7, cites: [{source: S4, locator: "there isn't"}], how_known: "The talk is after the 1953-1971 span. No change of view is documented, so it counts (P31)."}
  lio_views_relative_to_major_work: {value: "after major work", certainty: 0.7, cites: [{source: S4, locator: "March 2007"}], how_known: "The talk is 2007. The span used ends in 1971."}
  worldview_during_major_work: {value: "The 2003 and 2007 statements are after the span. No change of view is documented, so they count for the span (P31), at the interview ceiling already lowered to 0.5.", certainty: 0.5, cites: [{source: S4, locator: "there isn't"}], how_known: "No earlier own-voice statement was read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The eightfold way is a symmetry classification.", certainty: 0.7, cites: [{source: S2, locator: "SU(3)"}], how_known: "The Physics Today obituary. Lane B only."}
  form_acquired: {value: "adulthood, before major work", certainty: 0.5, cites: [{source: S1, locator: "Yale"}], how_known: "The university training is adulthood. Lane B only."}
  circle_present: {value: "no", rationale: "He says there is not something supernatural beyond the physics. He does not identify God with Nature.", certainty: 0.5, cites: [{source: S4, locator: "there isn't"}], how_known: "The TED talk. Lane B only."}
  reading: "Lane B, as belief, not a finding. A denial of the supernatural is not the labeled circle."
  notes: "The talk is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "In the Edge conversation he says he would not embrace any religion."
    cites: [{source: S3, locator: "not that I would embrace any religion"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: aligned
    evidence: "He says he would not embrace any religion, and the TED talk says there is not something supernatural beyond the physics."
    cites: [{source: S3, locator: "not that I would embrace any religion"}, {source: S4, locator: "there isn't"}]

institutions:
  - {value: "California Institute of Technology", role: professor, years: "from 1955", kind: university, certainty: 0.7, cites: [{source: S1, locator: "1955"}], how_known: "The Nobel addendum."}
collaborators:
  - {value: "Francis Low", relation: "collaborator", note: "renormalization group", certainty: 0.7, cites: [{source: S2, locator: "Francis Low"}], how_known: "The Physics Today obituary. Low is not checked here against the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 362"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Yale degree year: Nobel note 1948, Physics Today 1947."
    - "Renormalization-group year: Edge 1953, Physics Today 1954."
  open_questions:
    - "A sentence in which he says there is no God, or that the laws have no exceptions."
    - "The 1994 printing of The Quark and the Jaguar, compared with the web PDF."

sources:
  - id: S1
    type: primary
    kind: "institutional page"
    author: "NobelPrize.org"
    citation: "Murray Gell-Mann – Biographical. NobelPrize.org. Born 15 September 1929, New York City. Yale, then Ph.D. at MIT in 1951. Nobel Prize in Physics 1969. Died 24 May 2019. Addendum May 2007: eightfold way, quarks, The Quark and the Jaguar (1994), Caltech from 1955. https://www.nobelprize.org/prizes/physics/1969/gell-mann/biographical/"
    url: "https://www.nobelprize.org/prizes/physics/1969/gell-mann/biographical/"
    accessed: 2026-12-26
    reliability_note: "The Nobel biographical note, written at the award, plus the 2007 addendum and the death line."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
  - id: S2
    type: secondary
    kind: "journal article"
    author: "Christopher T. Hill"
    year: 2020
    citation: "Hill, Christopher T. 'Murray Gell-Mann.' Physics Today, 1 May 2020. Died 24 May 2019 in Santa Fe. Born 15 September 1929. Eightfold way 1961. Quarks 1964. Quantum chromodynamics 1971. Renormalization group 1954. https://physicstoday.aip.org/obituaries/murray-gell-mann"
    url: "https://physicstoday.aip.org/obituaries/murray-gell-mann"
    accessed: 2026-12-26
    reliability_note: "A signed obituary in Physics Today."
    source_quality: "scholarly edition or monograph"
    used_for: [identity, basics, contribution, childhood, heritage, timing, collaborators]
  - id: S3
    type: primary
    kind: other
    author: "Murray Gell-Mann"
    year: 2003
    citation: "Gell-Mann, Murray. 'The Making of a Physicist.' Edge, 2003. Renormalization group completed in the summer of 1953. Eightfold way. 'not that I would embrace any religion.' Omega-minus found in 1964; quark paper the same day. http://www.edge.org/3rd_culture/gell-mann03/gell-mann_print.html"
    url: "http://www.edge.org/3rd_culture/gell-mann03/gell-mann_print.html"
    accessed: 2026-12-26
    reliability_note: "His conversation, printed on Edge. The recording was not heard."
    source_quality: "primary / own words"
    used_for: [contribution, worldview, religion_conformity, timing]
  - id: S4
    type: primary
    kind: other
    author: "Murray Gell-Mann"
    year: 2007
    citation: "Gell-Mann, Murray. 'Beauty, truth and ... physics?' TED2007, March 2007. Official transcript. Laws of the particles valid throughout the universe. Fundamental law plus accidents. 'Anyway, there isn't.' https://www.ted.com/talks/murray_gell_mann_beauty_truth_and_physics/transcript"
    url: "https://www.ted.com/talks/murray_gell_mann_beauty_truth_and_physics/transcript"
    accessed: 2026-12-26
    reliability_note: "The official TED transcript. The recording was not heard."
    source_quality: "primary / own words"
    used_for: [worldview, religion_conformity, timing]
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
    author: "Murray Gell-Mann"
    year: 1994
    citation: "Gell-Mann, Murray. The Quark and the Jaguar. First published 1994. Santa Fe Institute Press edition, chapter 18. 'Whatever actually happens in nature can be described within the framework of science.' Web PDF. https://attachments.are.na/51151010/5a02ecb35b24dcf296548caea43d2175.pdf"
    url: "https://attachments.are.na/51151010/5a02ecb35b24dcf296548caea43d2175.pdf"
    accessed: 2026-12-31
    reliability_note: "A web PDF of the Santa Fe Institute Press edition. The 1994 printing was not compared. Used for B."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Murray Gell-Mann

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Murray Gell-Mann was born on 15 September 1929 in New York City and died on 24 May 2019 in Santa Fe [S1] [S2]. He worked on the eightfold way, quarks, and quantum chromodynamics [S2]. In a 2007 TED talk he said the particle laws are valid throughout the universe, and that there is not something supernatural beyond the physics [S4]. In The Quark and the Jaguar he says whatever actually happens in nature can be described within the framework of science [S6]. A is 4 at 0.5. B is 3 at 0.5. He would plot faded and hollow. The chart image was not redrawn.

## Life and work

Yale, MIT, Chicago, and Caltech [S1]. He died in Santa Fe [S2].

## Contribution and impact

The span used is 1953 to 1971. The coarse band is 20c_late. The Nobel Prize is 1969 [S1].

## Childhood and education

Columbia Grammar, Yale, and MIT [S1] [S2]. The family origin is Jewish [S2].

## Adult working worldview

He says there is not something supernatural beyond the physics [S4]. He says he would not embrace any religion [S3]. The book says whatever happens in nature can be described within science [S6]. A is 4 at 0.5. B is 3 at 0.5. He would plot faded and hollow.

## Heritage (context only)

The family origin is Jewish [S2]. Context only.

## Timing

The first lasting year used is 1953, at 0.5. The 2007 talk is after the span and counts because no change of view was documented.

## Lane B notes (labeled belief model)

The eightfold way is a symmetry classification [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that says there is no God, or that the laws have no exceptions.

## Research log

- 2026-12-26: Read the Nobel biographical note, the Physics Today obituary, the Edge conversation, and the TED transcript. A and B were scored from the talk. The chart image was not redrawn.
