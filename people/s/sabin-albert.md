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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the opening of Judaism and Medicine, the 1980 lecture printed in Perspectives in Biology and Medicine (1983), as given on the DOI page. He says he is a Jew by heritage. He describes the sculpture's letter shin as representing God, and he recounts Einstein on the religion of fear and the cosmic religious sense. Those sentences do not place or deny God in his own voice. A moves from unknown to below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article. A UNKNOWN: no sentence of his on God was read. B 3 at 0.5 from the polio work (P35). Would not plot. Draft, not reviewed."}

identity:
  id: sabin-albert
  display_name: "Albert Sabin"
  roster:
    canonical_name: "Albert Sabin"
    rank: 438
    F: 1
    models: [Gemini]
    band: "single-source (1)"
    status: core
    field: medicine-virology
    field_bucket: medicine
  full_name: {value: "Albert Bruce Sabin", certainty: 0.7, cites: [{source: S1, locator: "Albert Bruce Sabin"}], how_known: "The Britannica Kids scholars article. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases:
    - {name: "Albert Sabin", kind: other, cites: [{source: S1, locator: "Albert Sabin"}]}

basics:
  birth:
    date: {value: "1906-08-26", certainty: 0.7, cites: [{source: S1, locator: "Aug. 26, 1906"}], how_known: "The article. One source."}
    place: {value: "Bialystok, Poland, Russian Empire", modern_name: "Bialystok, Poland", polity_then: "Russian Empire", certainty: 0.7, cites: [{source: S1, locator: "Bialystok"}], how_known: "The article. One source."}
  death:
    date: {value: "1993-03-03", certainty: 0.7, cites: [{source: S1, locator: "March 3, 1993"}], how_known: "The article. One source."}
    place: {value: "Washington, D.C.", modern_name: "Washington, D.C., United States", certainty: 0.7, cites: [{source: S1, locator: "Washington, D.C."}], how_known: "The article. One source."}
  first_lasting_contribution_year: {value: 1957, certainty: 0.5, cites: [{source: S1, locator: "By 1957"}], how_known: "The article says by 1957 he had isolated the attenuated strains. The year is held at 0.5 because it is a bound."}
  era_bucket: {value: "1950 on", certainty: 0.5, cites: [{source: S1, locator: "1957"}], how_known: "1957 is in this bucket if that year is right. Held at 0.5 with the year."}
  region_of_birth: {value: "Eastern Europe", certainty: 0.7, cites: [{source: S1, locator: "Poland"}], how_known: "Poland is Eastern Europe."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Cincinnati"}], how_known: "Cincinnati and later Charleston. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "United States"}], how_known: "Inferred. Not named."}
  occupations: {value: ["physician", "microbiologist"], certainty: 0.7, cites: [{source: S1, locator: "physician and microbiologist"}], how_known: "The article."}

