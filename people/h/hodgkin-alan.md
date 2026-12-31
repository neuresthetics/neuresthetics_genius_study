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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the Society for Neuroscience autobiography. He comes from a long line of Quakers, his father was a Quaker and pacifist, and his mother was buoyed by some inner faith. Those are family lines. No adult sentence of his on God was found. A stays unknown. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel biographical note and the Society for Neuroscience autobiography. A UNKNOWN: the Quaker line is family background, and no adult sentence of his on God was read. B 3 at 0.5 from the 1952 nerve papers (P35). Would not plot. Draft, not reviewed."}

identity:
  id: hodgkin-alan
  display_name: "Alan Hodgkin"
  roster:
    canonical_name: "Alan Hodgkin"
    rank: 435
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: neuroscience
    field_bucket: psychology / neuroscience
  full_name: {value: "Alan Lloyd Hodgkin", certainty: 0.7, cites: [{source: S1, locator: "Alan Lloyd Hodgkin"}], how_known: "The Nobel biographical note. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Alan L. Hodgkin", kind: other, cites: [{source: S1, locator: "Alan L. Hodgkin"}]}

basics:
  birth:
    date: {value: "1914-02-05", certainty: 0.7, cites: [{source: S1, locator: "February 5th, 1914"}], how_known: "The Nobel biographical note. One source."}
    place: {value: "Banbury, Oxfordshire", modern_name: "Banbury, Oxfordshire, United Kingdom", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "Banbury"}], how_known: "The Nobel biographical note. One source."}
  death:
    date: {value: "1998-12-20", certainty: 0.7, cites: [{source: S1, locator: "December 20, 1998"}], how_known: "The Nobel page note. One source."}
    place: {value: UNKNOWN, how_known: "The pages used do not name the place of death."}
  first_lasting_contribution_year: {value: 1952, certainty: 0.7, cites: [{source: S2, locator: "Hodgkin and Huxley, 1952a"}], how_known: "The autobiography cites the 1952 papers with Huxley. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1952"}], how_known: "1952 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Oxfordshire"}], how_known: "The United Kingdom is Northern Europe."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Cambridge"}], how_known: "Cambridge and Plymouth. The United Kingdom is Northern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The Nobel note uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S2, locator: "J Physiol"}], how_known: "The papers named are in English."}
  occupations: {value: ["physiologist", "biophysicist"], certainty: 0.7, cites: [{source: S1, locator: "Physiology Laboratory"}], how_known: "The Nobel note."}

