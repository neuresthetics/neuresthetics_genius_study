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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Harvard Science Review interview of winter 1990, reprinted by the Max Planck Institute. He talks about truth, experiment, and whether theories get closer to the truth. The interview has no sentence on God. A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica Kids and the Encyclopedia.com entry. A UNKNOWN: the pages read do not have a sentence of his on God. B UNKNOWN: the lasting work is history and philosophy of science, not a theory of a physical system, and no sentence on events was read. Would not plot. Draft, not reviewed."}

identity:
  id: kuhn-thomas
  display_name: "Thomas Kuhn"
  roster:
    canonical_name: "Thomas Kuhn"
    rank: 398
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: philosophy of science
    field_bucket: philosophy
  full_name: {value: "Thomas Samuel Kuhn", certainty: 1.0, cites: [{source: S1, locator: "Thomas Samuel Kuhn"}, {source: S2, locator: "Thomas Samuel Kuhn"}], how_known: "Britannica Kids and the Stanford Encyclopedia."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Thomas S. Kuhn", kind: "other"}

basics:
  birth:
    date: {value: "1922-07-18", certainty: 1.0, cites: [{source: S1, locator: "July 18, 1922"}, {source: S3, locator: "18 July 1922"}], how_known: "Britannica Kids and Encyclopedia.com."}
    place: {value: "Cincinnati, Ohio", modern_name: "Cincinnati, Ohio, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "Cincinnati"}, {source: S3, locator: "Cincinnati"}], how_known: "Both sources."}
  death:
    date: {value: "1996-06-17", certainty: 1.0, cites: [{source: S1, locator: "June 17, 1996"}, {source: S3, locator: "17 June 1996"}], how_known: "Both sources."}
    place: {value: "Cambridge, Massachusetts", modern_name: "Cambridge, Massachusetts, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "Cambridge"}, {source: S3, locator: "Cambridge"}], how_known: "Both sources."}
  first_lasting_contribution_year: {value: 1957, certainty: 0.7, cites: [{source: S1, locator: "1957"}, {source: S3, locator: "1957"}], how_known: "The Copernican Revolution is 1957 on both pages."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "1957 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "U.S."}, {source: S3, locator: "Ohio"}], how_known: "The United States is North America in the region list."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "MIT"}], how_known: "Harvard, Berkeley, Princeton, and MIT. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Britannica Kids. One source."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the books"}], how_known: "The books named are English."}
  occupations: {value: ["historian of science", "philosopher", "professor"], certainty: 0.7, cites: [{source: S1, locator: "historian of science"}], how_known: "Britannica Kids."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_late
  fields: {value: ["history of science", "philosophy of science"], certainty: 0.7, cites: [{source: S1, locator: "1957"}, {source: S1, locator: "1978"}], how_known: "From The Copernican Revolution in 1957 to Black-Body Theory in 1978. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The Copernican Revolution", year: 1957, kind: work, lasting: "Britannica names it as his first book, on the heliocentric theory.", certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "Britannica Kids. The book was not opened. He is not a scientist under P30: the lasting work listed is history and philosophy of science, not a theory of a physical system."}
    - {value: "The Structure of Scientific Revolutions", year: 1962, kind: work, lasting: "Britannica calls it one of the most influential works of history and philosophy written in the twentieth century.", certainty: 0.7, cites: [{source: S1, locator: "1962"}], how_known: "Britannica Kids. Not opened for a God sentence."}
  evidence_of_impact:
    - {value: "Britannica says the book revolutionized the history and philosophy of science.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "revolutionized"}], how_known: "Britannica Kids."}
  major_works:
    - {value: "The Copernican Revolution", year: 1957, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "Britannica Kids. Not opened."}
    - {value: "The Structure of Scientific Revolutions", year: 1962, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1962"}], how_known: "Britannica Kids. Not opened."}
    - {value: "The Essential Tension", year: 1977, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1977"}], how_known: "Britannica Kids. Not opened."}
    - {value: "Black-Body Theory and the Quantum Discontinuity", year: 1978, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1978"}], how_known: "Britannica Kids. Not opened."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Structure of Scientific Revolutions is lasting original work in the history and philosophy of science.", certainty: 0.7, cites: [{source: S1, locator: "1962"}], how_known: "Britannica Kids."}

childhood:
  family_religion: {value: "Jewish, nonpracticing, on the Encyclopedia.com account", certainty: 0.7, cites: [{source: S3, locator: "nonpracticing Jews"}], how_known: "Encyclopedia.com says both parents were nonpracticing Jews. Childhood, not the adult code."}
  family_religious_practice: {value: UNKNOWN, how_known: "Nonpracticing is stated. A household practice is not described."}
  parents_and_household:
    - {value: "Father, Samuel L. Kuhn, an engineer. Mother, named as Annette Stroock Kuhn on one Encyclopedia.com page and Minette Stroock Kuhn on another.", name: "Samuel L. Kuhn", role: father, certainty: 0.5, cites: [{source: S3, locator: "Samuel L. Kuhn"}], how_known: "Encyclopedia.com. The mother's given name differs between two sketches on that site, so the household line is 0.5."}
  household_circumstances: {value: "The family moved to New York City when he was an infant, on one Encyclopedia.com sketch. The home is described as politically liberal.", certainty: 0.5, cites: [{source: S3, locator: "New York City"}], how_known: "Encyclopedia.com. One sketch."}
  schooling:
    - {value: "Hessian Hills School, Croton-on-Hudson.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S3, locator: "Hessian Hills"}], how_known: "Encyclopedia.com."}
    - {value: "Harvard University, bachelor's 1943, master's 1946, Ph.D. in physics 1949.", stage: university, years: "1940-1949", certainty: 0.7, cites: [{source: S1, locator: "1943"}, {source: S3, locator: "1949"}], how_known: "Britannica Kids and Encyclopedia.com."}
  early_mathematics: {value: UNKNOWN, how_known: "The physics degrees are named. The childhood level was not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Cincinnati"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1957-1978", certainty: 0.7, cites: [{source: S1, locator: "1957"}, {source: S1, locator: "1978"}], how_known: "From The Copernican Revolution to Black-Body Theory. He died in 1996. A later unfinished book was not used to extend the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages read do not have a sentence of his on how science stands to religion. Structure compares a paradigm shift to a conversion. That comparison was not read in the book in this pass."}
  primary_system: {value: UNKNOWN, how_known: "Checked Britannica Kids, Encyclopedia.com, the Stanford Encyclopedia lead, and the Internet Encyclopedia lead. None has a sentence of his on God. A magazine line that he was an atheist is the writer's word, not his, and it was not used."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "A magazine says he was an atheist. That is not his sentence. Not scored."}
    - {code: AGNOS, reason: "A popular biography says he was an agnostic by choice. That page was not used as his words. Not scored."}
    - {code: JUDA, reason: "Against: the parents' nonpractice is heritage. No adult confession was read."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the life pages named above. None has him place God or deny God. The 1990 Harvard Science Review interview, read 2026-12-31, discusses truth and experiment and has no sentence on God.", cites: [{source: S5, locator: "truth"}]}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist under P30: the lasting contributions listed are history and philosophy of science. The Structure of Scientific Revolutions was not opened for a sentence on whether events have exceptions."}
    C_ledger: {value: UNKNOWN, how_known: "No ledger was read."}
    D_authority: {value: UNKNOWN, how_known: "No ranking of revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Scored on the world's order (P7). Nothing read."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A, B, and the code stay UNKNOWN. A writer's label is not his sentence. He is not a scientist under P30. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated beyond the family."}
  religious_heritage_by_birth: {value: "Jewish, nonpracticing parents, on the Encyclopedia.com account.", certainty: 0.7, cites: [{source: S3, locator: "nonpracticing Jews"}], how_known: "Encyclopedia.com. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1957-1978", certainty: 0.7, cites: [{source: S1, locator: "1957"}, {source: S1, locator: "1978"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 35, certainty: 1.0, cites: [{source: S1, locator: "1922"}, {source: S1, locator: "1957"}], how_known: "1957 minus 1922, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No axis is scored.", certainty: 0.7, cites: [{source: S1, locator: "1962"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The books were not opened for a sentence on God.", certainty: 0.5, cites: [{source: S1, locator: "1962"}], how_known: "The books not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history and philosophy of science, not a formal system of definition and consequence about nature.", certainty: 0.7, cites: [{source: S1, locator: "historian"}], how_known: "Britannica Kids. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "physics"}], how_known: "The physics degrees are adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "1962"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian of science whose axes are unscored is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The physics training is not a scored B. The lasting work listed is not a theory of a physical system."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The life pages read do not state an adult affiliation. The parents' nonpractice is childhood heritage."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his working years."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Harvard University", role: "student, then assistant professor, 1952-56", kind: university, years: "1940-1956", certainty: 0.7, cites: [{source: S1, locator: "Harvard"}], how_known: "Britannica Kids."}
  - {value: "University of California, Berkeley", role: "taught, 1956-64", kind: university, years: "1956-1964", certainty: 0.7, cites: [{source: S1, locator: "Berkeley"}], how_known: "Britannica Kids."}
  - {value: "Princeton University", role: "taught, 1964-79", kind: university, years: "1964-1979", certainty: 0.7, cites: [{source: S1, locator: "Princeton"}], how_known: "Britannica Kids."}
  - {value: "Massachusetts Institute of Technology", role: "taught, 1979-91", kind: university, years: "1979-1991", certainty: 0.7, cites: [{source: S1, locator: "1979"}], how_known: "Britannica Kids."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 398"}], how_known: "The study roster."}
  controversies:
    - {value: "The mother's given name. One Encyclopedia.com sketch says Annette Stroock Kuhn. Another says Minette Stroock Kuhn.", certainty: 0.5, cites: [{source: S3, locator: "Stroock"}], how_known: "Named on the household line."}
  data_quality_flags:
    - "The Structure of Scientific Revolutions was not opened."
    - "A magazine's atheist label and a popular biography's agnostic label were not used. They are not his sentences."
    - "The mother's given name differs between two sketches."
  open_questions:
    - "Open Structure, and a letter or interview in his own words, for a sentence on God."
    - "The mother's given name, if a page used here settles it."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Britannica Kids, Scholars. 'Thomas S. Kuhn.' Born 18 July 1922, Cincinnati. Died 17 June 1996, Cambridge. The Copernican Revolution, 1957. The Structure of Scientific Revolutions, 1962. https://kids.britannica.com/scholars/article/Thomas-S-Kuhn/2756"
    url: "https://kids.britannica.com/scholars/article/Thomas-S-Kuhn/2756"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. Used for the life, the degrees, and the books."
    source_quality: "reference entry"
    used_for: [identity, basics, childhood, contribution, timing, institutions]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Stanford Encyclopedia of Philosophy"
    citation: "Stanford Encyclopedia of Philosophy. 'Thomas Kuhn.' Thomas Samuel Kuhn (1922-1996). https://plato.stanford.edu/entries/thomas-kuhn/"
    url: "https://plato.stanford.edu/entries/thomas-kuhn/"
    accessed: 2026-12-26
    reliability_note: "A signed encyclopedia entry. Used for the full name. The lead does not state a religion."
    source_quality: "reference entry"
    used_for: [identity]
  - id: S3
    type: secondary
    kind: encyclopedia
    author: "Encyclopedia.com"
    citation: "Encyclopedia.com. 'Kuhn, Thomas Samuel.' Born Cincinnati, 18 July 1922. Died Cambridge, 17 June 1996. Both parents nonpracticing Jews. https://www.encyclopedia.com/people/history/historians-us-biographies/thomas-samuel-kuhn"
    url: "https://www.encyclopedia.com/people/history/historians-us-biographies/thomas-samuel-kuhn"
    accessed: 2026-12-26
    reliability_note: "A reference entry that gathers more than one sketch. Used for the dates, the parents, and the school. The mother's given name differs between sketches."
    source_quality: "reference entry"
    used_for: [basics, childhood, heritage]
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
  - id: S5
    type: primary
    kind: other
    author: "Thomas S. Kuhn"
    year: 1990
    citation: "Kuhn, Thomas S. Interview with Skúli Sigurdsson. 'The Nature of Scientific Knowledge.' Harvard Science Review, winter 1990. Reprint: https://mprl-series.mpg.de/media/proceedings/8/3/Proc8chap1.pdf"
    url: "https://mprl-series.mpg.de/media/proceedings/8/3/Proc8chap1.pdf"
    accessed: 2026-12-31
    reliability_note: "A reprint of his interview. Searched for a sentence on God. None found. Not used to score an axis."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Thomas Kuhn

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Thomas Samuel Kuhn was born in Cincinnati on 18 July 1922 and died in Cambridge on 17 June 1996 [S1] [S3]. The Structure of Scientific Revolutions is 1962 [S1]. The pages read do not have a sentence of his on God. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Harvard, Berkeley, Princeton, and MIT [S1].

## Contribution and impact

The span used is 1957 to 1978. The coarse band is 20c_late.

## Childhood and education

The parents were nonpracticing Jews, on the Encyclopedia.com account [S3]. That does not set the adult code.

## Adult working worldview

No sentence of his on God was read. A writer's atheist label was not used. He would not plot.

## Heritage (context only)

The parents' nonpractice is context only [S3].

## Timing

He was 35 in 1957. No axis is scored.

## Lane B notes (labeled belief model)

The work is history and philosophy of science [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. The mother's given name.

## Research log

- 2026-12-26: Read Britannica Kids, the Stanford Encyclopedia lead, and Encyclopedia.com. Structure was not opened. A magazine line that he was an atheist was not used.
- 2026-12-31: Read the 1990 Harvard Science Review interview. No sentence on God. A stays UNKNOWN.