contribution:
  primary_domain: medicine
  era_bucket: 20c_late
  fields: {value: ["oral polio vaccine", "poliovirus", "virology"], certainty: 0.5, cites: [{source: S1, locator: "1957"}, {source: S1, locator: "1961"}], how_known: "From the 1957 strains to the 1961 commercial use. The start year is held at 0.5. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The oral polio vaccine of live attenuated strains", year: 1957, kind: discovery, lasting: "The article says that by 1960 the Sabin oral polio vaccine was on its way to becoming a key defense against polio, and that it became the standard for polio immunization.", certainty: 0.5, cites: [{source: S1, locator: "oral polio vaccine"}], how_known: "The article. The year is held at 0.5."}
  evidence_of_impact:
    - {value: "The article says the vaccine was made available for commercial use in the United States in 1961.", kind: "institutional or technological lineage", certainty: 0.7, cites: [{source: S1, locator: "1961"}], how_known: "The article."}
  major_works:
    - {value: "The oral polio vaccine", year: 1957, kind: other, certainty: 0.5, cites: [{source: S1, locator: "1957"}], how_known: "The article. The year is held at 0.5."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The oral vaccine and the poliovirus findings are lasting original work.", certainty: 0.7, cites: [{source: S1, locator: "standard for polio immunization"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Britannica article does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: "He immigrated with his parents to the United States in 1921.", certainty: 0.7, cites: [{source: S1, locator: "1921"}], how_known: "The article."}
  schooling:
    - {value: "New York University, M.D. 1931.", stage: university, years: "to 1931", certainty: 0.7, cites: [{source: S1, locator: "1931"}], how_known: "The article."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1957-1961", certainty: 0.5, cites: [{source: S1, locator: "1957"}, {source: S1, locator: "1961"}], how_known: "From the attenuated strains to the commercial use. The start year is held at 0.5."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "He recounts Einstein's cosmic religious sense, which he says is deeper and nobler than more primitive concepts, and he says Judaism to him is more than the religion of different Jews. The printed opening does not say how medicine stands to religion in a scored relation.", certainty: 0.5, cites: [{source: S3, locator: "cosmic religious sense"}], how_known: "The DOI abstract of the 1983 printing. The journal pages after the opening were not opened. Held at 0.5."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The 1980 lecture says he is a Jew by heritage. Heritage is not an adult confession. The God sentences in the opening are about the sculpture and about Einstein. JUDA is the candidate and is not coded from this opening alone."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: JUDA, reason: "He says he is a Jew by heritage. That is heritage, not a scored adult confession. Not coded."}
    - {code: ATHE, reason: "Not stated."}
    - {code: CHRIST, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The 1980 lecture, as printed in 1983, says he is a Jew by heritage, and it says the sculpture's letter shin represents God. He then recounts Einstein on an anthropomorphic God and on a cosmic religious sense that recognizes neither dogmas nor God made in man's image. Heritage is not a locus. The sculpture line describes the artwork. Einstein's sentences are Einstein's. The opening does not say where Sabin places God, or that there is no God.", note: "The lecture opening is the evidence, and it is not a locus."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "digestive tract"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30): the article says he demonstrated that poliomyelitis is primarily an infection of the digestive tract, and that he isolated attenuated strains. No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the polio work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the infection finding is read as an exceptionless account of that disease, B is 4. The article does not say that.", cites: [{source: S1, locator: "digestive tract"}]}], rationale: "Leans LIO, from the work alone: the virus infects by a stated route, and weakened strains raise antibodies. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The polio work is one infection. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "He would not plot."}
  statements:
    - text: "I am a Jew by heritage, linked to the 40-century-old history of the Jewish people, and I have been a physician for half a century."
      cites: [{source: S3, locator: "I am a Jew by heritage"}]
      context: "Opening of Judaism and Medicine, the 21 September 1980 lecture, printed in Perspectives in Biology and Medicine 26 (1983). Read in the DOI abstract."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Heritage. It does not place or deny God."
  changes_over_life: []
  coder_notes: "Coder's call: A moves from unknown to below the bar. The heritage sentence and the Einstein exposition are not his locus. B is 3 at 0.5 from the polio work. He would not plot."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The article calls him a Polish American physician.", certainty: 0.7, cites: [{source: S1, locator: "Polish American"}], how_known: "The article. Context only."}
  religious_heritage_by_birth: {value: "He says he is a Jew by heritage.", certainty: 0.7, cites: [{source: S3, locator: "Jew by heritage"}], how_known: "The 1980 lecture. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1957-1961", certainty: 0.5, cites: [{source: S1, locator: "1957"}, {source: S1, locator: "1961"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 51, certainty: 0.5, cites: [{source: S1, locator: "1906"}, {source: S1, locator: "1957"}], how_known: "1957 minus 1906, if the year is 1957. Held at 0.5."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is below the bar. The B score is inferred from the work.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "The 1980 lecture is after the span. The opening does not place or deny God.", certainty: 0.7, cites: [{source: S3, locator: "Jew by heritage"}], how_known: "The lecture opening."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The lasting work traces an infection route and a vaccine response.", certainty: 0.7, cites: [{source: S1, locator: "digestive tract"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1931"}], how_known: "The medical degree is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A vaccine with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The vaccine is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The 1980 lecture says he is a Jew by heritage. That is heritage, not a stated adult religious affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The article does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "New York University", role: "medical student, M.D. 1931", kind: university, years: "to 1931", certainty: 0.7, cites: [{source: S1, locator: "New York University"}], how_known: "The article."}
  - {value: "Rockefeller Institute for Medical Research", role: "researcher, from 1935", kind: "research institute", years: "from 1935", certainty: 0.7, cites: [{source: S1, locator: "Rockefeller Institute"}], how_known: "The article."}
  - {value: "University of Cincinnati College of Medicine", role: "associate professor, then professor", kind: university, years: "from 1939", certainty: 0.7, cites: [{source: S1, locator: "Cincinnati"}], how_known: "The article."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 438"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on one Britannica scholars article."
    - "The 1957 year is a bound and is held at 0.5."
    - "The 1980 lecture was read only in the DOI abstract. The later journal pages were not opened."
  open_questions:
    - "The later pages of Judaism and Medicine, if they contain a sentence of his that places or denies God."
    - "A dated source for the year of the attenuated strains."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "The Editors of Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Albert Bruce Sabin.' Britannica Kids, Scholars. Born 26 August 1906, Bialystok. Died 3 March 1993, Washington. Oral polio vaccine. https://kids.britannica.com/scholars/article/Albert-Bruce-Sabin/64622"
    url: "https://kids.britannica.com/scholars/article/Albert-Bruce-Sabin/64622"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. One source for the life facts, so those stay at 0.7. Used for the life and the work. Not used for a worldview score on A."
    source_quality: "reference entry"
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
  - id: S3
    type: primary
    kind: "journal article"
    author: "Albert B. Sabin"
    citation: "Sabin, Albert B. 'Judaism and Medicine.' Perspectives in Biology and Medicine 26, no. 2 (1983). Milton Silvermann Memorial Lecture, 21 September 1980. DOI abstract: 'I am a Jew by heritage.' https://doi.org/10.1353/pbm.1983.0024"
    url: "https://doi.org/10.1353/pbm.1983.0024"
    accessed: 2026-12-31
    reliability_note: "His own lecture, read in the publisher's DOI abstract. The later pages were not opened. Used for the heritage sentence and for what the opening does not settle."
    source_quality: "unofficial web copy"
    used_for: [worldview, heritage]
---

# Albert Sabin

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Albert Bruce Sabin was born on 26 August 1906 in Bialystok and died on 3 March 1993 in Washington [S1]. He developed the oral polio vaccine [S1]. The 1980 lecture says he is a Jew by heritage and recounts Einstein on God [S3]. A stays below the bar. B is 3 at 0.5 from the polio work. He would not plot. The chart image was not redrawn.

## Life and work

Bialystok, New York, the Rockefeller Institute, and Cincinnati [S1].

## Contribution and impact

The span used runs from 1957 to 1961. The start year is held at 0.5. The coarse band is 20c_late.

## Childhood and education

Immigration in 1921 and the New York University M.D. [S1]. The household religion was not stated.

## Adult working worldview

The lecture opening does not place or deny God in his own voice [S3]. A stays below the bar. B is 3 at 0.5 from the polio work. He would not plot.

## Heritage (context only)

The article calls him a Polish American physician [S1]. He says he is a Jew by heritage [S3]. Context only.

## Timing

The age at the first lasting work is held at 0.5. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work traces an infection route [S1]. No circle was scored. Belief, not a finding.

## Open questions

The later pages of the 1980 lecture. A sentence of his that places or denies God.

## Research log

- 2026-12-31: Read the opening of Judaism and Medicine in the DOI abstract. Heritage and Einstein's sentences do not settle A. A moves to below the bar.
- 2026-12-26: Read the Britannica Kids scholars article. A 1980 lecture on Judaism and medicine was not opened.
