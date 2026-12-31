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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Michael Lewis in Vanity Fair, adapting The Undoing Project. Lewis says both Tversky and Kahneman were Jews in Israel who did not believe in God. That is Lewis's report, not a sentence of Tversky's. A moves from unknown to below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Encyclopedia.com entry. A UNKNOWN: no sentence of his on God was read. A later writer's statement that he did not believe in God is reported speech and was not scored. B 3 at 0.5 from the judgment experiments (P35). Would not plot. Draft, not reviewed."}

identity:
  id: tversky-amos
  display_name: "Amos Tversky"
  roster:
    canonical_name: "Amos Tversky"
    rank: 241
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: psychology
    field_bucket: psychology / neuroscience
  full_name: {value: "Amos Tversky", certainty: 0.7, cites: [{source: S1, locator: "Tversky, Amos"}], how_known: "The Encyclopedia.com entry. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1937-03-16", certainty: 0.7, cites: [{source: S1, locator: "16 March 1937"}], how_known: "The Encyclopedia.com entry. One source."}
    place: {value: "Haifa, Israel", modern_name: "Haifa, Israel", polity_then: "British Mandate of Palestine", certainty: 0.5, cites: [{source: S1, locator: "Haifa, Israel"}], how_known: "The entry says Haifa, Israel. In 1937 the place was under the British Mandate. The polity is held at 0.5 because the entry uses the later country name.", alternatives: [{value: "Haifa, British Mandate of Palestine", note: "The Mandate is the polity in 1937. The entry prints Israel.", cites: [{source: S1, locator: "Haifa"}]}]}
  death:
    date: {value: "1996-06-02", certainty: 0.7, cites: [{source: S1, locator: "2 June 1996"}], how_known: "The entry. One source."}
    place: {value: "Stanford, California", modern_name: "Stanford, California, United States", certainty: 0.7, cites: [{source: S1, locator: "Stanford, California"}], how_known: "The entry. One source."}
  first_lasting_contribution_year: {value: 1969, certainty: 0.7, cites: [{source: S1, locator: "1969"}], how_known: "The entry calls Intransitivity of Preferences (1969) one of the most frequently cited of his early publications."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1969"}], how_known: "1969 is in this bucket (P2)."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Haifa"}], how_known: "Israel is Middle East and North Africa in the region list."}
  region_of_work: {value: "Middle East and North Africa", certainty: 0.5, cites: [{source: S1, locator: "Hebrew University"}, {source: S1, locator: "Stanford"}], how_known: "He taught at the Hebrew University from 1966 to 1978 and then at Stanford. The first-lasting year 1969 falls in the Jerusalem years. Later work is in North America. The region of work is held at 0.5 because the span crosses both.", alternatives: [{value: "North America", note: "If the Stanford years carry the region, the value is North America. The 1969 paper is inside the Jerusalem teaching years.", cites: [{source: S1, locator: "1978"}]}]}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The entry uses he."}
  languages_of_work: {value: [English, Hebrew], certainty: 0.5, cites: [{source: S1, locator: "Hebrew University"}], how_known: "The papers named are English. Hebrew is inferred from the Jerusalem post and was not named as a language of the papers. Held at 0.5."}
  occupations: {value: ["psychologist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "mathematical psychology"}], how_known: "The entry."}

contribution:
  primary_domain: psychology
  era_bucket: 20c_late
  fields: {value: ["judgment and decision making", "heuristics and biases", "prospect theory"], certainty: 0.7, cites: [{source: S1, locator: "1969"}, {source: S1, locator: "1979"}], how_known: "From the 1969 paper to Prospect Theory in 1979 and the 1982 collection. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Intransitivity of Preferences", year: 1969, kind: work, lasting: "The entry says the 1969 paper is one of the most frequently cited of his early publications, and that it reports a procedure that induces violations of transitivity.", certainty: 0.7, cites: [{source: S1, locator: "1969"}], how_known: "The entry. The paper was not opened. He is a scientist under P30 and the P35 addendum: the work makes testable claims about human judgment."}
    - {value: "Heuristics and biases, with Daniel Kahneman, including Judgment under Uncertainty (1974)", year: 1974, kind: theory, lasting: "The entry says the 1974 article brought heuristics and biases to a wide readership, and that the collaboration laid the foundations of the field.", certainty: 0.7, cites: [{source: S1, locator: "1974"}], how_known: "The entry."}
    - {value: "Prospect Theory, with Daniel Kahneman", year: 1979, kind: theory, lasting: "The entry calls Prospect Theory arguably their most important joint work, a descriptive theory of risky choice.", certainty: 0.7, cites: [{source: S1, locator: "1979"}], how_known: "The entry."}
  evidence_of_impact:
    - {value: "The entry says he published more articles in Psychological Review than anyone else in the journal's history.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "Psychological Review"}], how_known: "The entry."}
  major_works:
    - {value: "Judgment under Uncertainty: Heuristics and Biases, edited with Kahneman and Slovic", year: 1982, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1982"}], how_known: "The entry. Not opened."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The judgment papers and prospect theory are lasting original work. The entry marks the influence. The Nobel Prize went to Kahneman after Tversky's death.", certainty: 0.7, cites: [{source: S1, locator: "Nobel Prize"}], how_known: "The entry."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The entry does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father Yosef, trained in medicine, worked as a veterinarian. Mother Genia, a social worker who served in the Knesset from 1948 until her death in 1964. The parents had emigrated from Poland via Russia.", role: parents, certainty: 0.7, cites: [{source: S1, locator: "Yosef"}], how_known: "The entry."}
  household_circumstances: {value: "Born in Haifa to parents who had emigrated from Poland via Russia.", certainty: 0.7, cites: [{source: S1, locator: "emigrated from Poland"}], how_known: "The entry."}
  schooling:
    - {value: "Hebrew University of Jerusalem, bachelor of arts in 1961, philosophy and psychology.", stage: university, years: "to 1961", certainty: 0.7, cites: [{source: S1, locator: "1961"}], how_known: "The entry."}
    - {value: "University of Michigan, Ph.D. in 1965.", stage: university, years: "to 1965", certainty: 0.7, cites: [{source: S1, locator: "1965"}], how_known: "The entry."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events:
    - {value: "Served in the Israeli Defense Forces, rose to captain in a paratrooper unit, and was wounded in 1956 during an exercise. The entry says he received Israel's highest military decoration for the rescue.", certainty: 0.7, cites: [{source: S1, locator: "1956"}], how_known: "The entry. Before the lasting papers."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1969-1982", certainty: 0.7, cites: [{source: S1, locator: "1969"}, {source: S1, locator: "1982"}], how_known: "From the 1969 paper to the 1982 collection. He died in 1996. Later papers were not dated on the page used to extend the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The entry does not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Encyclopedia.com entry. It does not give a sentence of his on God. A later magazine sentence that he did not believe in God is another writer's report, not his words, and it was not scored."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "A later writer's report. Not his sentence. Not scored."}
    - {code: JUDA, reason: "The family and the country are not an adult confession. Not scored."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "Michael Lewis says both men were Jews in Israel who did not believe in God. That is his report. No sentence of Tversky's was read that says where God is, or that there is no God.", note: "The biographer's word is the evidence, and it is not his sentence.", cites: [{source: S3, locator: "did not believe in God"}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "heuristics"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30; P35 addendum). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the judgment experiments are B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the heuristics papers are read as an exceptionless account of judgment, B is 4. The entry does not say that, and the papers were not opened.", cites: [{source: S1, locator: "1974"}]}], rationale: "Leans LIO, from the work alone: the experiments treat judgment as following regular heuristics that sometimes err. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. A magazine report is not his sentence. Coder's call: B 3 at 0.5 from the work. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Parents who had emigrated from Poland via Russia to Israel.", certainty: 0.7, cites: [{source: S1, locator: "Poland via Russia"}], how_known: "The entry. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The entry does not name a religion of birth."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1969-1982", certainty: 0.7, cites: [{source: S1, locator: "1969"}, {source: S1, locator: "1982"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 32, certainty: 0.7, cites: [{source: S1, locator: "1937"}, {source: S1, locator: "1969"}], how_known: "1969 minus 1937, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work. No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored B is an inference. A is unknown.", certainty: 0.7, cites: [{source: S1, locator: "the entry"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the entry"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work uses formal models of judgment and choice.", certainty: 0.7, cites: [{source: S1, locator: "prospect theory"}], how_known: "The entry. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1965"}], how_known: "The doctorate is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the entry"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A judgment science with the locus unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The magazine report is not Lane A evidence."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Encyclopedia.com entry does not state an adult religious affiliation in his own words."
  conformity_pressure:
    level: unknown
    evidence: "The entry does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation of his own to compare."

institutions:
  - {value: "Hebrew University of Jerusalem", role: "student, then teacher from 1966 to 1978", kind: university, years: "1966-1978", certainty: 0.7, cites: [{source: S1, locator: "Hebrew University"}], how_known: "The entry."}
  - {value: "University of Michigan", role: "doctoral student, Ph.D. 1965", kind: university, years: "to 1965", certainty: 0.7, cites: [{source: S1, locator: "1965"}], how_known: "The entry."}
  - {value: "Stanford University", role: "professor from 1978", kind: university, years: "from 1978", certainty: 0.7, cites: [{source: S1, locator: "Stanford University"}], how_known: "The entry."}
collaborators:
  - {value: "Daniel Kahneman, collaborator on heuristics and prospect theory", relation: collaborator, roster_id: kahneman-daniel, certainty: 0.7, cites: [{source: S1, locator: "Daniel Kahneman"}], how_known: "The entry. The roster id is in person_ids.csv."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 241"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on one Encyclopedia.com entry."
    - "The papers were not opened."
    - "A magazine sentence that he did not believe in God was seen in search and was not scored. It is reported speech."
  open_questions:
    - "A sentence of his own on God. That could score A."
    - "Open a paper for a sentence on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopedia.com"
    citation: "Encyclopedia.com. 'Tversky, Amos.' Born Haifa, 16 March 1937. Died Stanford, 2 June 1996. Intransitivity of Preferences, 1969. Judgment under Uncertainty, 1974. Prospect Theory, 1979. https://www.encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/tversky-amos"
    url: "https://www.encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/tversky-amos"
    accessed: 2026-12-26
    reliability_note: "A reference entry drawn from a dictionary of scientific biography. One source for the life facts, so those stay at 0.7. Used for the life and the work. Not used for a worldview score."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions, collaborators]
  - id: S2
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S3
    type: secondary
    kind: other
    author: "Michael Lewis"
    citation: "Lewis, Michael. 'How Two Trailblazing Psychologists Turned the World of Decision Science Upside Down.' Vanity Fair, 14 November 2016. Adapted from The Undoing Project. 'Both were Jews, in Israel, who did not believe in God.' https://www.vanityfair.com/news/2016/11/decision-science-daniel-kahneman-amos-tversky"
    url: "https://www.vanityfair.com/news/2016/11/decision-science-daniel-kahneman-amos-tversky"
    accessed: 2026-12-31
    reliability_note: "A magazine adaptation of a biography. The disbelief line is Lewis's report. Not used to score A."
    source_quality: "other"
    used_for: [worldview]
---

# Amos Tversky

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Amos Tversky was born on 16 March 1937 in Haifa and died on 2 June 1996 in Stanford [S1]. Intransitivity of Preferences is 1969 [S1]. No sentence of his on God was read. A is unknown. B is 3 at 0.5 from the work. He would not plot. The chart image was not redrawn.

## Life and work

Haifa, the Hebrew University, Michigan, and Stanford [S1].

## Contribution and impact

The span used is 1969 to 1982. The coarse band is 20c_late.

## Childhood and education

Haifa, then the Hebrew University and Michigan [S1]. The household religion was not stated.

## Adult working worldview

No sentence of his on God was read. A is unknown. The judgment work supports B 3 at 0.5. He would not plot.

## Heritage (context only)

The parents' emigration is context only [S1].

## Timing

He was 32 in 1969 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work uses formal models of choice [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. The papers.

## Research log

- 2026-12-31: Read Lewis in Vanity Fair. The disbelief line is his report. A moves to below the bar.
- 2026-12-26: Read the Encyclopedia.com entry. A later magazine report that he did not believe in God was not scored.