contribution:
  primary_domain: biology
  era_bucket: 20c_late
  fields: {value: ["nerve conduction", "ionic currents", "action potential"], certainty: 0.7, cites: [{source: S2, locator: "1952"}], how_known: "The 1952 papers. The autobiography also describes later work on photoreceptors, without a closing year on the pages used. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The ionic account of the nerve action potential, with Andrew Huxley", year: 1952, kind: theory, lasting: "The autobiography says Hodgkin and Huxley established the ionic basis of the resting potential and of nerve conduction, and it cites the 1952 papers.", certainty: 0.7, cites: [{source: S2, locator: "ionic basis of nerve conduction"}], how_known: "The autobiography."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physiology or Medicine, shared with Andrew Huxley and John Eccles, 1963", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "Nobel Prize for Medicine or Physiology (1963)"}], how_known: "The autobiography heading. The Nobel biographical note is the 1963 award page."}
  major_works:
    - {value: "The 1952 Journal of Physiology papers with Huxley on membrane current in the squid axon", year: 1952, kind: "paper or paper series", certainty: 0.7, cites: [{source: S2, locator: "1952d"}], how_known: "The autobiography bibliography. The papers were not opened."}
  honours:
    - {value: "Nobel Prize in Physiology or Medicine", year: 1963, certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page."}
    - {value: "President of the Royal Society", year: 1970, certainty: 0.7, cites: [{source: S1, locator: "December 1970"}], how_known: "The Nobel biographical note."}
  definition_fit: {value: "clearly meets", rationale: "The ionic account of the action potential is lasting original work. The Nobel award marks the later recognition.", certainty: 0.7, cites: [{source: S2, locator: "Nobel Prize"}], how_known: "The autobiography."}

childhood:
  family_religion: {value: "The autobiography says he comes from a long line of Quakers.", certainty: 0.7, cites: [{source: S2, locator: "long line of Quakers"}], how_known: "His own autobiography. Childhood and heritage, off the adult score (P29)."}
  family_religious_practice: {value: "He says his father, as a Quaker and pacifist, took no direct part in military activities in the First World War.", certainty: 0.7, cites: [{source: S2, locator: "Quaker and pacifist"}], how_known: "The autobiography."}
  parents_and_household:
    - {value: "Parents George Hodgkin and Mary Wilson Hodgkin.", certainty: 0.7, cites: [{source: S1, locator: "George Hodgkin"}], how_known: "The Nobel biographical note."}
  household_circumstances: {value: "His father died in Baghdad in 1918.", certainty: 0.7, cites: [{source: S1, locator: "Baghdad in 1918"}], how_known: "The Nobel biographical note."}
  schooling:
    - {value: "The Downs School, Malvern, 1923-1927.", stage: "grammar or secondary school", years: "1923-1927", certainty: 0.7, cites: [{source: S1, locator: "Downs School"}], how_known: "The Nobel biographical note."}
    - {value: "Greshams School, Holt, 1927-1932.", stage: "grammar or secondary school", years: "1927-1932", certainty: 0.7, cites: [{source: S1, locator: "Greshams School"}], how_known: "The Nobel biographical note."}
    - {value: "Trinity College, Cambridge, 1932-1936.", stage: university, years: "1932-1936", certainty: 0.7, cites: [{source: S1, locator: "Trinity College"}], how_known: "The Nobel biographical note."}
  early_mathematics: {value: UNKNOWN, how_known: "The Nobel note says a teacher advised him to learn mathematics. The level before about 18 is not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "He says his mother encouraged his interest in natural history.", certainty: 0.7, cites: [{source: S2, locator: "natural history"}], how_known: "The autobiography."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Banbury"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1952", certainty: 0.7, cites: [{source: S2, locator: "1952"}], how_known: "The one dated lasting contribution listed. Later photoreceptor work is described without a closing year on the pages used."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Nobel biographical note and the Society for Neuroscience autobiography. The Quaker line is family background. No adult confession of his was read."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The Quaker family line. Not an adult confession. Not scored."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Re-read the Society for Neuroscience autobiography on 2026-12-31. He describes a Quaker family and his mother's inner faith. He does not say where God is, or that there is no God."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S2, locator: "1952"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the 1952 nerve work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the membrane equations are read as an exceptionless account of that axon, B is 4. The autobiography does not say that.", cites: [{source: S2, locator: "Hodgkin-Huxley"}]}], rationale: "Leans LIO, from the work alone: the action potential is given an ionic mechanism. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The nerve work is one physical system. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. The Quaker line is heritage. Coder's call: B 3 at 0.5 from the 1952 papers. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated beyond the English birth."}
  religious_heritage_by_birth: {value: "Quaker family line, as he states it.", certainty: 0.7, cites: [{source: S2, locator: "long line of Quakers"}], how_known: "The autobiography. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1952", certainty: 0.7, cites: [{source: S2, locator: "1952"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 38, certainty: 0.7, cites: [{source: S1, locator: "1914"}, {source: S2, locator: "1952"}], how_known: "1952 minus 1914."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown. The B score is inferred from the work, which is not an LIO-type view (P27).", certainty: 0.7, cites: [{source: S2, locator: "the autobiography"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "No adult sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S2, locator: "the autobiography"}], how_known: "The pages read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work writes equations for membrane current and conduction.", certainty: 0.7, cites: [{source: S2, locator: "equations"}], how_known: "The autobiography. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "mathematics and physics"}], how_known: "The mathematical training named is undergraduate and later. Lane B only."}
  circle_present: {value: "unclear", rationale: "No adult sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S2, locator: "the autobiography"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A nerve theory with A unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The equations are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages read give a Quaker family line. They do not state an adult affiliation of his."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Trinity College, Cambridge", role: "student, then fellow", kind: university, years: "from 1932", certainty: 0.7, cites: [{source: S1, locator: "Trinity College"}], how_known: "The Nobel biographical note."}
  - {value: "Laboratory of the Marine Biological Association, Plymouth", role: "experiments on giant nerve fibres", kind: "research institute", years: "from 1947", certainty: 0.7, cites: [{source: S1, locator: "Plymouth"}], how_known: "The Nobel biographical note."}
  - {value: "Royal Society", role: "Foulerton Research Professor, then president", kind: "research institute", years: "from 1951", certainty: 0.7, cites: [{source: S1, locator: "Royal Society"}], how_known: "The Nobel biographical note."}
collaborators:
  - {value: "Andrew Huxley, coauthor of the 1952 papers", relation: collaborator, roster_id: huxley-andrew, certainty: 0.7, cites: [{source: S2, locator: "Andrew Huxley"}], how_known: "The autobiography. The roster id is in person_ids.csv."}
  - {value: "Bernard Katz, coauthor of the 1952 current papers", relation: collaborator, certainty: 0.7, cites: [{source: S2, locator: "Katz"}], how_known: "The autobiography bibliography. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 435"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Nobel biographical note and the Society for Neuroscience autobiography."
    - "The 1952 papers were not opened."
    - "The death place was not on the pages used."
    - "Later photoreceptor work was not given a closing year."
  open_questions:
    - "An adult sentence of his on God. That could score A."
    - "A dated last lasting contribution, if the photoreceptor work should extend the span."

sources:
  - id: S1
    type: primary
    kind: "institutional page"
    author: "Alan L. Hodgkin"
    citation: "Hodgkin, Alan L. Biographical. NobelPrize.org. Born Banbury, 5 February 1914. Died 20 December 1998. https://www.nobelprize.org/prizes/medicine/1963/hodgkin/biographical/"
    url: "https://www.nobelprize.org/prizes/medicine/1963/hodgkin/biographical/"
    accessed: 2026-12-26
    reliability_note: "The Nobel biographical note, written at the time of the award, with a later death line. Used for the life. Not used for a worldview score."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
  - id: S2
    type: primary
    kind: "book chapter"
    author: "Alan L. Hodgkin"
    citation: "Hodgkin, Alan L. Autobiography. The History of Neuroscience in Autobiography, volume 1. Society for Neuroscience. Quaker family. 1952 papers with Huxley. https://www.sfn.org/-/media/SfN/Documents/TheHistoryofNeuroscience/Volume-1/c8.pdf"
    url: "https://www.sfn.org/-/media/SfN/Documents/TheHistoryofNeuroscience/Volume-1/c8.pdf"
    accessed: 2026-12-26
    reliability_note: "His own autobiography. Used for the family religion, the work, and the 1952 dates. Re-read on 2026-12-31. No adult sentence on God was found."
    source_quality: "primary / own words"
    used_for: [contribution, childhood, worldview, heritage, collaborators]
  - id: S3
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

# Alan Hodgkin

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alan Lloyd Hodgkin was born on 5 February 1914 in Banbury and died on 20 December 1998 [S1]. With Andrew Huxley he published the 1952 papers on ionic currents in nerve [S2]. No adult sentence of his on God was read. A is unknown. B is 3 at 0.5 from the nerve work. He would not plot. The chart image was not redrawn.

## Life and work

Banbury, Cambridge, wartime radar, and Plymouth [S1].

## Contribution and impact

The span used is 1952. The coarse band is 20c_late.

## Childhood and education

A Quaker family line, Malvern, Holt, and Trinity [S2] [S1].

## Adult working worldview

No adult sentence of his on God was read. A is unknown. B is 3 at 0.5 from the 1952 papers. He would not plot.

## Heritage (context only)

He says he comes from a long line of Quakers [S2]. Context only.

## Timing

The age at the first lasting work is 38. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work writes membrane equations [S2]. No circle was scored. Belief, not a finding.

## Open questions

An adult sentence of his on God. A dated last lasting contribution.

## Research log

- 2026-12-31: Re-read the Society for Neuroscience autobiography. The Quaker line and the mother's inner faith are family background. A stays unknown.
- 2026-12-26: Read the Nobel biographical note and the Society for Neuroscience autobiography. The 1952 papers were not opened.
