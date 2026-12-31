---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 3
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the 1987 interview in the 2022 printing. She says other people's religion does not affect God himself, and that she can do the questions and trust him to make the result come out. She does not say whether physical events have exceptions. B stays below the bar. She would not plot. Draft, not reviewed."}
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from the editors' note on the 1987 Lancaster interview. A 1 at 0.7: a personal God who looks after himself and can make the work come out. B stays below the bar. Would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Purity and Danger, chapter 4, was opened in a web PDF. The miracle passage describes what believers in the miracle-believing ages of Christianity held. It is not her account of whether events have exceptions. B stays below the bar. She still would not plot."}

identity:
  id: douglas-mary
  display_name: "Mary Douglas"
  roster:
    canonical_name: "Mary Douglas"
    rank: 1025
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: anthropology
    field_bucket: "social science"
  full_name: {value: "Margaret Mary Tew", certainty: 0.7, cites: [{source: S1, locator: "born Margaret Mary Tew"}], how_known: "The editors' introduction to the interview. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Margaret Mary Tew", kind: "birth name"}

basics:
  birth:
    date: {value: "1921", certainty: 0.7, cites: [{source: S1, locator: "1921-2007"}], how_known: "The editors' closing note. No day was given. One source."}
    place: {value: "San Remo, Italy", modern_name: "Sanremo, Italy", polity_then: "Italy", certainty: 0.7, cites: [{source: S1, locator: "San Remo"}], how_known: "The editors' introduction."}
  death:
    date: {value: "2007", certainty: 0.7, cites: [{source: S1, locator: "1921-2007"}], how_known: "The editors' closing note. No day was given."}
    place: {value: UNKNOWN, how_known: "The pages read do not say where she died."}
  first_lasting_contribution_year: {value: 1966, certainty: 0.7, cites: [{source: S1, locator: "1966"}], how_known: "Purity and Danger is 1966. The Lele book is 1963. The interview and the editors treat Purity and Danger as the book she is known for, so 1966 is the year used, at 0.7, with 1963 as the earlier monograph."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1966"}], how_known: "1966 is in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Italy"}], how_known: "Italy is Southern Europe in regions.csv."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Oxford"}], how_known: "Oxford, the Colonial Office, and later London. The United Kingdom is Northern Europe in regions.csv. The Congo fieldwork is not the main span."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S1, locator: "she"}], how_known: "The editors use she. One source."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the interview"}], how_known: "The interview and the books named are English."}
  occupations: {value: ["anthropologist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "Professor of Social Anthropology"}], how_known: "The editors' note."}

contribution:
  primary_domain: anthropology
  era_bucket: 20c_late
  fields: {value: ["social anthropology"], certainty: 0.7, cites: [{source: S1, locator: "1966"}, {source: S1, locator: "2007"}], how_known: "From Purity and Danger in 1966 to Thinking in Circles in 2007. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Purity and Danger", year: 1966, kind: work, lasting: "The editors call it a classic of British anthropology, on pollution, taboo, and the body as a source of cultural categories.", certainty: 0.7, cites: [{source: S1, locator: "1966"}], how_known: "The editors. The book was not opened for a God sentence."}
    - {value: "Natural Symbols", year: 1970, kind: work, lasting: "Named with Purity and Danger as the account of the body and cultural categories.", certainty: 0.7, cites: [{source: S1, locator: "1970"}], how_known: "The editors. Not opened."}
  evidence_of_impact:
    - {value: "Fellow of the British Academy, 1989; CBE 1992; DBE 2007.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1989"}], how_known: "The editors' introduction."}
  major_works:
    - {value: "Purity and Danger", year: 1966, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1966"}], how_known: "The editors. Not opened for the axes."}
  honours:
    - {value: "DBE", year: 2007, certainty: 0.7, cites: [{source: S1, locator: "2007"}], how_known: "The editors."}
  definition_fit: {value: "clearly meets", rationale: "Purity and Danger is a lasting original work in anthropology, and the editors mark it as a classic.", certainty: 0.7, cites: [{source: S1, locator: "classic"}], how_known: "The editors."}

childhood:
  family_religion: {value: "A convent school of the Sacred Heart, which she says she was happy at. The editors say Roman Catholicism was part of her childhood and youth.", certainty: 0.7, cites: [{source: S1, locator: "Sacred Heart"}], how_known: "Her sentence about the school, and the editors' frame. A household church beyond the school is not described in the pages used."}
  family_religious_practice: {value: UNKNOWN, how_known: "The school is named. A home practice is not."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "San Remo is the birthplace. The household is not described."}
  schooling:
    - {value: "Convent of the Sacred Heart.", stage: other, certainty: 0.7, cites: [{source: S1, locator: "Sacred Heart"}], how_known: "Her sentence. She compares it with Mary McCarthy's account of the same order."}
    - {value: "Politics, Philosophy and Economics at Oxford, then the Colonial Office, 1943-1946, and back to Oxford in 1947.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "Oxford"}], how_known: "The editors' introduction."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "the interview"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1966-2007", certainty: 0.7, cites: [{source: S1, locator: "1966"}, {source: S1, locator: "2007"}], how_known: "From Purity and Danger to the year of Thinking in Circles and her death. The 1987 interview is inside the span. The Lele book of 1963 is earlier and was not used to start the span."}
  nominal_affiliations:
    - {value: "In 1987 she speaks of having a faith, and of working it out from her own heritage. The school she names is a convent of the Sacred Heart.", certainty: 0.7, cites: [{source: S1, locator: "having a faith"}], how_known: "(interview) Lancaster, 7 November 1987."}
  self_described_science_religion_relation: {value: "She says other people's religions do not affect God himself, and that she can do the anthropological questions while trusting God to make the results come out.", certainty: 0.7, cites: [{source: S1, locator: "God himself"}], how_known: "(interview) She does not say whether physical events have exceptions."}
  primary_system: {value: CHRIST, basis: recorded_interview, certainty: 0.7, cites: [{source: S1, locator: "greater glory of God"}], how_known: "(interview) A personal God, and a convent faith she still speaks of as hers. Not a second system. Certainty 0.7 because it is one interview.", alternatives: [{value: CLASS_THEISM, note: "If the code follows the personal God and not the convent, the code is classical theism. She ties the faith to her heritage and the convent.", cites: [{source: S1, locator: "Sacred Heart"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "A personal God, and the Sacred Heart convent as the school of the faith she still speaks from."}
    - {code: CLASS_THEISM, reason: "The alternative, if the convent is only the school and the code is the personal God."}
    - {code: ATHE, reason: "Against: she speaks of God as Him, and of trusting Him."}
    - {code: PANT, reason: "Against: other people's religions do not affect God himself. God is not those practices, and not said to be the world."}
  lio_axes:
    A_locus: {value: 1, basis: recorded_interview, certainty: 0.7, cites: [{source: S1, locator: "look after Himself"}], how_known: "(interview) One interview, so not 1.0. She speaks of God as a person who looks after himself and can make the work come out. She does not say he is outside the world.", alternatives: [{value: 0, note: "If God himself, untouched by what other religions do to him, is a person outside the world, A is 0. She does not say outside.", cites: [{source: S1, locator: "God himself"}]}], rationale: "Leans to a personal God. He does not need to be defended. He looks after himself. She trusts him to make the results come out. Not placed outside the world in so many words, and not identified with the world."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "(interview) Scored on the account of nature (P6). She is not a scientist (P30). The interview does not say whether physical events run by law or by a break in law. Purity and Danger, chapter 4, was opened. The miracle passage describes what the mass of believers in the miracle-believing ages of Christianity held: that miracle could erupt anywhere. It does not say that this is her account of how events go.", note: "The God sentences and the miracle chapter were the passages checked."}
    C_ledger: {value: UNKNOWN, how_known: "Trusting God to make the work come out is not a stated judgment of persons."}
    D_authority: {value: 2, basis: recorded_interview, certainty: 0.7, cites: [{source: S1, locator: "do the questions"}], how_known: "(interview) She holds the anthropological questions in suspense and still trusts God with the result. Neither cancels the other.", alternatives: [{value: 1, note: "If the faith is the authority and the questions are only the job, D is 1. She says she holds particular commitments in suspense while she does the questions.", cites: [{source: S1, locator: "in suspense"}]}], rationale: "D 2: the questions are asked, and God is trusted with how they come out. Observation is not ranked above God, and God is not used to stop the questions."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "B is below the bar. The true branch needs B at least 3 at 0.7 (P4).", note: "A is 1, and the alternative is 0. B is the axis under the bar."}
  statements:
    - text: "I don't feel God needs to be defended as much as many do; I don't feel we need to look after God and protect him in various ways, and I feel the benefit of doing anthropology and having a faith is that you can really relax and let Him look after Himself and go and do the questions, holding in suspense any particular commitments, but feeling in the end they would be to the greater glory of God, the results. Or at least trusting Him to make it come out alright."
      cites: [{source: S1, locator: "look after Himself"}]
      date: "1987-11-07"
      context: "Interview at Lancaster University, 7 November 1987, asked whether her anthropology is in tension with her worldview."
      axes: [A_locus, D_authority]
      kind: "recorded interview"
      verified_against: "scholarly edition"
      verified_on: 2026-12-12
      note: "(interview) The 2022 printing of the 1987 interview. The tape was not heard. Line breaks in the PDF text were joined."
  changes_over_life: []
  coder_notes: "Coder's call: A is 1 because she speaks of a personal God and does not say he is outside the world. B stays below the bar. She would not plot. A YouTube caption of a 2006 interview was not used. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: "The editors say Roman Catholicism was part of her childhood and youth. She names the Sacred Heart convent.", certainty: 0.7, cites: [{source: S1, locator: "Roman Catholicism"}], how_known: "The editors and her sentence about the school."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "The convent is named. A catechism text is not."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1966-2007", certainty: 0.7, cites: [{source: S1, locator: "1966"}, {source: S1, locator: "2007"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 45, certainty: 0.7, cites: [{source: S1, locator: "1921"}, {source: S1, locator: "1966"}], how_known: "1966 minus 1921, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 1. No axis is at 3 or 4 with certainty 0.7."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The 1987 interview is inside the span and is not a LIO-type score.", certainty: 0.7, cites: [{source: S1, locator: "1987"}], how_known: "The interview."}
  worldview_during_major_work: {value: "The 1987 interview is inside the span. No earlier sentence on God was used.", certainty: 0.7, cites: [{source: S1, locator: "1987"}], how_known: "Purity and Danger was not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is an anthropology of pollution and symbols, not a formal system.", certainty: 0.7, cites: [{source: S1, locator: "Purity and Danger"}], how_known: "The editors. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S1, locator: "convent"}], how_known: "The convent is childhood. A later form is not dated."}
  circle_present: {value: "no", rationale: "She speaks of God himself, whom other people's religions do not affect. That is not identifying God with the world.", certainty: 0.7, cites: [{source: S1, locator: "God himself"}], how_known: "The interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. A personal God is not the labeled circle. The fear hypothesis is not applied."
  notes: "The interview is Lane A. This block does not change it."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_catholic
    detail: "She names the Convent of the Sacred Heart as her school and, in 1987, speaks of having a faith and of the greater glory of God. The editors say Roman Catholicism was part of her childhood and youth."
    cites: [{source: S1, locator: "Sacred Heart"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in Britain in her adult years."
  practice_gap:
    gap: unknown
    evidence: "The interview states the faith. It does not say whether she attended mass as an adult."

institutions:
  - {value: "University of Oxford", role: "degree in Politics, Philosophy and Economics; returned 1947", kind: university, years: "to 1947", certainty: 0.7, cites: [{source: S1, locator: "Oxford"}], how_known: "The editors."}
  - {value: "Colonial Office", role: "employed 1943-1946", kind: "government or state body", years: "1943-1946", certainty: 0.7, cites: [{source: S1, locator: "Colonial Office"}], how_known: "The editors."}
  - {value: "University College London", role: "Professor of Social Anthropology, later honorary research fellow", kind: university, certainty: 0.7, cites: [{source: S1, locator: "University College London"}], how_known: "The editors' closing note. Years not given."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 1025"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life dates are from the editors of one interview, not a second independent biography."
    - "A YouTube caption of a 2006 interview was not used."
    - "Purity and Danger was not opened."
  open_questions:
    - "A sentence of hers on whether physical events have exceptions. That would move B."

sources:
  - id: S1
    type: primary
    kind: other
    author: "Mary Douglas"
    citation: "Douglas, Mary. Interview by Mike Featherstone and Bryan S. Turner, Lancaster University, 7 November 1987. Printed in Theory, Culture & Society, 2022. PDF: https://research.gold.ac.uk/id/eprint/33216/1/douglas%20interview%20MF%20BST%20TCSAR22.pdf"
    url: "https://research.gold.ac.uk/id/eprint/33216/1/douglas%20interview%20MF%20BST%20TCSAR22.pdf"
    accessed: 2026-12-12
    reliability_note: "Her words in a later printing of the 1987 interview, with the editors' life note in the same PDF. The tape was not heard. One document, so life facts stay at 0.7. Interview ceiling for the spoken words."
    source_quality: "scholarly edition or monograph"
    used_for: [identity, basics, contribution, childhood, worldview, religion_conformity, institutions]
  - id: S2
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

# Mary Douglas

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Mary Douglas was born Margaret Mary Tew in San Remo in 1921 and died in 2007 [S1]. Purity and Danger is 1966 [S1]. In an interview on 7 November 1987 she says God looks after himself, and that she trusts him to make the work come out [S1]. primary_system is CHRIST. A is 1 at 0.7. B stays below the bar. She would not plot. The chart image was not redrawn.

## Life and work

A Sacred Heart convent, then Oxford, the Colonial Office from 1943 to 1946, and fieldwork in the Congo [S1]. She was a professor of social anthropology at University College London [S1].

## Contribution and impact

The span used is 1966 to 2007. The coarse band is 20c_late.

## Childhood and education

She says she was happy at the Convent of the Sacred Heart [S1]. The editors say Roman Catholicism was part of her childhood and youth [S1].

## Adult working worldview

Other people's religions, she says, do not affect God himself [S1]. She does not feel she has to defend God. She can do the questions and trust him with the result [S1]. A is 1. The alternative is 0. B stays below the bar. mid_basin stays below the bar because B is unset.

## Heritage (context only)

The convent and the editors' note of a Catholic youth are the heritage lines [S1]. Nothing further was read.

## Timing

She was 45 in 1966 [S1]. The interview is 1987, inside the span. No axis is at 3 or 4 with certainty 0.7.

## Lane B notes (labeled belief model)

The work is an anthropology of pollution and symbols [S1]. She does not identify God with the world [S1]. Belief, not a finding.

## Open questions

A sentence of her own on whether physical events have exceptions, which would move B. The miracle chapter of Purity and Danger describes other people's beliefs.

## Research log

- 2026-12-12: Read the 2022 printing of the 7 November 1987 Lancaster interview, including the editors' life note. A 2006 YouTube caption was not used. Purity and Danger was not opened.
- 2026-12-31: Re-read the 1987 interview. Trusting God with the result is not a statement about exceptions in physical events. B stays below the bar.
- 2026-12-26: Opened chapter 4 of Purity and Danger in a web PDF. The miracle passage is about believers in miracle-believing ages. B stays below the bar.
