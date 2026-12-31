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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the 2014 Marchant interview on the BBC Future page. She says she is rooted in the physical world, and that the Buddhist scholars' approach was not 'God told me this.' Neither sentence places or denies God. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from her Nobel biographical note and the Nobel facts page. In a 2014 interview she says she is rooted in the physical world. That is not a locus. A stays below the bar. B 3 at 0.5 from the telomere and telomerase work. Would not plot. Draft, not reviewed."}

identity:
  id: blackburn-elizabeth
  display_name: "Elizabeth Blackburn"
  roster:
    canonical_name: "Elizabeth Blackburn"
    rank: 282
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: biology
    field_bucket: biology / life science
  full_name: {value: "Elizabeth H. Blackburn", certainty: 0.7, cites: [{source: S2, locator: "Elizabeth H. Blackburn"}], how_known: "The Nobel facts page. The biographical note uses Elizabeth Blackburn. One source for the middle initial."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1948-11-26", certainty: 0.7, cites: [{source: S1, locator: "1948"}, {source: S2, locator: "26 November 1948"}], how_known: "The biographical note gives 1948. The facts page gives 26 November 1948. The day rests on one source, so 0.7."}
    place: {value: "Hobart, Tasmania, Australia", modern_name: "Hobart, Australia", polity_then: "Australia", certainty: 1.0, cites: [{source: S1, locator: "Hobart in Tasmania"}, {source: S2, locator: "Hobart, Tasmania, Australia"}], how_known: "The biographical note and the facts page."}
  death:
    date: {value: UNKNOWN, how_known: "The Nobel pages and the 2014 interview treat her as living. No death date was in the pages read."}
    place: {value: UNKNOWN, how_known: "No death place was in the pages read."}
  first_lasting_contribution_year: {value: 1980, certainty: 0.7, cites: [{source: S2, locator: "In 1980"}], how_known: "The Nobel facts page says that in 1980 she discovered that telomeres have a particular DNA. One source. The biographical note dates a related experiment to 1979."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1980"}], how_known: "1980 is in this bucket (P2)."}
  region_of_birth: {value: "Oceania", certainty: 1.0, cites: [{source: S1, locator: "Australia"}, {source: S2, locator: "Australia"}], how_known: "Australia is Oceania."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "UCSF"}, {source: S2, locator: "University of California, San Francisco"}], how_known: "Yale, Berkeley, and UCSF. The United States is North America."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S2, locator: "her"}], how_known: "The facts page does not use a pronoun in the life paragraph. The biographical note is in her voice. The Marchant article uses she. Held at 0.7 from the interview article."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the note"}], how_known: "The Nobel note is in English."}
  occupations: {value: ["biochemist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "Full Professor"}, {source: S2, locator: "University of California, San Francisco"}], how_known: "The Nobel note and the facts page."}

contribution:
  primary_domain: biology
  era_bucket: 20c_late
  fields: {value: ["molecular biology", "telomeres"], certainty: 0.7, cites: [{source: S2, locator: "telomeres"}, {source: S2, locator: "telomerase"}], how_known: "The facts page. The dated window used is 1980 to 1984. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Telomeres have a particular DNA of repeated sequences", year: 1980, kind: discovery, lasting: "The facts page says that in 1980 she discovered that telomeres have a particular DNA.", certainty: 0.7, cites: [{source: S2, locator: "In 1980"}], how_known: "The Nobel facts page."}
    - {value: "Telomeric DNA prevents chromosomes from being broken down, with Jack Szostak", year: 1982, kind: discovery, lasting: "The facts page says that in 1982, with Jack Szostak, she proved that this DNA prevents chromosomes from being broken down.", certainty: 0.7, cites: [{source: S2, locator: "In 1982"}], how_known: "The Nobel facts page."}
    - {value: "The enzyme telomerase, with Carol Greider", year: 1984, kind: discovery, lasting: "The facts page says that she and Carol Greider discovered telomerase in 1984.", certainty: 0.7, cites: [{source: S2, locator: "1984"}], how_known: "The Nobel facts page. This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physiology or Medicine, 2009", kind: "honours in lifetime", certainty: 1.0, cites: [{source: S1, locator: "2009 Nobel Lecture"}, {source: S2, locator: "Nobel Prize in Physiology or Medicine 2009"}], how_known: "Two Nobel pages."}
  major_works: []
  honours:
    - {value: "Nobel Prize in Physiology or Medicine", year: 2009, certainty: 1.0, cites: [{source: S1, locator: "2009 Nobel Lecture"}, {source: S2, locator: "2009"}], how_known: "The biographical note and the facts page."}
  definition_fit: {value: "clearly meets", rationale: "The telomere DNA and telomerase are lasting original work. The Nobel award marks the recognition.", certainty: 0.7, cites: [{source: S2, locator: "protected by telomeres"}], how_known: "The Nobel facts page."}

childhood:
  family_religion: {value: "The biographical note says her great-grandfather on her father's side came to Australia as a minister of the Church of England. It does not state the parents' religion.", certainty: 0.7, cites: [{source: S1, locator: "minister of the Church of England"}], how_known: "The Nobel biographical note. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Both parents were family physicians. She was the second of seven children.", certainty: 1.0, cites: [{source: S1, locator: "family physicians"}, {source: S2, locator: "Both of her parents were doctors"}], how_known: "The biographical note and the facts page. The seven siblings are in the note."}
  household_circumstances: {value: "First years in Snug, then Launceston, Tasmania.", certainty: 0.7, cites: [{source: S1, locator: "Snug"}, {source: S1, locator: "Launceston"}], how_known: "The biographical note."}
  schooling:
    - {value: "Broadland House Girls Grammar School in Launceston, then University High School in Melbourne.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "Broadland House"}], how_known: "The biographical note."}
    - {value: "University of Melbourne, Honours degree in Biochemistry, then a Master's. Cambridge Ph.D., sequencing bacteriophage DNA.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "Honours degree in Biochemistry"}, {source: S2, locator: "PhD from Cambridge"}], how_known: "The biographical note and the facts page."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "As a child she collected ants and jellyfish, and she read the biography of Marie Curie.", certainty: 0.7, cites: [{source: S1, locator: "Marie Curie"}], how_known: "The biographical note."}
  key_early_reading:
    - {value: "The biography of Marie Curie, written by her daughter.", certainty: 0.7, cites: [{source: S1, locator: "Marie Curie"}], how_known: "The biographical note."}
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1980-1984", certainty: 0.7, cites: [{source: S2, locator: "1980"}, {source: S2, locator: "1984"}], how_known: "From the telomere DNA discovery to telomerase."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the 2014 interview she says she is rooted in the physical world, and that she is not tempted to embrace the spiritual approach of the Buddhist scholars she met.", certainty: 0.5, cites: [{source: S3, locator: "rooted in the physical world"}], how_known: "The Marchant article quotes her. One interview article."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "She says she is rooted in the physical world. She does not say atheist, and she does not say there is no God. ATHE was considered and not coded.", note: "A grounding in the physical world is not a denial of God."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Against: she does not deny God. She says she is rooted in the physical world."}
    - {code: AGNOS, reason: "Not stated."}
    - {code: BUDDH, reason: "She studied meditation and met Buddhist scholars. She says she is not tempted to embrace that spiritual approach."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The 2014 sentence does not place a God and does not deny one. P20: an unsettled locus stays below the bar. Re-read on 2026-12-31 on the BBC Future page: she is rooted in the physical world, and she says the scholars' approach was not 'God told me this.' That is a remark about their method.", note: "The physical-world sentence was the passage checked.", cites: [{source: S3, locator: "rooted in the physical world"}, {source: S5, locator: "God told me this"}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, support: corroborated, cites: [{source: S1, locator: "telomerase"}, {source: S2, locator: "telomeres"}], how_known: "Scored on the account of nature (P6). She is a scientist (P30): the telomere and telomerase work is a result about a natural process. No sentence of hers was read that says the order of nature has no exceptions. P35: the work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the telomere work is read as an exceptionless account, B is 4. The Nobel pages do not say that.", cites: [{source: S2, locator: "1984"}]}], rationale: "Leans LIO, from the work alone: telomeres and telomerase are results about chromosome ends. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "The pages read do not rank revelation against observation."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). She does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "She would not plot."}
  statements:
    - text: "I'm rooted in the physical world."
      cites: [{source: S3, locator: "rooted in the physical world"}]
      date: "2014-07-22"
      context: "Jo Marchant's interview article. The sentence follows the report that she is not tempted to embrace the spiritual approach of the Buddhist scholars."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "The magazine page. The recording was not heard."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. Rooted in the physical world is not a denial of God. B is 3 at 0.5 from the telomere work. She would not plot."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born in Hobart, Tasmania.", certainty: 1.0, cites: [{source: S1, locator: "Hobart"}, {source: S2, locator: "Hobart"}], how_known: "Two Nobel pages. Context only."}
  religious_heritage_by_birth: {value: "A great-grandfather who came to Australia as a Church of England minister. The parents' religion is not stated.", certainty: 0.7, cites: [{source: S1, locator: "Church of England"}], how_known: "The biographical note. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1980-1984", certainty: 0.7, cites: [{source: S2, locator: "1980"}, {source: S2, locator: "1984"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 32, certainty: 0.5, cites: [{source: S1, locator: "1948"}, {source: S2, locator: "1980"}], how_known: "1980 minus 1948. The birth day is 0.7, and the month of the 1980 discovery was not used, so the age is held at 0.5."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work. A is below the bar."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The 2014 sentence is not scored at 3 or 4, and the telomere work is an inference.", certainty: 0.7, cites: [{source: S3, locator: "rooted in the physical world"}, {source: S2, locator: "1980"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The 2014 interview is after the 1980-1984 span. No change of view is documented, and the sentence still does not settle A.", certainty: 0.5, cites: [{source: S3, locator: "rooted in the physical world"}], how_known: "No earlier own-voice statement on God was read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The telomere sequence is a repeated DNA pattern. The work is experimental biochemistry, not a formal system.", certainty: 0.5, cites: [{source: S1, locator: "CCCCAA repeats"}], how_known: "The biographical note. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "Joe Gall"}], how_known: "The Yale postdoctoral work. Lane B only."}
  circle_present: {value: "no", rationale: "No sentence identifies God with nature.", certainty: 0.7, cites: [{source: S3, locator: "physical world"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A telomere discovery, with no scored locus, is not the mid-basin shape."
  notes: "The interview is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The 2014 interview says she is rooted in the physical world. She does not say atheist, and she does not name a church."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in her setting."
  practice_gap:
    gap: unknown
    evidence: "No adult stated affiliation was settled, so there is nothing to compare."

institutions:
  - {value: "University of California, San Francisco", role: professor, years: "from 1990", kind: university, certainty: 1.0, cites: [{source: S1, locator: "mid-1990"}, {source: S2, locator: "University of California, San Francisco"}], how_known: "The biographical note and the facts page."}
  - {value: "University of California, Berkeley", role: "faculty, then full professor in 1986", years: "1978-1990", kind: university, certainty: 0.7, cites: [{source: S1, locator: "UC Berkeley"}], how_known: "The biographical note."}
collaborators:
  - {value: "Carol Greider", relation: "student or assistant", note: "telomerase, 1984", certainty: 0.7, cites: [{source: S2, locator: "Carol Greider"}], how_known: "The facts page. Greider is not checked here against the roster."}
  - {value: "Jack Szostak", relation: collaborator, note: "telomeric DNA, 1982", certainty: 0.7, cites: [{source: S2, locator: "Jack Szostak"}], how_known: "The facts page. Szostak is not checked here against the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 282"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth day is on the facts page. The biographical note gives 1948."
    - "The facts page dates the telomere DNA discovery to 1980. The biographical note dates a sequencing experiment to 1979."
  open_questions:
    - "A sentence that says there is no God, or that events have no exceptions."

sources:
  - id: S1
    type: primary
    kind: "institutional page"
    author: "Elizabeth Blackburn"
    citation: "Blackburn, Elizabeth H. Biographical. NobelPrize.org. Born in Hobart in 1948. Telomere work at Yale, Berkeley, and UCSF. Telomerase with Carol Greider. https://www.nobelprize.org/prizes/medicine/2009/blackburn/biographical/"
    url: "https://www.nobelprize.org/prizes/medicine/2009/blackburn/biographical/"
    accessed: 2026-12-26
    reliability_note: "Her Nobel biographical note."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions]
  - id: S2
    type: tertiary
    kind: "institutional page"
    author: "NobelPrize.org"
    citation: "Elizabeth H. Blackburn – Facts. NobelPrize.org. Born 26 November 1948, Hobart, Tasmania, Australia. Telomere DNA, 1980. With Szostak, 1982. Telomerase with Greider, 1984. Nobel Prize 2009. https://www.nobelprize.org/prizes/medicine/2009/blackburn/facts/"
    url: "https://www.nobelprize.org/prizes/medicine/2009/blackburn/facts/"
    accessed: 2026-12-26
    reliability_note: "The Nobel facts page."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing, institutions, collaborators]
  - id: S3
    type: secondary
    kind: "journal article"
    author: "Jo Marchant"
    year: 2014
    citation: "Marchant, Jo. 'Can Meditation Really Slow Aging?' Pacific Standard, 22 July 2014. Blackburn: 'I'm rooted in the physical world.' https://psmag.com/social-justice/can-meditation-really-slow-aging-86397/"
    url: "https://psmag.com/social-justice/can-meditation-really-slow-aging-86397/"
    accessed: 2026-12-26
    reliability_note: "A signed magazine interview. The recording was not heard."
    source_quality: "newspaper interview"
    used_for: [worldview, timing, basics]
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
    type: secondary
    kind: other
    author: "Jo Marchant"
    year: 2014
    citation: "Marchant, Jo. 'Can meditation help prevent the effects of ageing?' BBC Future, 1 July 2014. Blackburn: 'I'm rooted in the physical world.' Also: 'It wasn't \"God told me this\".' https://www.bbc.com/future/article/20140701-can-meditation-delay-ageing"
    url: "https://www.bbc.com/future/article/20140701-can-meditation-delay-ageing"
    accessed: 2026-12-31
    reliability_note: "The BBC Future page of the Marchant interview. Same reporting as S3. Used to record the re-read. Not a second independent score."
    source_quality: "newspaper interview"
    used_for: [worldview]
---

# Elizabeth Blackburn

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Elizabeth Blackburn was born in Hobart in 1948 [S1] [S2]. She discovered the DNA of telomeres and, with Carol Greider, the enzyme telomerase [S2]. In 2014 she said she is rooted in the physical world [S3]. A stays below the bar. B is 3 at 0.5 from the work. She would not plot. The chart image was not redrawn.

## Life and work

Melbourne, Cambridge, Yale, Berkeley, and UCSF [S1] [S2]. The pages read treat her as living.

## Contribution and impact

The span used is 1980 to 1984. The coarse band is 20c_late. The Nobel Prize is 2009 [S2].

## Childhood and education

Hobart and Launceston [S1]. Biochemistry at Melbourne, then Cambridge [S1].

## Adult working worldview

She says she is rooted in the physical world [S3]. A stays below the bar. B is 3 at 0.5. She would not plot.

## Heritage (context only)

A great-grandfather was a Church of England minister [S1]. Context only.

## Timing

The first lasting year used is 1980 [S2].

## Lane B notes (labeled belief model)

The telomere sequence is a repeated DNA pattern [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that denies God, or that says events have no exceptions.

## Research log

- 2026-12-31: Re-read the Marchant interview on BBC Future. A stays below the bar.
- 2026-12-26: Read the Nobel biographical note, the facts page, and the 2014 Marchant interview. A stays below the bar. B is 3 at 0.5. The chart image was not redrawn.
