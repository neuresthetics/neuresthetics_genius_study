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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the 2014 Lindau interview. Read the 2011 Forward interview and the Themis interview in a Spanish web copy. In Forward he says God cannot be defined in human terms and is beyond us, and that each person has a God in the heart. In Themis he says he does not know about God or creation, and later that he has his God and the reader has theirs. The sentences still do not settle a locus. A stays below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel autobiographical note. A BELOW_THRESHOLD: the 2014 Lindau interview says God is in our hearts, and it also speaks of a God sitting somewhere as a sentence taught to a child. The two do not settle a locus. B 3 at 0.5 from the ubiquitin work (P35). Would not plot. Draft, not reviewed."}

identity:
  id: ciechanover-aaron
  display_name: "Aaron Ciechanover"
  roster:
    canonical_name: "Aaron Ciechanover"
    rank: 416
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: chemistry
    field_bucket: chemistry
  full_name: {value: "Aaron Ciechanover", certainty: 0.7, cites: [{source: S1, locator: "Aaron Ciechanover"}], how_known: "The Nobel autobiographical note. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases: []

basics:
  birth:
    date: {value: "1947-10", certainty: 0.7, cites: [{source: S1, locator: "October 1947"}], how_known: "The Nobel note. One source. The day is not given."}
    place: {value: "Haifa", modern_name: "Haifa, Israel", polity_then: "Mandatory Palestine", certainty: 0.7, cites: [{source: S1, locator: "Haifa"}], how_known: "The Nobel note. One source. He says Israel was recognized one month later."}
  death:
    date: {value: UNKNOWN, how_known: "Living. The Lindau interview is dated 2014, and the Nobel note does not record a death."}
    place: {value: UNKNOWN, how_known: "Living."}
  first_lasting_contribution_year: {value: 1978, certainty: 0.7, cites: [{source: S1, locator: "published in 1978"}], how_known: "The Nobel note. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1978"}], how_known: "1978 is in this bucket (P2)."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Israel"}], how_known: "Israel is Middle East and North Africa."}
  region_of_work: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Technion"}], how_known: "Haifa. Israel is Middle East and North Africa. The summers in Rose's laboratory are noted and do not move the main place of work."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "I"}], how_known: "The Nobel note is in his voice."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "BBRC"}], how_known: "The papers named are in English. Held at 0.5."}
  occupations: {value: ["biochemist", "physician"], certainty: 0.7, cites: [{source: S1, locator: "biochemistry"}], how_known: "The Nobel note."}

