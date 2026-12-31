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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read a 2012 memorial that reprints the Economist obituary: he explained that he was not atheist but agnostic. That matches the autobiography and still does not deny a deity. Death date 30 May 2012 from the same memorial. A stays below the bar. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life and the agnostic sentence from the Society for Neuroscience autobiography. AGNOS at 0.7. A BELOW_THRESHOLD: explicit suspension, with no stated disbelief (P38). B 3 at 0.5 from the 1952 papers (P35). Would not plot. Draft, not reviewed."}

identity:
  id: huxley-andrew
  display_name: "Andrew Huxley"
  roster:
    canonical_name: "Andrew Huxley"
    rank: 460
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: neuroscience
    field_bucket: psychology / neuroscience
  full_name: {value: "Andrew F. Huxley", certainty: 0.7, cites: [{source: S1, locator: "Andrew F. Huxley"}], how_known: "The Society for Neuroscience autobiography. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1917-11-22", certainty: 0.7, cites: [{source: S1, locator: "November 22, 1917"}], how_known: "The autobiography. One source."}
    place: {value: "Hampstead, London", modern_name: "London, United Kingdom", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "Hampstead, London"}], how_known: "The autobiography. One source."}
  death:
    date: {value: "2012-05-30", certainty: 0.7, cites: [{source: S3, locator: "May 30th 2012"}], how_known: "The 2012 memorial. One source."}
    place: {value: UNKNOWN, how_known: "Not stated on the pages read."}
  first_lasting_contribution_year: {value: 1952, certainty: 0.7, cites: [{source: S1, locator: "published in 1952"}], how_known: "The autobiography. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1952"}], how_known: "1952 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "London"}], how_known: "The United Kingdom is Northern Europe."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Cambridge"}], how_known: "Cambridge and London. The United Kingdom is Northern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "I"}], how_known: "The autobiography is in his voice."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "published in 1952"}], how_known: "The papers named are in English."}
  occupations: {value: ["physiologist", "biophysicist"], certainty: 0.7, cites: [{source: S1, locator: "Physiology"}], how_known: "The autobiography."}

contribution:
  primary_domain: biology
  era_bucket: 20c_late
  fields: {value: ["nerve conduction", "muscle contraction", "sliding filament"], certainty: 0.7, cites: [{source: S1, locator: "1952"}], how_known: "The autobiography summary names the nerve work and the later sliding-filament theory. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The 1952 papers with Alan Hodgkin on the nerve action potential", year: 1952, kind: theory, lasting: "The autobiography says the 1952 results were the basis of the Nobel share.", certainty: 0.7, cites: [{source: S1, locator: "Hodgkin and Huxley, 1952"}], how_known: "The autobiography."}
    - {value: "The sliding-filament theory of muscle contraction, proposed with H. E. Huxley", year: UNKNOWN, kind: theory, lasting: "The autobiography summary says he proposed the sliding-filament theory simultaneously with H. E. Huxley.", certainty: 0.7, cites: [{source: S1, locator: "sliding-filament theory"}], how_known: "The autobiography. The year is not on the pages used for the date."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physiology or Medicine, 1963, shared with Alan Hodgkin and John Eccles", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Nobel Prize"}], how_known: "The autobiography."}
  major_works:
    - {value: "The 1952 papers with Hodgkin", year: 1952, kind: "paper or paper series", certainty: 0.7, cites: [{source: S1, locator: "1952a,b,c,d"}], how_known: "The autobiography. The papers were not opened."}
  honours:
    - {value: "Nobel Prize in Physiology or Medicine", year: 1963, certainty: 0.7, cites: [{source: S1, locator: "1963"}], how_known: "The autobiography."}
    - {value: "President of the Royal Society", year: 1980, certainty: 0.7, cites: [{source: S1, locator: "1980"}], how_known: "The autobiography appointments list."}
  definition_fit: {value: "clearly meets", rationale: "The nerve papers and the sliding-filament theory are lasting original work.", certainty: 0.7, cites: [{source: S1, locator: "Nobel Prize"}], how_known: "The autobiography."}

