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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the 2017 ACI Stampa interview. He says he is a person without religion, that he would not know how to define himself, and that people are born with genes that foresee God. He says he lacks that feeling. The locus still does not settle. A stays below the bar. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel autobiographical note and the Society for Neuroscience autobiography. A BELOW_THRESHOLD: a 2017 Italian interview says he is a person without religion, and it also says people are born with genes that foresee God. The two do not settle a locus. B 3 at 0.5 from the dopamine work (P35). Would not plot. Draft, not reviewed."}

identity:
  id: carlsson-arvid
  display_name: "Arvid Carlsson"
  roster:
    canonical_name: "Arvid Carlsson"
    rank: 489
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: neuroscience
    field_bucket: psychology / neuroscience
  full_name: {value: "Arvid Carlsson", certainty: 0.7, cites: [{source: S1, locator: "Arvid Carlsson"}], how_known: "The Nobel autobiographical note. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English and Italian."}
  aliases: []

basics:
  birth:
    date: {value: "1923-01-25", certainty: 0.7, cites: [{source: S2, locator: "January 25, 1923"}], how_known: "The Society for Neuroscience autobiography. One source."}
    place: {value: "Uppsala, Sweden", modern_name: "Uppsala, Sweden", polity_then: "Sweden", certainty: 0.7, cites: [{source: S2, locator: "Uppsala"}], how_known: "The Society for Neuroscience autobiography. One source. The Nobel note says the family moved from Uppsala to Lund in 1926."}
  death:
    date: {value: "2018-06-29", certainty: 0.7, cites: [{source: S1, locator: "29 June 2018"}], how_known: "The Nobel page note. One source."}
    place: {value: UNKNOWN, how_known: "The page does not name the place of death."}
  first_lasting_contribution_year: {value: 1958, certainty: 0.7, cites: [{source: S2, locator: "Carlsson et al., 1958"}], how_known: "The Society for Neuroscience autobiography. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1958"}], how_known: "1958 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S2, locator: "Sweden"}], how_known: "Sweden is Northern Europe."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S2, locator: "Gothenburg"}], how_known: "Gothenburg. Sweden is Northern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "I"}], how_known: "The Nobel note is in his voice."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S2, locator: "Science"}], how_known: "The papers named are in English. Held at 0.5."}
  occupations: {value: ["pharmacologist", "physician"], certainty: 0.7, cites: [{source: S1, locator: "pharmacology"}], how_known: "The Nobel note."}