contribution:
  primary_domain: chemistry
  era_bucket: 20c_late
  fields: {value: ["ubiquitin", "protein degradation", "biochemistry"], certainty: 0.7, cites: [{source: S1, locator: "1978"}, {source: S1, locator: "1980"}], how_known: "From the 1978 paper to the 1980 papers. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The ubiquitin system of protein degradation, with Avram Hershko and Irwin Rose", year: 1978, kind: discovery, lasting: "The Nobel note calls the 1978 paper the first in the trail of the ubiquitin system, and it dates the tagging model to the 1980 papers.", certainty: 0.7, cites: [{source: S1, locator: "ubiquitin system"}], how_known: "The Nobel note. The papers were not opened."}
  evidence_of_impact:
    - {value: "Nobel Prize in Chemistry, 2004, shared with Avram Hershko and Irwin Rose", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page that carries the autobiographical note."}
  major_works:
    - {value: "The 1978 Biochemical and Biophysical Research Communications paper on the two fractions", year: 1978, kind: "paper or paper series", certainty: 0.7, cites: [{source: S1, locator: "1978"}], how_known: "The Nobel note."}
    - {value: "The 1980 PNAS papers on covalent tagging by APF-1", year: 1980, kind: "paper or paper series", certainty: 0.7, cites: [{source: S1, locator: "1980"}], how_known: "The Nobel note."}
  honours:
    - {value: "Nobel Prize in Chemistry", year: 2004, certainty: 0.7, cites: [{source: S2, locator: "Nobel Prize"}], how_known: "The Lindau page identifies him as the 2004 laureate. The Nobel note is the award autobiography."}
  definition_fit: {value: "clearly meets", rationale: "The ubiquitin system is lasting original work. The Nobel award marks the later recognition.", certainty: 0.7, cites: [{source: S1, locator: "ubiquitin system"}], how_known: "The Nobel note."}

childhood:
  family_religion: {value: "He says the education at home involved Judaism, that they obtained a liberal modern orthodox education, attended synagogue every Saturday and on holidays, and that his mother kept a kosher kitchen.", certainty: 0.7, cites: [{source: S1, locator: "liberal modern orthodox education"}], how_known: "The Nobel note. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: "Synagogue every Saturday and on holidays, and all Jewish feasts at home.", certainty: 0.7, cites: [{source: S1, locator: "synagogue every Saturday"}], how_known: "The Nobel note."}
  parents_and_household:
    - {value: "His father was a clerk in a law firm and later a lawyer. His mother was a housewife and English teacher.", certainty: 0.7, cites: [{source: S1, locator: "law firm"}], how_known: "The Nobel note."}
  household_circumstances: {value: "His mother died in 1958 and his father in 1964. An aunt then took him into her home in Haifa.", certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "The Nobel note."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "At 11 his brother bought him a microscope, and he looked at onion cells and tried osmosis.", certainty: 0.7, cites: [{source: S1, locator: "11 years old"}], how_known: "The Nobel note."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events:
    - {value: "Born one month before Israel was recognized by the United Nations.", certainty: 0.7, cites: [{source: S1, locator: "October 1947"}], how_known: "The Nobel note."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1978-1980", certainty: 0.7, cites: [{source: S1, locator: "1978"}, {source: S1, locator: "1980"}], how_known: "From the 1978 paper to the 1980 papers."}
  nominal_affiliations:
    - {value: "He says that to this day he takes regular lessons taught by a rabbinical scholar on Jewish law and modern medicine.", certainty: 0.7, cites: [{source: S1, locator: "rabbinical scholar"}], how_known: "The Nobel note. Study is not a locus score."}
  self_described_science_religion_relation: {value: "In the 2014 Lindau interview he says science is not a religion, and that science and religion are not mutually exclusive.", certainty: 0.7, cites: [{source: S2, locator: "science is not a religion"}], how_known: "The Lindau interview. One conversation."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Checked the Nobel note and the Lindau interview. The Nobel note records Jewish study. The interview says God is in our hearts, and it criticizes religious leadership. He does not confess a creed, and he does not deny God.", note: "JUDA is the lead from the study and the childhood, and it is not scored."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: JUDA, reason: "The Nobel note records Jewish study and practice. A creed was not confessed. Not scored."}
    - {code: ATHE, reason: "Not stated in the pages read. A video summary that he does not believe in a god was not opened and was not used."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "Re-read on 2026-12-31. Lindau says God is in our hearts, and it reports a God sitting somewhere as a sentence taught to a child. Forward says God cannot be defined in human terms and is beyond us, and that each person has a God in the heart. Themis says he does not know about God or creation, and later that he has his God and the reader has theirs. Heart, beyond, and not knowing do not settle where God is, and they do not deny God.", note: "The interviews are after the span. The locus still does not settle.", cites: [{source: S2, locator: "in our hearts"}, {source: S4, locator: "beyond us"}, {source: S5, locator: "no sé acerca de Dios"}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "1978"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the ubiquitin work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the tagging model is read as an exceptionless account of that degradation, B is 4. The Nobel note does not say that.", cites: [{source: S1, locator: "1980"}]}], rationale: "Leans LIO, from the work alone: proteins are marked and degraded by a stated pathway. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: BELOW_THRESHOLD, how_known: "The Lindau interview says science does not ask us to believe in it, and that religious leadership can enforce ignorance. That ranks inquiry against that leadership. It does not rank revelation against observation.", note: "The interview passage was the one checked."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The ubiquitin system is one cellular pathway. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A stays below the bar, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "God is above everything else: He is in our hearts."
      cites: [{source: S2, locator: "in our hearts"}]
      date: "2014-12-17"
      context: "Lindau interview with Stefano Sandrone, on science and religion."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "Read on the Lindau page. Used as one pole of the unsettled locus."
    - text: "if you take a child and you try to educate him to understand nature, but on the other hand he is told that he should forget about this because there is a God sitting on somewhere, then we are in a big danger."
      cites: [{source: S2, locator: "God sitting on somewhere"}]
      date: "2014-12-17"
      context: "The same Lindau answer."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "The sentence reports what a child is told. It is not scored as his own placement of God."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay below the bar. The heart sentence and the sitting-somewhere sentence do not settle a locus. Coder's call: B 3 at 0.5 from the ubiquitin work. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "He describes himself as an Israeli Jew.", certainty: 0.7, cites: [{source: S1, locator: "Israeli Jews"}], how_known: "The Nobel note. Context only."}
  religious_heritage_by_birth: {value: "Jewish, with a liberal modern orthodox childhood education.", certainty: 0.7, cites: [{source: S1, locator: "liberal modern orthodox"}], how_known: "The Nobel note. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: "The childhood education included synagogue, feasts, and a kosher kitchen.", certainty: 0.7, cites: [{source: S1, locator: "kosher kitchen"}], how_known: "The Nobel note. Context only."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1978-1980", certainty: 0.7, cites: [{source: S1, locator: "1978"}, {source: S1, locator: "1980"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 31, certainty: 0.7, cites: [{source: S1, locator: "1947"}, {source: S1, locator: "1978"}], how_known: "1978 minus 1947."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. The B score is inferred from the work, which is not an LIO-type view (P27).", certainty: 0.7, cites: [{source: S2, locator: "the interview"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The Nobel note records later Jewish study. The Lindau interview is from 2014, after the span.", certainty: 0.7, cites: [{source: S1, locator: "rabbinical scholar"}, {source: S2, locator: "2014"}], how_known: "The pages read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The lasting work describes a pathway of tagging and degradation.", certainty: 0.7, cites: [{source: S1, locator: "covalent tagging"}], how_known: "The Nobel note. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1976"}], how_known: "The graduate work is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "The heart sentence and the sitting-somewhere sentence do not identify God with the world, and they do not deny a God.", certainty: 0.5, cites: [{source: S2, locator: "in our hearts"}], how_known: "The Lindau interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. A ubiquitin pathway with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The pathway is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: jewish
    detail: "The Nobel note says he takes regular lessons with a rabbinical scholar on Jewish law and modern medicine."
    cites: [{source: S1, locator: "rabbinical scholar"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "Jewish study is recorded. The Lindau sentences were not compared as a contradiction of that study."

institutions:
  - {value: "Technion, Haifa", role: "graduate student, then faculty", kind: university, years: "from 1976", certainty: 0.7, cites: [{source: S1, locator: "Technion"}], how_known: "The Nobel note."}
collaborators:
  - {value: "Avram Hershko, graduate supervisor and co-discoverer", relation: collaborator, roster_id: hershko-avram, certainty: 0.7, cites: [{source: S1, locator: "Avram Hershko"}], how_known: "The Nobel note. The roster id is in person_ids.csv."}
  - {value: "Irwin Rose, host of the summer work and co-discoverer", relation: collaborator, roster_id: rose-irwin, certainty: 0.7, cites: [{source: S1, locator: "Irwin A. Rose"}], how_known: "The Nobel note. The roster id is in person_ids.csv."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 416"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Nobel autobiographical note."
    - "The birth day is not given."
    - "The ubiquitin papers were not opened."
    - "A Vega video summary that he does not believe in a god was not opened and was not used."
    - "A Technion page on a science-and-religion dialogue timed out and was not used."
  open_questions:
    - "A sentence of his that places God, or that denies God, without the mixed Lindau wording. That could score A."
    - "The Vega interview, opened, if it is his own words."

sources:
  - id: S1
    type: primary
    kind: "institutional page"
    author: "Aaron Ciechanover"
    citation: "Ciechanover, Aaron. Biographical. NobelPrize.org. Born Haifa, October 1947. Ubiquitin papers, 1978 and 1980. https://www.nobelprize.org/prizes/chemistry/2004/ciechanover/biographical/"
    url: "https://www.nobelprize.org/prizes/chemistry/2004/ciechanover/biographical/"
    accessed: 2026-12-26
    reliability_note: "His Nobel autobiographical note. Used for the life, the childhood religion, and the work."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, worldview, heritage, timing, institutions, collaborators, religion_conformity]
  - id: S2
    type: primary
    kind: "institutional page"
    author: "Stefano Sandrone"
    citation: "Sandrone, Stefano. 'Ageing, God and Lindau: An Interview with Aaron Ciechanover.' Lindau Nobel Laureate Meetings, 17 December 2014. https://www.lindau-nobel.org/ageing-god-and-lindau-an-interview-with-aaron-ciechanover/"
    url: "https://www.lindau-nobel.org/ageing-god-and-lindau-an-interview-with-aaron-ciechanover/"
    accessed: 2026-12-26
    reliability_note: "A published interview. Used for the God sentences. The locus stays below the bar because the sentences do not settle it."
    source_quality: "newspaper interview"
    used_for: [worldview, basics, contribution]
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
  - id: S4
    type: primary
    kind: other
    author: "Aaron Ciechanover (interviewed by Michael J. Solender)"
    citation: "Solender, Michael J. 'The Science of Education.' The Forward, 19 August 2011. 'God cannot be defined in any human terms, as whatever he is, he is beyond us.' https://forward.com/culture/141657/the-science-of-education/"
    url: "https://forward.com/culture/141657/the-science-of-education/"
    accessed: 2026-12-31
    reliability_note: "A published interview. Used for the beyond-us sentence. Not used to settle A."
    source_quality: "newspaper interview"
    used_for: [worldview]
  - id: S5
    type: primary
    kind: other
    author: "Aaron Ciechanover"
    citation: "Ciechanover, Aaron. Interview. Themis, Pontificia Universidad Católica del Perú. 'Yo no sé acerca de Dios o la creación.' https://revistas.pucp.edu.pe/index.php/themis/article/view/8864"
    url: "https://revistas.pucp.edu.pe/index.php/themis/article/view/8864"
    accessed: 2026-12-31
    reliability_note: "A Spanish interview text read in a web copy. The journal page later refused a second fetch. Used for the not-knowing sentence and the later 'my God' sentence. Not used to settle A."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Aaron Ciechanover

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Aaron Ciechanover was born in Haifa in October 1947 [S1]. With Avram Hershko and Irwin Rose he worked out the ubiquitin system of protein degradation [S1]. In a 2014 interview he said God is in our hearts, and he also spoke of a God sitting somewhere as a sentence taught to a child [S2]. A stays below the bar. B is 3 at 0.5 from the ubiquitin work. He would not plot. The chart image was not redrawn.

## Life and work

Haifa, the Technion, and the summers in Rose's laboratory [S1].

## Contribution and impact

The span used runs from the 1978 paper to the 1980 papers. The coarse band is 20c_late.

## Childhood and education

A liberal modern orthodox childhood, synagogue, and a kosher kitchen [S1].

## Adult working worldview

The Lindau sentences do not settle where God is. A stays below the bar. B is 3 at 0.5 from the ubiquitin work. He would not plot.

## Heritage (context only)

He describes a Jewish childhood education [S1]. Context only.

## Timing

The age at the first lasting work is 31. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work describes a tagging pathway [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that settles the locus. The Vega interview, opened.

## Research log

- 2026-12-31: Re-read Lindau. Read the Forward interview and the Themis interview. A stays below the bar.
- 2026-12-26: Read the Nobel autobiographical note and the Lindau interview. The Technion dialogue page timed out. The Vega video was not opened.
