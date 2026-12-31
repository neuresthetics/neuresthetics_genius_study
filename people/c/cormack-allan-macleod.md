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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the Nobel autobiographical note. He is disenchanted with what the formal religions tell us about the nature of man. That still does not say where God is, or that there is no God. A stays below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel autobiographical note. A BELOW_THRESHOLD: he says he has become disenchanted with what the formal religions tell us about the nature of man, and he does not say where God is. B 3 at 0.5 from the CT papers (P35). Would not plot. Draft, not reviewed."}

identity:
  id: cormack-allan-macleod
  display_name: "Allan MacLeod Cormack"
  roster:
    canonical_name: "Allan MacLeod Cormack"
    rank: 453
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: medicine
    field_bucket: medicine
  full_name: {value: "Allan M. Cormack", certainty: 0.7, cites: [{source: S1, locator: "Allan M. Cormack"}], how_known: "The Nobel autobiographical note. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1924", certainty: 0.7, cites: [{source: S1, locator: "1924"}], how_known: "The Nobel note. One source. The day is not given."}
    place: {value: "Johannesburg", modern_name: "Johannesburg, South Africa", polity_then: "Union of South Africa", certainty: 0.7, cites: [{source: S1, locator: "Johannesburg"}], how_known: "The Nobel note. One source."}
  death:
    date: {value: "1998-05-07", certainty: 0.7, cites: [{source: S1, locator: "May 7, 1998"}], how_known: "The Nobel page note. One source."}
    place: {value: UNKNOWN, how_known: "The page does not name the place of death."}
  first_lasting_contribution_year: {value: 1963, certainty: 0.7, cites: [{source: S1, locator: "1963 and 1964"}], how_known: "The Nobel note. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1963"}], how_known: "1963 is in this bucket (P2)."}
  region_of_birth: {value: "Sub-Saharan Africa", certainty: 0.7, cites: [{source: S1, locator: "Johannesburg"}], how_known: "South Africa is Sub-Saharan Africa."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Tufts"}], how_known: "Tufts, after the Cape Town years. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "I"}], how_known: "The Nobel note is in his voice."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "published"}], how_known: "Inferred. Held at 0.5."}
  occupations: {value: ["physicist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "Physics Department"}], how_known: "The Nobel note."}

contribution:
  primary_domain: physics
  era_bucket: 20c_late
  fields: {value: ["CT scanning", "reconstruction", "nuclear physics"], certainty: 0.7, cites: [{source: S1, locator: "1963"}, {source: S1, locator: "1972"}], how_known: "From the 1963 papers to the 1970-72 return to CT problems. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The reconstruction method that became known as CAT-scanning, published in 1963 and 1964", year: 1963, kind: method, lasting: "The Nobel note says he published the results in 1963 and 1964, and that after 1970-72 he devoted much of his time to CT-scanning problems.", certainty: 0.7, cites: [{source: S1, locator: "CAT-scanning"}], how_known: "The Nobel note. The papers were not opened."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physiology or Medicine, 1979, shared with Godfrey Hounsfield", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page."}
  major_works:
    - {value: "The 1963 and 1964 papers on the CT problem", year: 1963, kind: "paper or paper series", certainty: 0.7, cites: [{source: S1, locator: "1963 and 1964"}], how_known: "The Nobel note."}
  honours:
    - {value: "Nobel Prize in Physiology or Medicine", year: 1979, certainty: 0.7, cites: [{source: S1, locator: "Nobel Week"}], how_known: "The Nobel page."}
  definition_fit: {value: "clearly meets", rationale: "The CT reconstruction method is lasting original work. The Nobel award marks the later recognition.", certainty: 0.7, cites: [{source: S1, locator: "CAT-scanning"}], how_known: "The Nobel note."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Nobel note does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "His mother had been a teacher. His father was an engineer with the Post Office.", certainty: 0.7, cites: [{source: S1, locator: "Post Office"}], how_known: "The Nobel note."}
  household_circumstances: {value: "After his father's death in 1936 the family settled in Cape Town.", certainty: 0.7, cites: [{source: S1, locator: "1936"}], how_known: "The Nobel note."}
  schooling:
    - {value: "Rondebosch Boys High School, Cape Town.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "Rondebosch"}], how_known: "The Nobel note."}
    - {value: "University of Cape Town, bachelor's and master's, then research student at St. John's College, Cambridge.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "University of Cape Town"}], how_known: "The Nobel note."}
  early_mathematics: {value: UNKNOWN, how_known: "He says astronomy increased his fondness for mathematics. The level before about 18 is not stated as a grade."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "He became intensely interested in astronomy and read Eddington and Jeans.", certainty: 0.7, cites: [{source: S1, locator: "astronomy"}], how_known: "The Nobel note."}
  key_early_reading:
    - {value: "Popular works of Eddington and Jeans.", certainty: 0.7, cites: [{source: S1, locator: "Eddington"}], how_known: "The Nobel note."}
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Cape Town"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1963-1972", certainty: 0.7, cites: [{source: S1, locator: "1963"}, {source: S1, locator: "1970-72"}], how_known: "From the 1963 papers to the 1970-72 return to CT problems."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The Nobel note does not say how science stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Checked the Nobel autobiographical note. He says he has become increasingly disenchanted with what the formal religions tell us about the nature of man. That is a judgment on those teachings. It is not a confession and not a denial of God.", note: "The disenchantment sentence is the evidence."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Against: disenchantment with formal religions is not a denial of God."}
    - {code: AGNOS, reason: "Not stated."}
    - {code: CHRIST, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "He says he has become increasingly disenchanted with what the formal religions tell us about the nature of man. He does not say where God is, or that there is no God. The evidence is present and stays below the bar.", note: "The disenchantment sentence was the passage checked."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "1963 and 1964"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the CT papers are B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the reconstruction method is read as an exceptionless account of those measurements, B is 4. The Nobel note does not say that.", cites: [{source: S1, locator: "CAT-scanning"}]}], rationale: "Leans LIO, from the work alone: a scan is reconstructed from measured projections. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The CT work is one measurement method. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A stays below the bar, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "I have become increasingly disenchanted with what the thinkers of the so-called Age of Enlightenment tell us about the nature of man, and with what the formal religions and doctrinaire political theorists tell us about the same subject."
      cites: [{source: S1, locator: "formal religions"}]
      context: "The Nobel autobiographical note, written at the time of the 1979 award."
      axes: [A_locus]
      kind: "autobiography"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "Read on the Nobel page. Disenchantment with formal religions. Not a locus."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay below the bar. Disenchantment is not a locus. Coder's call: B 3 at 0.5 from the CT papers. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "His parents went from the north of Scotland to South Africa.", certainty: 0.7, cites: [{source: S1, locator: "north of Scotland"}], how_known: "The Nobel note. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1963-1972", certainty: 0.7, cites: [{source: S1, locator: "1963"}, {source: S1, locator: "1970-72"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 39, certainty: 0.7, cites: [{source: S1, locator: "1924"}, {source: S1, locator: "1963"}], how_known: "1963 minus 1924."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. The B score is inferred from the work.", certainty: 0.7, cites: [{source: S1, locator: "the note"}], how_known: "The page read."}
  worldview_during_major_work: {value: "The disenchantment sentence is in the 1979 note, after the span.", certainty: 0.7, cites: [{source: S1, locator: "formal religions"}], how_known: "The Nobel note."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work reconstructs a section from measured projections.", certainty: 0.7, cites: [{source: S1, locator: "CAT-scanning"}], how_known: "The Nobel note. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "physics"}], how_known: "The physics training is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the note"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A reconstruction method with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The method is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Nobel note records disenchantment with formal religions. It does not state an adult affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The Nobel note does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "University of Cape Town", role: "student, then lecturer", kind: university, years: "to 1950 and after", certainty: 0.7, cites: [{source: S1, locator: "University of Cape Town"}], how_known: "The Nobel note."}
  - {value: "Tufts University", role: "faculty, then chairman of physics", kind: university, years: "from the sabbatical years", certainty: 0.7, cites: [{source: S1, locator: "Tufts University"}], how_known: "The Nobel note."}
collaborators:
  - {value: "Godfrey Hounsfield, named by the Nobel award as the other laureate", relation: collaborator, roster_id: hounsfield-godfrey, certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page. The roster id is in person_ids.csv. The autobiographical note itself does not name him."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 453"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Nobel autobiographical note."
    - "The birth day is not given."
    - "The 1963 and 1964 papers were not opened."
  open_questions:
    - "A sentence of his on God. That could score A."

sources:
  - id: S1
    type: primary
    kind: "institutional page"
    author: "Allan M. Cormack"
    citation: "Cormack, Allan M. Biographical. NobelPrize.org. Born Johannesburg, 1924. Died 7 May 1998. CT papers, 1963 and 1964. https://www.nobelprize.org/prizes/medicine/1979/cormack/biographical/"
    url: "https://www.nobelprize.org/prizes/medicine/1979/cormack/biographical/"
    accessed: 2026-12-26
    reliability_note: "His Nobel autobiographical note, with a later death line. Used for the life, the disenchantment sentence, and the work."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions, collaborators, heritage]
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
---

# Allan MacLeod Cormack

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Allan M. Cormack was born in Johannesburg in 1924 and died on 7 May 1998 [S1]. In 1963 and 1964 he published the reconstruction work that became known as CAT-scanning [S1]. He says he became disenchanted with what the formal religions tell us about the nature of man [S1]. A stays below the bar. B is 3 at 0.5 from the CT papers. He would not plot. The chart image was not redrawn.

## Life and work

Johannesburg, Cape Town, Cambridge, and Tufts [S1].

## Contribution and impact

The span used runs from 1963 to 1972. The coarse band is 20c_late.

## Childhood and education

Rondebosch, Cape Town, and Cambridge [S1]. The household religion was not stated.

## Adult working worldview

The disenchantment sentence does not place God. A stays below the bar. B is 3 at 0.5 from the CT papers. He would not plot.

## Heritage (context only)

His parents went from the north of Scotland to South Africa [S1]. Context only.

## Timing

The age at the first lasting work is 39. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work reconstructs a section from projections [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God.

## Research log

- 2026-12-31: Re-read the Nobel autobiographical note. A stays below the bar.
- 2026-12-26: Read the Nobel autobiographical note. The 1963 and 1964 papers were not opened.