contribution:
  primary_domain: biology
  era_bucket: 20c_late
  fields: {value: ["dopamine", "neurotransmitters", "psychopharmacology"], certainty: 0.7, cites: [{source: S2, locator: "1958"}], how_known: "The 1958 dopamine papers. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Evidence that dopamine is a central neurotransmitter, not only a precursor", year: 1958, kind: discovery, lasting: "The Society for Neuroscience autobiography says the 1958 Science paper proposed that dopamine is an endogenous agonist in its own right.", certainty: 0.7, cites: [{source: S2, locator: "1958"}], how_known: "The autobiography. The paper was not opened."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physiology or Medicine, 2000", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page."}
  major_works:
    - {value: "The 1958 Science paper on dopamine in brain", year: 1958, kind: "paper or paper series", certainty: 0.7, cites: [{source: S2, locator: "Science 1958"}], how_known: "The autobiography bibliography."}
  honours:
    - {value: "Nobel Prize in Physiology or Medicine", year: 2000, certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page."}
  definition_fit: {value: "clearly meets", rationale: "The dopamine work is lasting original work. The Nobel award marks the later recognition.", certainty: 0.7, cites: [{source: S2, locator: "dopamine"}], how_known: "The autobiography."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Nobel note describes an academic family and does not name a household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "His father became professor of history at Lund in 1926. His mother had a master-of-arts examination.", certainty: 0.7, cites: [{source: S1, locator: "professor of history"}], how_known: "The Nobel note."}
  household_circumstances: {value: "An academic middle-class family. Four children.", certainty: 0.7, cites: [{source: S1, locator: "academic middle-class"}], how_known: "The Nobel note."}
  schooling:
    - {value: "University of Lund, medical studies from 1941. M.D. and Ph.D. 1951.", stage: university, years: "1941-1951", certainty: 0.7, cites: [{source: S1, locator: "1941"}, {source: S2, locator: "1951"}], how_known: "The Nobel note and the autobiography."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [Swedish], certainty: 0.5, cites: [{source: S2, locator: "Sweden"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1958", certainty: 0.7, cites: [{source: S2, locator: "1958"}], how_known: "The dated dopamine paper used for the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the 2017 interview he says he keeps an open mind, and that he can understand why many people have a religion.", certainty: 0.7, cites: [{source: S3, locator: "mente aperta"}], how_known: "The ACI interview. One conversation."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Checked the Nobel note, the autobiography, and the 2017 ACI interview. He says he is a person without religion, and he also says people are born with genes that foresee God. He does not deny God, and he does not confess a creed.", note: "The interview is after the 1958 span."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Against: without religion is not a denial of God in the interview read."}
    - {code: AGNOS, reason: "He says he does not know how to define himself. That is close, and it is not scored as a code."}
    - {code: CHRIST, reason: "He says Christianity has the best relation to science among the three monotheisms. That is not a confession."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The 2017 interview says he is a person without religion. The same answer says people are born with genes that foresee God, and that a relation with God is the natural way of living. He says he lacks that feeling. The locus does not settle.", note: "The interview is after the span, so a score would in any case be capped at 0.5 (P20)."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S2, locator: "1958"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the dopamine work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the dopamine finding is read as an exceptionless account of that transmitter, B is 4. The autobiography does not say that.", cites: [{source: S2, locator: "dopamine"}]}], rationale: "Leans LIO, from the work alone: dopamine is treated as a transmitter in its own right. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The dopamine work is one transmitter system. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A stays below the bar, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "Io sono una persona che non ha religione, ma ho la mente aperta, non saprei come definirmi."
      cites: [{source: S3, locator: "non ha religione"}]
      date: "2017-01-07"
      context: "ACI Stampa interview in Gothenburg, on science and faith."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "Read on the ACI page, in Italian. Without religion. Not a denial of God."
    - text: "Siamo nati con dei geni che prevedono Dio."
      cites: [{source: S3, locator: "geni che prevedono Dio"}]
      date: "2017-01-07"
      context: "The same interview answer."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "The sentence describes other people's religion as natural. It is not scored as his own locus."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay below the bar. Without religion, and the gene sentence, do not settle a locus. Coder's call: B 3 at 0.5 from the dopamine work. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated beyond the Swedish birth."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1958", certainty: 0.7, cites: [{source: S2, locator: "1958"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 35, certainty: 0.7, cites: [{source: S2, locator: "1923"}, {source: S2, locator: "1958"}], how_known: "1958 minus 1923."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. The B score is inferred from the work.", certainty: 0.7, cites: [{source: S3, locator: "the interview"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The religion sentences are from 2017, after the span.", certainty: 0.7, cites: [{source: S3, locator: "2017"}], how_known: "The ACI interview."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The lasting work identifies a transmitter and a depletion that L-dopa can restore.", certainty: 0.7, cites: [{source: S2, locator: "L-dopa"}], how_known: "The autobiography. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1941"}], how_known: "The medical studies are adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "The interview sentences do not identify a God with the world, and they do not deny one.", certainty: 0.5, cites: [{source: S3, locator: "non ha religione"}], how_known: "The ACI interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. A dopamine finding with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The dopamine work is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "In the 2017 interview he says he is a person who has no religion."
    cites: [{source: S3, locator: "non ha religione"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The no-religion sentence is the affiliation. No second document was compared."

institutions:
  - {value: "University of Lund", role: "medical student, then researcher", kind: university, years: "from 1941", certainty: 0.7, cites: [{source: S1, locator: "University of Lund"}], how_known: "The Nobel note."}
  - {value: "University of Gothenburg", role: "faculty, from 1951", kind: university, years: "from 1951", certainty: 0.7, cites: [{source: S2, locator: "Gothenburg"}], how_known: "The autobiography."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 489"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Nobel note and the Society for Neuroscience autobiography."
    - "The religion sentences were read in the Italian interview."
    - "The 1958 paper was not opened."
  open_questions:
    - "A sentence that settles the locus. The Italian interview leaves it mixed."

sources:
  - id: S1
    type: primary
    kind: "institutional page"
    author: "Arvid Carlsson"
    citation: "Carlsson, Arvid. Biographical. NobelPrize.org. Family moved to Lund in 1926. Died 29 June 2018. https://www.nobelprize.org/prizes/medicine/2000/carlsson/biographical/"
    url: "https://www.nobelprize.org/prizes/medicine/2000/carlsson/biographical/"
    accessed: 2026-12-26
    reliability_note: "His Nobel autobiographical note, with a later death line. Used for the life."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
  - id: S2
    type: primary
    kind: "book chapter"
    author: "Arvid Carlsson"
    citation: "Carlsson, Arvid. Autobiography. The History of Neuroscience in Autobiography, volume 2. Society for Neuroscience. Born Uppsala, 25 January 1923. Dopamine papers, 1957 and 1958. https://www.sfn.org/-/media/SfN/Documents/TheHistoryofNeuroscience/Volume-2/c2.pdf"
    url: "https://www.sfn.org/-/media/SfN/Documents/TheHistoryofNeuroscience/Volume-2/c2.pdf"
    accessed: 2026-12-26
    reliability_note: "His own autobiography. Used for the birth, the work, and the 1958 date."
    source_quality: "primary / own words"
    used_for: [basics, contribution, childhood, timing, institutions]
  - id: S3
    type: primary
    kind: "institutional page"
    author: "Angela Ambrogetti"
    citation: "Ambrogetti, Angela. 'A colloquio con il premio Nobel Arvid Carlsson.' ACI Stampa, 7 January 2017. https://www.acistampa.com/story/5096/-5096"
    url: "https://www.acistampa.com/story/5096/-5096"
    accessed: 2026-12-26
    reliability_note: "A published interview in Italian. Used for the religion sentences. The locus stays below the bar."
    source_quality: "newspaper interview"
    used_for: [worldview, religion_conformity]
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

# Arvid Carlsson

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Arvid Carlsson was born on 25 January 1923 in Uppsala and died on 29 June 2018 [S2] [S1]. In 1958 he and his colleagues proposed that dopamine is a transmitter in its own right [S2]. In a 2017 interview he said he is a person without religion, and he also said people are born with genes that foresee God [S3]. A stays below the bar. B is 3 at 0.5 from the dopamine work. He would not plot. The chart image was not redrawn.

## Life and work

Uppsala, Lund, and Gothenburg [S1] [S2].

## Contribution and impact

The span used is 1958. The coarse band is 20c_late.

## Childhood and education

An academic family, and medical studies at Lund [S1]. The household religion was not stated.

## Adult working worldview

The 2017 sentences do not settle where God is. A stays below the bar. B is 3 at 0.5 from the dopamine work. He would not plot.

## Heritage (context only)

No heritage line was taken from the pages used.

## Timing

The age at the first lasting work is 35. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work identifies a transmitter [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that settles the locus.

## Research log

- 2026-12-31: Re-read the ACI Stampa interview. A stays below the bar.
- 2026-12-26: Read the Nobel note, the Society for Neuroscience autobiography, and the 2017 ACI interview. The 1958 paper was not opened.
