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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read True Genius chapter 10 and the notes. The notes say the religion sentences come from a 6 July 1988 letter to Sergei Kapitsa. That letter was not opened. The quoted sentences say he is not a religious person, and that most scientists leave ultimate questions open. They do not deny God. A stays below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids article and the Nobel facts page. A stays below the bar: the biography quotes him as saying he is not a religious person, and that sentence does not deny God. B 3 at 0.5 from the transistor and the BCS theory (P35). Would not plot. Draft, not reviewed."}

identity:
  id: bardeen-john
  display_name: "John Bardeen"
  roster:
    canonical_name: "John Bardeen"
    rank: 879
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: physics-electrical engineering
    field_bucket: physics
  full_name: {value: "John Bardeen", certainty: 1.0, cites: [{source: S1, locator: "John Bardeen"}, {source: S2, locator: "John Bardeen"}], how_known: "The Britannica Kids article and the Nobel facts page."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases: []

basics:
  birth:
    date: {value: "1908-05-23", certainty: 1.0, cites: [{source: S1, locator: "May 23, 1908"}, {source: S2, locator: "23 May 1908"}], how_known: "Both sources."}
    place: {value: "Madison, Wisconsin", modern_name: "Madison, Wisconsin, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "Madison, Wis."}, {source: S2, locator: "Madison, WI"}], how_known: "Both sources."}
  death:
    date: {value: "1991-01-30", certainty: 1.0, cites: [{source: S1, locator: "Jan. 30, 1991"}, {source: S2, locator: "30 January 1991"}], how_known: "Both sources."}
    place: {value: "Boston, Massachusetts", modern_name: "Boston, Massachusetts, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "Boston, Mass."}, {source: S2, locator: "Boston, MA"}], how_known: "Both sources."}
  first_lasting_contribution_year: {value: 1947, certainty: 0.7, cites: [{source: S1, locator: "Dec. 23, 1947"}], how_known: "The transistor was unveiled on 23 December 1947. The Nobel facts page says 1947 and does not give the day. The year is the public year."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1947"}], how_known: "1947 falls in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "U.S."}, {source: S2, locator: "USA"}], how_known: "The United States is North America in the region list."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "University of Illinois"}], how_known: "Bell Labs, then Illinois from 1951 to 1975. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he. One source."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The life pages are English. The papers were not opened."}
  occupations: {value: ["physicist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "physicist"}], how_known: "The article."}

contribution:
  primary_domain: physics
  era_bucket: 20c_late
  fields: {value: ["semiconductors", "superconductivity"], certainty: 0.7, cites: [{source: S1, locator: "1947"}, {source: S1, locator: "1957"}], how_known: "From the transistor in 1947 to the BCS theory in 1957, and the Illinois professorship to 1975. Most of the dated window 1947-1975 is before 1950 only at the start. Counting 1947 through 1975, more years fall in 1950-1999, so the coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The transistor, with Walter Brattain and William Shockley", year: 1947, kind: discovery, lasting: "The article says the transistor replaced the vacuum tube and made miniaturized electronic switches possible.", certainty: 0.7, cites: [{source: S1, locator: "1947"}, {source: S2, locator: "1947"}], how_known: "Both sources. A device is not by itself a theory of a natural system. The semiconductor research behind it is."}
    - {value: "The BCS theory of superconductivity, with Leon Cooper and John Schrieffer", year: 1957, kind: theory, lasting: "The article says the theory became the basis for later theoretical work in superconductivity.", certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "The article. The paper was not opened."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physics, 1956, shared, for the transistor effect. Nobel Prize in Physics, 1972, shared, for the theory of superconductivity.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1956"}, {source: S2, locator: "1956"}], how_known: "The article and the Nobel facts page."}
  major_works:
    - {value: "The transistor announcement", year: 1947, kind: other, certainty: 0.7, cites: [{source: S1, locator: "1947"}], how_known: "The article. The laboratory notes were not opened."}
    - {value: "BCS theory of superconductivity", year: 1957, kind: other, certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "The article. The paper was not opened."}
  honours:
    - {value: "Nobel Prize in Physics", year: 1956, certainty: 0.7, cites: [{source: S2, locator: "1956"}], how_known: "The Nobel facts page."}
    - {value: "Nobel Prize in Physics", year: 1972, certainty: 0.7, cites: [{source: S1, locator: "1972"}], how_known: "The article."}
  definition_fit: {value: "clearly meets", rationale: "The transistor and the BCS theory are lasting original contributions in physics.", certainty: 0.7, cites: [{source: S1, locator: "transistor"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Hoddeson and Daitch say his mother was reared in the Quaker tradition and his stepmother was Catholic. That is the biographers' line about the parents, not a household practice stated for his childhood in a source used for the life."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated in the life pages used."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Madison is the birthplace. The household is not described in the life pages used."}
  schooling:
    - {value: "Bachelor's and master's degrees in electrical engineering, University of Wisconsin, Madison.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "University of Wisconsin"}], how_known: "The article. Years were not given."}
    - {value: "Doctorate in mathematical physics, Princeton University, 1936.", stage: university, years: "to 1936", certainty: 0.7, cites: [{source: S1, locator: "1936"}], how_known: "The article."}
  early_mathematics: {value: UNKNOWN, how_known: "The doctorate is adulthood. Nothing earlier is dated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Madison"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1947-1975", certainty: 0.7, cites: [{source: S1, locator: "1947"}, {source: S1, locator: "1975"}], how_known: "From the transistor to the end of the Illinois professorship. He died in 1991. The 1972 prize is inside that span. Later years were not listed as a lasting contribution."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "The biography quotes him as saying science cannot answer the ultimate questions about the meaning and purpose of life, and that with religion one can get answers on faith. The interview itself was not opened.", certainty: 0.5, cites: [{source: S3, locator: "ultimate questions"}], how_known: "Secondary quotation. The interview was not opened. Not used as a score."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The biography quotes him: I am not a religious person. That is practice and attention. It does not say there is no God, and it does not suspend judgment in so many words. The interview was not opened. AGNOS is the candidate if leaving the questions open is the view. It is not scored from the biographer's page alone.", note: "The quoted sentence is too weak for a code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: AGNOS, reason: "The quoted sentences leave ultimate questions open. He does not say he suspends judgment on God. Not scored."}
    - {code: ATHE, reason: "Not stated. Not being a religious person is not a denial."}
    - {code: CHRIST, reason: "Against as the working code: the biography says he was resolutely secular. That is the biographer's word."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The biography quotes him: he is not a religious person, science cannot answer the ultimate questions, and most scientists leave them open and perhaps unanswerable. The notes say the source is a 6 July 1988 letter to Sergei Kapitsa (S5). That letter was not opened. The sentences do not say where God is, or that there is no God. Leaving questions open, as a report about most scientists, is not his own suspension.", note: "The Kapitsa letter is the source named in the notes, and it was not opened.", cites: [{source: S3, locator: "not a religious person"}, {source: S5, locator: "July 6, 1988"}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "BCS theory"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the transistor work and the BCS theory are B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the BCS theory is read as an exceptionless account of superconductivity, B is 4. The article does not say that, and the paper was not opened.", cites: [{source: S1, locator: "1957"}]}], rationale: "Leans LIO, from the work alone: superconductivity and the transistor are accounts of how materials behave. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "The quoted sentences speak of a code of moral values. A ledger of reward or punishment of persons is not stated."}
    D_authority: {value: BELOW_THRESHOLD, how_known: "The quoted sentences say science cannot answer ultimate questions and religion can give answers on faith. That divides two domains. The interview was not opened, so the division is not scored.", note: "Secondary quotation."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test cannot come out true or false (P4).", note: "He would not plot."}
  statements:
    - text: "I am not a religious person, and so do not think about it very much."
      cites: [{source: S3, locator: "not a religious person"}]
      context: "Quoted by Hoddeson and Daitch in True Genius. The chapter says an interviewer asked him about religion. The notes cite John Bardeen to Sergei Kapitsa, 6 July 1988. The letter was not opened."
      axes: [A_locus]
      kind: "reported speech"
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "Primary check pending. Reported through the biography, so it cannot score A on its own. It is why A stays below the bar."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay below the bar. Not a religious person is not a locus. Coder's call: B 3 at 0.5 from the work. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The biography's lines about the mother's Quaker rearing and the stepmother's Catholicism were not used as his heritage. The life pages used do not state it."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1947-1975", certainty: 0.7, cites: [{source: S1, locator: "1947 and 1975"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 39, certainty: 1.0, cites: [{source: S1, locator: "1908"}, {source: S1, locator: "1947"}], how_known: "1947 minus 1908, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work, which is not an LIO-type view. No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored B is an inference. A is below the bar.", certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The quoted religion sentence is from a late interview reported by the biographers. The date of the interview was not in the page read. The papers were not opened.", certainty: 0.5, cites: [{source: S3, locator: "the quotation"}], how_known: "The interview was not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work is physical theory and a device built from it.", certainty: 0.7, cites: [{source: S1, locator: "BCS theory"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "Princeton"}], how_known: "The doctorate is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S3, locator: "not a religious person"}], how_known: "The quotation. Lane B only."}
  reading: "Lane B, as belief, not a finding. A physical theory with the locus unscored is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The biography's quotation is Lane A only as a reason the axis stays below the bar."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "The biography quotes him: I am not a religious person. The interview was not opened. The label follows that quoted sentence, and the detail says it is a quotation."
    cites: [{source: S3, locator: "not a religious person"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his working years."
  practice_gap:
    gap: aligned
    evidence: "The quoted sentence says he is not a religious person. No document read endorses a church office of his own."
    cites: [{source: S3, locator: "not a religious person"}]

institutions:
  - {value: "University of Wisconsin, Madison", role: "student, electrical engineering", kind: university, certainty: 0.7, cites: [{source: S1, locator: "University of Wisconsin"}], how_known: "The article."}
  - {value: "Princeton University", role: "doctorate, 1936", kind: university, years: "to 1936", certainty: 0.7, cites: [{source: S1, locator: "Princeton"}], how_known: "The article."}
  - {value: "Bell Telephone Laboratories", role: "research from 1945", kind: "research institute", years: "from 1945", certainty: 0.7, cites: [{source: S1, locator: "1945"}], how_known: "The article."}
  - {value: "University of Illinois, Urbana-Champaign", role: "professor of electrical engineering and physics, 1951-1975", kind: university, years: "1951-1975", certainty: 0.7, cites: [{source: S1, locator: "1951 to 1975"}], how_known: "The article."}
collaborators:
  - {value: "Walter Brattain", relation: "collaborator", note: "transistor, 1947", roster_id: brattain-walter, certainty: 0.7, cites: [{source: S1, locator: "Brattain"}], how_known: "The article. The roster id is in person_ids.csv. No person file was opened."}
  - {value: "William Shockley", relation: "collaborator", note: "transistor, 1947", roster_id: shockley-william, certainty: 0.7, cites: [{source: S1, locator: "Shockley"}], how_known: "The article. The roster id is in person_ids.csv. No person file was opened."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 879"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The religion sentences were read in the biography, not in the interview. Primary check pending."
    - "The transistor papers and the BCS paper were not opened."
    - "Collaborator roster ids were taken from person_ids.csv. Their person files were not opened."
  open_questions:
    - "Open the 6 July 1988 letter to Sergei Kapitsa. A sentence that denies God could score A."
    - "Open person files for Brattain and Shockley if those records are later coded."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Britannica Kids"
    citation: "Britannica Kids, Scholars. 'John Bardeen.' Born 23 May 1908, Madison. Died 30 January 1991, Boston. Transistor unveiled 23 December 1947. BCS theory 1957. Illinois, 1951-1975. https://kids.britannica.com/scholars/article/John-Bardeen/13337"
    url: "https://kids.britannica.com/scholars/article/John-Bardeen/13337"
    accessed: 2026-12-26
    reliability_note: "A Britannica student-scholars article. The page fetched does not print a byline in the text used. Used for the life and the work."
    source_quality: "reference entry"
    used_for: [identity, basics, childhood, contribution, timing, institutions]
  - id: S2
    type: tertiary
    kind: "institutional page"
    author: "Nobel Prize Outreach"
    citation: "John Bardeen. Facts. Nobel Prize in Physics 1956. Born 23 May 1908, Madison. Died 30 January 1991, Boston. https://www.nobelprize.org/prizes/physics/1956/bardeen/facts/"
    url: "https://www.nobelprize.org/prizes/physics/1956/bardeen/facts/"
    accessed: 2026-12-26
    reliability_note: "The Nobel facts page. Used with the Britannica article for the life dates."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution]
  - id: S3
    type: secondary
    kind: "scholarly book"
    author: "Lillian Hoddeson and Vicki Daitch"
    year: 2002
    citation: "Hoddeson, Lillian, and Vicki Daitch. True Genius: The Life and Science of John Bardeen. Washington: Joseph Henry Press, 2002. Chapter 10, the quotation 'I am not a religious person.' Read on the National Academies Press page. https://www.nationalacademies.org/read/10372/chapter/11"
    url: "https://www.nationalacademies.org/read/10372/chapter/11"
    accessed: 2026-12-26
    reliability_note: "A scholarly biography. The religion sentences are the biographers quoting an interview that was not opened. Primary check pending. Not used to score A."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview, religion_conformity]
  - id: S5
    type: secondary
    kind: "scholarly book"
    author: "Lillian Hoddeson and Vicki Daitch"
    year: 2002
    citation: "Hoddeson, Lillian, and Vicki Daitch. True Genius. Notes. 'I am not a religious person': John Bardeen to Sergei Kapitsa, July 6, 1988. UIUC-P. https://www.nationalacademies.org/read/10372/chapter/21"
    url: "https://www.nationalacademies.org/read/10372/chapter/21"
    accessed: 2026-12-31
    reliability_note: "The notes of the biography. They name the letter. The letter itself was not opened."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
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

# John Bardeen

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

John Bardeen was born on 23 May 1908 in Madison, Wisconsin, and died on 30 January 1991 in Boston [S1] [S2]. The transistor was unveiled in 1947. The BCS theory is 1957 [S1]. A biography quotes him as saying he is not a religious person [S3]. That sentence does not deny God. A stays below the bar. B 3 at 0.5 from the work. He would not plot. The chart image was not redrawn.

## Life and work

Wisconsin, Princeton, Bell Labs, and Illinois [S1].

## Contribution and impact

The span used is 1947 to 1975. The coarse band is 20c_late. Two Nobel Prizes [S1] [S2].

## Childhood and education

The life pages used do not describe the household church.

## Adult working worldview

The quoted sentence is about not being a religious person [S3]. It does not place God. A stays below the bar. The physics supports B 3 at 0.5. He would not plot.

## Heritage (context only)

No heritage line was taken from the life pages used.

## Timing

He was 39 in 1947 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is physics [S1]. No circle was scored. Belief, not a finding.

## Open questions

The interview behind the biography's quotation.

## Research log

- 2026-12-31: Re-read True Genius chapter 10 and the notes. The notes name a 6 July 1988 letter to Sergei Kapitsa. The letter was not opened. A stays below the bar.
- 2026-12-26: Read the Britannica Kids article, the Nobel facts page, and the National Academies page of True Genius, chapter 10. The interview was not opened. The papers were not opened.