childhood:
  family_religion: {value: "He says his grandfather coined agnostic, that his father followed that position, and that he has followed it too. That sentence is adult. The childhood household practice is not separately stated.", certainty: 0.7, cites: [{source: S1, locator: "so have I"}], how_known: "The autobiography."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "His father was Leonard Huxley, 1860-1933.", certainty: 0.7, cites: [{source: S1, locator: "Leonard"}], how_known: "The autobiography."}
  household_circumstances: {value: UNKNOWN, how_known: "The pages used for this draft do not describe the household beyond the family names."}
  schooling:
    - {value: "University College School, London, from 1925.", stage: "grammar or secondary school", years: "from 1925", certainty: 0.7, cites: [{source: S1, locator: "University College School"}], how_known: "The autobiography."}
    - {value: "Westminster School, London, from 1930.", stage: "grammar or secondary school", years: "from 1930", certainty: 0.7, cites: [{source: S1, locator: "Westminster School"}], how_known: "The autobiography."}
    - {value: "Trinity College, Cambridge, B.A. 1939.", stage: university, years: "to 1939", certainty: 0.7, cites: [{source: S1, locator: "B.A. (1939)"}], how_known: "The autobiography."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "London"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1952", certainty: 0.7, cites: [{source: S1, locator: "1952"}], how_known: "The dated lasting contribution used for the span. The sliding-filament year was not on the pages used."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The autobiography does not say how science stands to religion."}
  primary_system: {value: AGNOS, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "so have I"}], how_known: "The autobiography. He says there is no way of getting reliable knowledge of the existence or the nature of any deity, and that he has followed that position. One document, so not 1.0.", rationale: "Explicit suspension. He says the position is not atheism."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: AGNOS, reason: "His own sentence. Scored."}
    - {code: ATHE, reason: "Against: he says the position he follows is explicitly not atheism."}
    - {code: CHRIST, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "P38: explicit suspension with no stated disbelief stays BELOW_THRESHOLD. He says there is no way of getting reliable knowledge of the existence or the nature of any deity. He does not say that there is no deity. A 2012 memorial reprints the Economist line that he explained he was not atheist but agnostic. That is the same suspension.", note: "The agnostic sentence is the evidence.", cites: [{source: S1, locator: "so have I"}, {source: S3, locator: "not atheist but agnostic"}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "1952"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the 1952 nerve work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the 1952 equations are read as an exceptionless account of that axon, B is 4. The autobiography does not say that.", cites: [{source: S1, locator: "action potentials"}]}], rationale: "Leans LIO, from the work alone: the recorded action potentials are matched by the computed ones. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The nerve work is one physical system. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A stays below the bar, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "T.H. Huxley coined the word \"agnostic\" to describe his own position in relation to the existence of a deity. He was explicitly not an atheist, taking the view that there was no way of getting reliable knowledge of the existence or the nature of any deity. My father followed him in this respect and so have I."
      cites: [{source: S1, locator: "so have I"}]
      context: "The Society for Neuroscience autobiography, in the family section."
      axes: [A_locus]
      kind: "autobiography"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "Read in the autobiography PDF text. Explicit suspension. Not a denial."
  changes_over_life: []
  coder_notes: "Coder's call: AGNOS at 0.7. Coder's call: A stays below the bar under P38. Coder's call: B 3 at 0.5 from the 1952 papers. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated beyond the London birth."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The agnostic sentence is adult. A childhood heritage religion was not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1952", certainty: 0.7, cites: [{source: S1, locator: "1952"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 35, certainty: 0.7, cites: [{source: S1, locator: "1917"}, {source: S1, locator: "1952"}], how_known: "1952 minus 1917."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The agnostic sentence is a suspension, not a score of 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. The B score is inferred from the work.", certainty: 0.7, cites: [{source: S1, locator: "the autobiography"}], how_known: "The page read."}
  worldview_during_major_work: {value: "The autobiography states the agnostic position. The autobiography is later than 1952.", certainty: 0.7, cites: [{source: S1, locator: "so have I"}], how_known: "The autobiography."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work computes action potentials and matches them to recorded fibres.", certainty: 0.7, cites: [{source: S1, locator: "computations"}], how_known: "The autobiography. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1939"}], how_known: "The Cambridge degree is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "He suspends knowledge of a deity. He does not identify a God with the world, and he does not deny one.", certainty: 0.5, cites: [{source: S1, locator: "so have I"}], how_known: "The autobiography. Lane B only."}
  reading: "Lane B, as belief, not a finding. An agnostic suspension with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The nerve work is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "In the autobiography he says he has followed the agnostic position: no reliable knowledge of the existence or the nature of any deity."
    cites: [{source: S1, locator: "so have I"}]
  conformity_pressure:
    level: unknown
    evidence: "The autobiography does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The agnostic sentence is the affiliation. No second document was compared."

institutions:
  - {value: "Trinity College, Cambridge", role: "student, then fellow", kind: university, years: "from 1935", certainty: 0.7, cites: [{source: S1, locator: "Trinity College"}], how_known: "The autobiography."}
  - {value: "University College London", role: "Jodrell Professor of Physiology", kind: university, years: "1960-1969", certainty: 0.7, cites: [{source: S1, locator: "1960"}], how_known: "The autobiography."}
collaborators:
  - {value: "Alan Hodgkin, coauthor of the 1952 papers", relation: collaborator, roster_id: hodgkin-alan, certainty: 0.7, cites: [{source: S1, locator: "Hodgkin and Huxley"}], how_known: "The autobiography. The roster id is in person_ids.csv."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 460"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Society for Neuroscience autobiography."
    - "The death date rests on one 2012 memorial."
    - "The 1952 papers were not opened."
    - "The sliding-filament year was not on the pages used."
  open_questions:
    - "Whether a later sentence denies a deity. That could move A under P38."

sources:
  - id: S1
    type: primary
    kind: "book chapter"
    author: "Andrew F. Huxley"
    citation: "Huxley, Andrew F. Autobiography. The History of Neuroscience in Autobiography, volume 4. Society for Neuroscience. Born Hampstead, 22 November 1917. Agnostic sentence. 1952 papers. https://www.sfn.org/~/media/SfN/Documents/TheHistoryofNeuroscience/Volume%204/c8.ashx"
    url: "https://www.sfn.org/~/media/SfN/Documents/TheHistoryofNeuroscience/Volume%204/c8.ashx"
    accessed: 2026-12-26
    reliability_note: "His own autobiography. Used for the life, the agnostic sentence, and the work."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions, collaborators, religion_conformity]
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
    kind: "journal article"
    author: "Al Ameen Journal of Medical Sciences"
    year: 2012
    citation: "Al Ameen Journal of Medical Sciences. 'Sir Andrew Fielding Huxley (1917-2012).' 2012; 5(4): 337-338. Death 30 May 2012. The editorial reprints The Economist, 16 June 2012: he was 'not atheist but agnostic.' https://ajms.alameenmedical.org/ArticlePDFs/AJMS%20V5.N4.2012%20p%20337-338.pdf"
    url: "https://ajms.alameenmedical.org/ArticlePDFs/AJMS%20V5.N4.2012%20p%20337-338.pdf"
    accessed: 2026-12-31
    reliability_note: "A memorial editorial. The Economist page itself was paywalled in this pass. Used for the death date and for the reprinted agnostic line."
    source_quality: "other"
    used_for: [basics, worldview]
---

# Andrew Huxley

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Andrew F. Huxley was born on 22 November 1917 in Hampstead [S1]. With Alan Hodgkin he published the 1952 papers on the nerve action potential [S1]. In the autobiography he says he has followed the agnostic position, and that the position is not atheism [S1]. A stays below the bar. B is 3 at 0.5 from the 1952 papers. He would not plot. The chart image was not redrawn.

## Life and work

London, Cambridge, and the nerve papers [S1].

## Contribution and impact

The span used is 1952. The coarse band is 20c_late.

## Childhood and education

University College School, Westminster, and Trinity [S1].

## Adult working worldview

He states the agnostic position. A stays below the bar. B is 3 at 0.5 from the 1952 papers. He would not plot.

## Heritage (context only)

No separate heritage religion was stated.

## Timing

The age at the first lasting work is 35. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work computes action potentials [S1]. No circle was scored. Belief, not a finding.

## Open questions

A death date. Whether a later sentence denies a deity.

## Research log

- 2026-12-31: Read the 2012 memorial that reprints the Economist agnostic line. A stays below the bar. Death date filled from that memorial.
- 2026-12-26: Read the Society for Neuroscience autobiography. The 1952 papers were not opened.
