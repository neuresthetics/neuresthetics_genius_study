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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Herald-Times profile reprinted by The Swedish Wire. She says neither parent was particularly religious, that she attended a Protestant church as a child, and that she spent weekends in a kosher home. Those sentences are childhood and family. They do not place or deny God. A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica Kids and the Nobel autobiographical note. A UNKNOWN: neither page gives a sentence of hers on God. B UNKNOWN: the lasting work is institutional analysis, and no statement on physical events was read. Would not plot. Draft, not reviewed."}

identity:
  id: ostrom-elinor
  display_name: "Elinor Ostrom"
  roster:
    canonical_name: "Elinor Ostrom"
    rank: 281
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: economics
    field_bucket: social science
  full_name: {value: "Elinor Claire Awan", certainty: 0.7, cites: [{source: S1, locator: "Elinor Claire Awan"}], how_known: "Britannica Kids. One source. The Nobel facts page, seen in search, printed Clair, and was not used as a second source here."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Elinor Claire Awan", kind: "birth name", cites: [{source: S1, locator: "Elinor Claire Awan"}]}

basics:
  birth:
    date: {value: "1933-08-07", certainty: 1.0, cites: [{source: S1, locator: "August 7, 1933"}, {source: S2, locator: "August 7, 1933"}], how_known: "Britannica Kids and her Nobel autobiographical note."}
    place: {value: "Los Angeles, California", modern_name: "Los Angeles, California, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "Los Angeles"}, {source: S2, locator: "Los Angeles"}], how_known: "Both sources."}
  death:
    date: {value: "2012-06-12", certainty: 0.7, cites: [{source: S1, locator: "June 12, 2012"}], how_known: "Britannica Kids. The Nobel page used here says she died on 12 June 2012 and does not repeat the year in the same line as a second independent life source for the day. The year and day agree. Held at 0.7 because the Nobel line used is the site's death note, and the Britannica page is the life article."}
    place: {value: "Bloomington, Indiana", modern_name: "Bloomington, Indiana, United States", certainty: 0.7, cites: [{source: S1, locator: "Bloomington, Indiana"}], how_known: "Britannica Kids. One source."}
  first_lasting_contribution_year: {value: 1990, certainty: 0.7, cites: [{source: S1, locator: "1990"}], how_known: "Britannica Kids dates Governing the Commons to 1990. The Nobel note describes earlier police research and the 1965 dissertation, and it does not date a lasting book before 1990 on the page read."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1990"}], how_known: "1990 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "California"}, {source: S2, locator: "California"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Indiana University"}], how_known: "Bloomington. The United States is North America."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S1, locator: "first woman"}], how_known: "Britannica Kids says she was the first woman to win the economics prize."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S2, locator: "the note"}], how_known: "The Nobel note and the books named are English."}
  occupations: {value: ["political scientist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "political scientist"}], how_known: "Britannica Kids."}

contribution:
  primary_domain: economics
  era_bucket: 20c_late
  fields: {value: ["common-pool resources", "institutional analysis", "economic governance"], certainty: 0.7, cites: [{source: S1, locator: "1990"}, {source: S1, locator: "2007"}], how_known: "From Governing the Commons in 1990 to Understanding Knowledge as a Commons in 2007. The years 1990-1999 are ten, and 2000-2007 are eight, so the coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Governing the Commons: The Evolution of Institutions for Collective Action", year: 1990, kind: work, lasting: "Britannica Kids says the book is her best-known work on how communities manage shared resources. The Nobel prize motivation is the analysis of economic governance, especially the commons.", certainty: 0.7, cites: [{source: S1, locator: "1990"}], how_known: "Britannica Kids. The book was not opened. Coder's call: she is not a scientist under P30. The lasting contribution listed is an analysis of institutions, not a theory or result about a physical or natural system."}
  evidence_of_impact:
    - {value: "Nobel Prize in Economic Sciences, 2009, for analysis of economic governance, especially the commons.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "2009"}], how_known: "Britannica Kids."}
  major_works:
    - {value: "Governing the Commons", year: 1990, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1990"}], how_known: "Britannica Kids. Not opened."}
    - {value: "Understanding Institutional Diversity", year: 2005, kind: book, certainty: 0.7, cites: [{source: S1, locator: "2005"}], how_known: "Britannica Kids. Not opened."}
  honours:
    - {value: "Nobel Prize in Economic Sciences", year: 2009, certainty: 0.7, cites: [{source: S1, locator: "2009"}], how_known: "Britannica Kids."}
  definition_fit: {value: "clearly meets", rationale: "Governing the Commons is lasting original work. The Nobel citation marks the standing.", certainty: 0.7, cites: [{source: S1, locator: "2009"}], how_known: "Britannica Kids."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Nobel note and the Britannica article do not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated on the pages used."}
  parents_and_household: []
  household_circumstances: {value: "She grew up in Los Angeles during the Depression. The house had a backyard garden. She attended Beverly Hills High School.", certainty: 0.7, cites: [{source: S2, locator: "Great Depression"}], how_known: "The Nobel autobiographical note."}
  schooling:
    - {value: "Beverly Hills High School. She joined the debate team in her junior year.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S2, locator: "Beverly Hills High School"}], how_known: "The Nobel note."}
    - {value: "University of California, Los Angeles: bachelor's 1954, master's 1962, Ph.D. in political science 1965.", stage: university, years: "to 1965", certainty: 0.7, cites: [{source: S1, locator: "1965"}], how_known: "Britannica Kids."}
  early_mathematics: {value: "other", note: "The Nobel note says she had not taken mathematics as an undergraduate, and that she had been advised as a girl against courses beyond algebra and geometry in high school.", certainty: 0.7, cites: [{source: S2, locator: "algebra and geometry"}], how_known: "The Nobel note."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S2, locator: "Los Angeles"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1990-2007", certainty: 0.7, cites: [{source: S1, locator: "1990"}, {source: S1, locator: "2007"}], how_known: "From Governing the Commons to Understanding Knowledge as a Commons, the latest book Britannica dates. She died in 2012."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages read do not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica Kids article and the Nobel autobiographical note. Neither gives a sentence of hers on God or a religious affiliation."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Not stated on the pages used."}
    - {code: CHRIST, reason: "Not stated on the pages used."}
    - {code: JUDA, reason: "Not stated on the pages used. A family story seen in search was not used, because those pages were not the life sources."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Britannica Kids article and the Nobel autobiographical note. Neither says where God is, or that there is no God. The 2009 Herald-Times profile says she attended a Protestant church as a child. That is childhood (P29), and it does not place God.", cites: [{source: S4, locator: "Protestant church"}]}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). Coder's call: she is not a scientist under P30, because the listed lasting contribution is an analysis of institutions for collective action. Governing the Commons was not opened for a sentence on whether physical events have exceptions. No such sentence was on the pages used."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "She would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A, B, and the code stay unknown. The commons work was not treated as working science under P30. She would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated on the pages used."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated on the pages used."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1990-2007", certainty: 0.7, cites: [{source: S1, locator: "1990"}, {source: S1, locator: "2007"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 57, certainty: 0.7, cites: [{source: S1, locator: "1933"}, {source: S1, locator: "1990"}], how_known: "1990 minus 1933, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "the article"}, {source: S2, locator: "the note"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "No sentence of hers on God was read for the span.", certainty: 0.7, cites: [{source: S2, locator: "the note"}], how_known: "The Nobel note."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is institutional analysis. No geometric form was scored.", certainty: 0.7, cites: [{source: S1, locator: "Governing the Commons"}], how_known: "Britannica Kids. Lane B only."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was scored. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of hers was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S2, locator: "the note"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. Both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Nobel note is Lane A for the life. It does not score a worldview."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Britannica article and the Nobel autobiographical note do not state an adult religious affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "University of California, Los Angeles", role: "student, Ph.D. 1965", kind: university, years: "to 1965", certainty: 0.7, cites: [{source: S1, locator: "1965"}], how_known: "Britannica Kids."}
  - {value: "Indiana University, Bloomington", role: "faculty from 1965, later department chair and professor", kind: university, years: "1965-2012", certainty: 0.7, cites: [{source: S1, locator: "Indiana University"}], how_known: "Britannica Kids."}
collaborators:
  - {value: "Vincent Ostrom, husband and cofounder of the Workshop", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Vincent Ostrom"}], how_known: "Britannica Kids. No roster id."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 281"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth date is on two pages. Other life facts rest mainly on Britannica Kids."
    - "Governing the Commons was not opened."
    - "Search pages on a mixed religious childhood were not used. They were not the life sources, and no sentence of hers was opened there."
  open_questions:
    - "A sentence of hers on God. That could score A."
    - "Open Governing the Commons for a sentence on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Jeannette L. Nolen"
    citation: "Nolen, Jeannette L. 'Elinor Ostrom.' Britannica Kids, Scholars. Born 7 August 1933, Los Angeles. Died 12 June 2012, Bloomington. Governing the Commons, 1990. Nobel Prize 2009. https://kids.britannica.com/scholars/article/Elinor-Ostrom/477164"
    url: "https://kids.britannica.com/scholars/article/Elinor-Ostrom/477164"
    accessed: 2026-12-26
    reliability_note: "A signed Britannica article. Used for the life, the books, and the prize."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Elinor Ostrom"
    year: 2009
    citation: "Ostrom, Elinor. Biographical note. NobelPrize.org, 2009. Born 7 August 1933, Los Angeles. Beverly Hills High School. Dissertation 1965. https://www.nobelprize.org/prizes/economic-sciences/2009/ostrom/biographical/"
    url: "https://www.nobelprize.org/prizes/economic-sciences/2009/ostrom/biographical/"
    accessed: 2026-12-26
    reliability_note: "Her autobiographical note. Used for the birth date, the schooling, and the check for a sentence on God. The page has no such sentence."
    source_quality: "primary / own words"
    used_for: [basics, childhood, worldview, timing]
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
    type: secondary
    kind: other
    author: "Herald-Times, reprinted by The Swedish Wire"
    citation: "Herald-Times. 'The story of non-economist Elinor Ostrom.' Reprinted by The Swedish Wire, 9 December 2009. https://www.swedishwire.com/economy/1985-the-story-of-non-economist-elinor-ostrom"
    url: "https://www.swedishwire.com/economy/1985-the-story-of-non-economist-elinor-ostrom"
    accessed: 2026-12-31
    reliability_note: "A newspaper profile. The childhood church and the kosher weekends are reported as her recollection. Used as a check. Not used to score an axis."
    source_quality: "other"
    used_for: [worldview, childhood]
---

# Elinor Ostrom

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Elinor Ostrom was born on 7 August 1933 in Los Angeles and died on 12 June 2012 in Bloomington [S1] [S2]. Governing the Commons is 1990 [S1]. No sentence of hers on God was read. A is unknown. B is unknown. She would not plot. The chart image was not redrawn.

## Life and work

Los Angeles, UCLA, and Indiana University [S1] [S2].

## Contribution and impact

The span used is 1990 to 2007. The coarse band is 20c_late. The Nobel Prize is 2009 [S1].

## Childhood and education

Beverly Hills High School, then UCLA [S2] [S1]. The household religion was not stated.

## Adult working worldview

No sentence of hers on God was read. A is unknown. No statement on physical events was read. B is unknown. She would not plot.

## Heritage (context only)

No heritage line was taken from the pages used.

## Timing

She was 57 in 1990 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is institutional analysis [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of hers on God. Governing the Commons.

## Research log

- 2026-12-26: Read Britannica Kids and the Nobel autobiographical note. Neither page gives a sentence on God. The book was not opened.
- 2026-12-31: Read the Herald-Times profile. Childhood church and kosher weekends. A stays UNKNOWN.
