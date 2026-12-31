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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read Saugstad's 2001 interview and the Guardian obituary. He says he does not believe in a naturalist world view and does not believe in materialism. The obituary says he was evasive on whether, or in what way, he believed in God. He does not place God. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from the Guardian obituary. The religion sentence is Andreas Saugstad's 2001 interview. primary_system BELOW_THRESHOLD. A and B below the bar: he rejects naturalism and materialism and does not state a locus or a law of events. Would not plot. Draft, not reviewed."}

identity:
  id: kripke-saul
  display_name: "Saul Kripke"
  roster:
    canonical_name: "Saul Kripke"
    rank: 389
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: philosophy-logic
    field_bucket: philosophy
  full_name: {value: "Saul Aaron Kripke", certainty: 0.7, cites: [{source: S1, locator: "Saul Aaron Kripke"}], how_known: "The Guardian obituary. One source for the middle name."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases: []

basics:
  birth:
    date: {value: "1940-11-13", certainty: 0.7, cites: [{source: S1, locator: "13 November 1940"}], how_known: "The Guardian obituary. One source."}
    place: {value: "Bay Shore, Long Island, New York", modern_name: "Bay Shore, New York, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Bay Shore"}], how_known: "The obituary."}
  death:
    date: {value: "2022-09-15", certainty: 0.7, cites: [{source: S1, locator: "15 September 2022"}], how_known: "The obituary. One source. It also says he died aged 81."}
    place: {value: UNKNOWN, how_known: "The obituary gives the day and not the place."}
  first_lasting_contribution_year: {value: 1959, certainty: 0.7, cites: [{source: S1, locator: "1959"}], how_known: "A Completeness Theorem in Modal Logic, written at 18, published in the Journal of Symbolic Logic in 1959. Naming and Necessity, the lectures of 1970 and the book of 1980, is later."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1959"}], how_known: "1959 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "New York"}], how_known: "The United States is North America in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Princeton"}], how_known: "Harvard, Rockefeller, Princeton, and CUNY are the posts named. Hebrew University is a visit."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The obituary uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "Naming and Necessity"}, {source: S2, locator: "the interview"}], how_known: "The books and the interview are English."}
  occupations: {value: ["philosopher", "logician", "professor"], certainty: 0.7, cites: [{source: S1, locator: "philosopher"}], how_known: "The obituary."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_late
  fields: {value: ["logic", "philosophy of language"], certainty: 0.7, cites: [{source: S1, locator: "1959"}, {source: S1, locator: "2011"}], how_known: "From the 1959 paper to Philosophical Troubles in 2011. Most of those years are 1950-1999, so the coarse band is 20c_late. He is not a scientist under P30."}
  lasting_original_contributions:
    - {value: "A Completeness Theorem in Modal Logic", year: 1959, kind: theory, lasting: "The obituary says the paper, written at 18, led Harvard to invite him and led Richard Montague to cancel a talk.", certainty: 0.7, cites: [{source: S1, locator: "1959"}], how_known: "The obituary. The paper was not opened."}
    - {value: "Naming and Necessity", year: 1970, kind: work, lasting: "Three lectures at Princeton in 1970, published as a book in 1980. The obituary calls the book one of the major philosophical works of the twentieth century.", certainty: 0.7, cites: [{source: S1, locator: "1970"}], how_known: "The obituary. The book was not opened. The latest dated volume in the obituary is Philosophical Troubles, 2011."}
  evidence_of_impact:
    - {value: "Rolf Schock Prize in logic and philosophy, 2001", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "2001"}], how_known: "The obituary."}
  major_works:
    - {value: "Naming and Necessity", year: 1980, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1980"}], how_known: "The obituary. Not opened."}
  honours:
    - {value: "Rolf Schock Prize", year: 2001, certainty: 0.7, cites: [{source: S1, locator: "2001"}], how_known: "The obituary."}
  definition_fit: {value: "clearly meets", rationale: "Naming and Necessity is a lasting original work in philosophy. The obituary marks it.", certainty: 0.7, cites: [{source: S1, locator: "Naming and Necessity"}], how_known: "The obituary."}

childhood:
  family_religion: {value: "Jewish", certainty: 0.7, cites: [{source: S1, locator: "rabbi"}], how_known: "The obituary: his father Myer Kripke was a rabbi at the Conservative Beth El Synagogue in Omaha, and his mother Dorothy Karp wrote educational Jewish books for children. Childhood, not the adult code."}
  family_religious_practice: {value: UNKNOWN, how_known: "The father's office is stated. A household practice in Saul's childhood is not, beyond the question he asked at three about God being everywhere."}
  parents_and_household:
    - {value: "Father Myer Kripke, rabbi at the Conservative Beth El Synagogue in Omaha. Mother Dorothy Karp, who wrote educational Jewish books for children.", role: parents, certainty: 0.7, cites: [{source: S1, locator: "Myer Kripke"}], how_known: "The obituary. An amendment on the page says the synagogue was Conservative, not Orthodox."}
  household_circumstances: {value: UNKNOWN, how_known: "Bay Shore is the birthplace. The Omaha years are the high-school years. The household is not described further."}
  schooling:
    - {value: "Omaha high school, then Harvard, mathematics. The BSc was his only degree.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "Harvard"}], how_known: "The obituary. He taught graduate logic at MIT while a Harvard student."}
  early_mathematics: {value: "advanced mathematics", certainty: 0.7, cites: [{source: S1, locator: "would have invented algebra"}], how_known: "The obituary says that by nine he would have invented algebra if it had not existed, and that the gift was seen at school. That is more than arithmetic. It is the obituary's report of what he later said."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Modal logic at 18 is the paper, not a geometry course before 17."}
  early_science_exposure: []
  key_early_reading:
    - {value: "Descartes, after his father said Descartes had written on whether one might be dreaming, and Hume at 12", certainty: 0.7, cites: [{source: S1, locator: "Descartes"}], how_known: "The obituary."}
  childhood_mentors:
    - {value: "His father, a rabbi, who pointed him to Descartes", certainty: 0.7, cites: [{source: S1, locator: "his father"}], how_known: "The obituary."}
  languages_in_childhood: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "Shakespeare"}], how_known: "He read Shakespeare by nine, on the obituary. Another home language is not named."}
  notable_events:
    - {value: "At three he asked whether, if God is everywhere, walking into the kitchen had squeezed part of God out of it.", certainty: 0.7, cites: [{source: S1, locator: "at the age of three"}], how_known: "The obituary. Childhood. Not the adult score."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1959-2011", certainty: 0.7, cites: [{source: S1, locator: "1959"}, {source: S1, locator: "2011"}], how_known: "From the 1959 paper to Philosophical Troubles. He died in 2022."}
  nominal_affiliations:
    - {value: "The interviewer reports that he keeps the Sabbath, including not using public transportation on Saturdays, and that he is not a nominal Jew.", certainty: 0.7, cites: [{source: S2, locator: "Sabbath"}], how_known: "Saugstad's interview article. The sentence is the interviewer's report of the practice, next to Kripke's own rejection of naturalism."}
  self_described_science_religion_relation: {value: "In the 2001 interview he says he does not believe in a naturalist world view and does not believe in materialism. He does not say where God is.", certainty: 0.7, cites: [{source: S2, locator: "naturalist world view"}], how_known: "(interview) The quotation in Saugstad's article."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "He rejects naturalism and materialism. He does not confess a God in the sentence, and the obituary says he was evasive on whether, or in what way, he believed in God. Sabbath keeping is practice. JUDA is the candidate. It is not scored from the practice report alone.", note: "The interview sentence and the obituary's 'evasive' line are why the code stays below the bar."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: JUDA, reason: "Sabbath keeping and a rabbi father. His own sentence does not confess the religion. Not scored."}
    - {code: ATHE, reason: "Against: he rejects naturalism and materialism."}
    - {code: DEISM, reason: "Not stated. He does not reject revelation in the pages read."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The interview rejects a naturalist world view. That bears on a locus and does not state one. The obituary says he was evasive on the personal question of God. The question at age three is childhood (P29).", note: "Rejection of naturalism, without a stated God."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). 'I do not believe in materialism' rejects one account and does not state whether events run by law or by a break in law. Naming and Necessity was not opened.", note: "The materialism sentence was the passage checked."}
    C_ledger: {value: UNKNOWN, how_known: "Not stated in the pages read."}
    D_authority: {value: UNKNOWN, how_known: "He says the division of land should not be taken from fundamentalist principles, and that politics and religion should not be mixed. That is not a ranking of revelation against observation on questions of fact."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether the same rules cover every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A and B are both below the bar.", note: "Both axes are under the bar."}
  statements:
    - text: "I don't have the prejudices many have today, I don't believe in a naturalist world view. I don't base my thinking on prejudices or a world view and do not believe in materialism."
      cites: [{source: S2, locator: "naturalist world view"}]
      date: "2001-02-25"
      context: "Andreas Saugstad's interview, published 25 February 2001, after he reports that Kripke keeps the Sabbath. Kripke has said religion can help him in philosophy."
      axes: [A_locus, B_cause]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "(interview) The page is the interviewer's own posting of the interview. It is not a recording. The date is the posting date."
  changes_over_life: []
  coder_notes: "Coder's call: the code, A, and B stay below the bar. Rejecting naturalism is not a stated God, and rejecting materialism is not a stated law of events. The obituary's 'evasive' line agrees that the personal question was not answered. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "A Jewish family is stated. No further label was read."}
  religious_heritage_by_birth: {value: "Jewish", certainty: 0.7, cites: [{source: S1, locator: "rabbi"}], how_known: "The obituary. Not the adult code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1959-2011", certainty: 0.7, cites: [{source: S1, locator: "1959"}, {source: S1, locator: "2011"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 19, certainty: 0.7, cites: [{source: S1, locator: "1940"}, {source: S1, locator: "1959"}], how_known: "1959 minus 1940, no month adjustment (P30). He was born in November, and the rule does not use the month."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The 2001 interview is inside the span and does not score 3 or 4.", certainty: 0.7, cites: [{source: S2, locator: "2001"}], how_known: "The interview."}
  worldview_during_major_work: {value: "The 2001 interview is inside 1959-2011. It is the rejection of naturalism. No later reversal was read.", certainty: 0.7, cites: [{source: S2, locator: "2001"}], how_known: "Naming and Necessity was not opened for a different view."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work is modal logic, a formal system.", certainty: 0.7, cites: [{source: S1, locator: "modal logic"}], how_known: "The obituary. Lane B only. The paper was not opened."}
  form_acquired: {value: "childhood or adolescence", certainty: 0.7, cites: [{source: S1, locator: "at the age of 18"}], how_known: "The completeness paper was written at 18. The obituary also says the mathematical gift was seen at school."}
  circle_present: {value: "no", rationale: "He does not identify a God with nature in the interview.", certainty: 0.7, cites: [{source: S2, locator: "naturalist"}], how_known: "The interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. A rejection of naturalism, without a stated God or a stated law, is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The question at age three is childhood."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: jewish
    detail: "The 2001 interview reports that he keeps the Sabbath and is not a nominal Jew. The obituary calls him an observant Jew and says he was evasive on how he believed in God."
    cites: [{source: S2, locator: "Sabbath"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his adult years."
  practice_gap:
    gap: aligned
    evidence: "The reported Sabbath practice matches a Jewish affiliation. No text in the pages read rejects a core Jewish claim. The refusal to divide land by fundamentalist principles is about politics."
    cites: [{source: S2, locator: "Sabbath"}]

institutions:
  - {value: "Harvard University", role: "student in mathematics; taught logic at MIT while there", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Harvard"}], how_known: "The obituary."}
  - {value: "Princeton University", role: "professor of philosophy, 1977-1998", kind: university, years: "1977-1998", certainty: 0.7, cites: [{source: S1, locator: "1977-98"}], how_known: "The obituary, including the correction that the Princeton post ended in 1998."}
  - {value: "City University of New York", role: "professor from 2003", kind: university, years: "from 2003", certainty: 0.7, cites: [{source: S1, locator: "2003"}], how_known: "The obituary."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 389"}], how_known: "The study roster."}
  controversies:
    - {value: "The obituary records Quentin Smith's claim that Ruth Barcan Marcus anticipated Naming and Necessity, and Scott Soames's rebuttal.", certainty: 0.7, cites: [{source: S1, locator: "Ruth Barcan Marcus"}], how_known: "The obituary. Not a worldview score."}
  data_quality_flags:
    - "The Sabbath practice is the interviewer's report. The naturalism sentence is the quotation."
    - "Naming and Necessity was not opened. A God sentence in the book would move A."
    - "The obituary says he was evasive on whether he believed in God. That is why A stays below the bar."
  open_questions:
    - "Naming and Necessity, if a sentence there states a God or a law of events."
    - "The place of death."

sources:
  - id: S1
    type: secondary
    kind: "journal article"
    author: "Jane O'Grady"
    citation: "O'Grady, Jane. 'Saul Kripke obituary.' The Guardian, 21 September 2022. https://www.theguardian.com/world/2022/sep/21/saul-kripke-obituary"
    url: "https://www.theguardian.com/world/2022/sep/21/saul-kripke-obituary"
    accessed: 2026-12-12
    reliability_note: "A signed obituary, amended 23 September 2022 on the Princeton dates and on the synagogue being Conservative. Used for the life. The remarks it attributes to Naming and Necessity were not checked in the book."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, institutions]
  - id: S2
    type: primary
    kind: other
    author: "Andreas Saugstad"
    citation: "Saugstad, Andreas. 'Saul Kripke, Genius Logician.' Go Inside, posted 25 February 2001. https://bolesblogs.com/2001/02/25/saul-kripke-genius-logician/"
    url: "https://bolesblogs.com/2001/02/25/saul-kripke-genius-logician/"
    accessed: 2026-12-12
    reliability_note: "The interviewer's posting of an interview he conducted in Oslo. The naturalism sentence is in quotation marks. The Sabbath is his report. Interview (P8) for the quotation."
    source_quality: "newspaper interview"
    used_for: [worldview, religion_conformity]
  - id: S3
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

# Saul Kripke

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Saul Aaron Kripke was born in Bay Shore, New York, on 13 November 1940, and died on 15 September 2022 [S1]. A completeness theorem in modal logic was published in 1959, and Naming and Necessity came from lectures in 1970 [S1]. In a 2001 interview he says he does not believe in a naturalist world view and does not believe in materialism [S2]. primary_system is below the bar. A and B are below the bar. He would not plot. The chart image was not redrawn.

## Life and work

The obituary gives the Omaha years, Harvard, Rockefeller, Princeton from 1977 to 1998, and CUNY from 2003 [S1]. The father was a Conservative rabbi [S1].

## Contribution and impact

The 1959 paper is the first dated work. Philosophical Troubles is 2011 [S1]. The coarse band is 20c_late. Naming and Necessity was not opened.

## Childhood and education

At three he asked whether walking into the kitchen had squeezed God out of the room [S1]. That is childhood. It is not the adult score.

## Adult working worldview

He says he does not have the prejudices of a naturalist world view and does not believe in materialism [S2]. The interviewer reports that he keeps the Sabbath [S2]. The obituary says he was evasive on whether, or in what way, he believed in God [S1]. Rejecting naturalism is not a stated place for God. Rejecting materialism is not a stated law of events. Both axes stay below the bar.

## Heritage (context only)

The rabbi father and the Jewish books are the obituary's account [S1]. They do not set the code.

## Timing

The span used is 1959 to 2011. He was 19 in 1959 [S1]. The interview is 2001, inside the span. No axis is at 3 or 4.

## Lane B notes (labeled belief model)

Modal logic is the form [S1]. The interview does not identify a God with nature [S2]. Not a completed mid-basin case. Belief, not a finding.

## Open questions

Naming and Necessity, if it states a God or a law. The place of death.

## Research log

- 2026-12-12: Read the Guardian obituary of 21 September 2022, including the correction, and Saugstad's interview as posted on 25 February 2001. Did not open Naming and Necessity.
- 2026-12-31: Re-read the interview and the obituary. Evasive on God. A stays below the bar.
