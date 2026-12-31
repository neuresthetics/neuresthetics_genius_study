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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Tried to open Denis Brian, The Voice of Genius, on the Internet Archive. The item is print-disabled and no page text was shown. Later pages still cite page 117 for 'I am an atheist.' That sentence was not read in the book. A stays below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel biographical note and the Nobel facts page. The 1967 AIP interview says confirmation meant he just didn't believe. That sentence is about the confirmation years, so A stays below the bar. B 3 at 0.5 from the nuclear and stellar work. Would not plot. Draft, not reviewed."}

identity:
  id: bethe-hans
  display_name: "Hans Bethe"
  roster:
    canonical_name: "Hans Bethe"
    rank: 311
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: physics
    field_bucket: physics
  full_name: {value: "Hans Albrecht Bethe", certainty: 1.0, cites: [{source: S1, locator: "Hans Albrecht Bethe"}, {source: S2, locator: "Hans Albrecht Bethe"}], how_known: "The Nobel biographical note and the facts page."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1906-07-02", certainty: 1.0, cites: [{source: S1, locator: "July 2 1906"}, {source: S2, locator: "2 July 1906"}], how_known: "The Nobel note and the facts page."}
    place: {value: "Strasbourg", modern_name: "Strasbourg, France", polity_then: "German Empire", certainty: 1.0, cites: [{source: S1, locator: "Strasbourg, Alsace-Lorraine"}, {source: S2, locator: "Strasbourg, Germany (now France)"}], how_known: "The Nobel note and the facts page."}
  death:
    date: {value: "2005-03-06", certainty: 1.0, cites: [{source: S1, locator: "March 6, 2005"}, {source: S2, locator: "6 March 2005"}], how_known: "The Nobel note death line and the facts page."}
    place: {value: "Ithaca, NY, USA", certainty: 0.7, cites: [{source: S2, locator: "Ithaca, NY, USA"}], how_known: "The Nobel facts page. One source."}
  first_lasting_contribution_year: {value: 1934, certainty: 0.7, cites: [{source: S1, locator: "1934"}], how_known: "The Nobel note says that with Peierls he developed a theory of the deuteron in 1934. One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1934"}], how_known: "1934 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "Strasbourg"}, {source: S2, locator: "now France"}], how_known: "France and Germany are both Western Europe."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Cornell University"}, {source: S2, locator: "Cornell University, Ithaca"}], how_known: "Cornell from 1935. The United States is North America. The earlier work was in Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He"}], how_known: "The Nobel note uses he."}
  languages_of_work: {value: [German, English], certainty: 0.5, cites: [{source: S1, locator: "University of Munich"}, {source: S1, locator: "Cornell University"}], how_known: "The training is in Germany and the later career is at Cornell. The note does not name the languages. Held at 0.5."}
  occupations: {value: ["physicist", "professor"], certainty: 1.0, cites: [{source: S1, locator: "theoretical physics"}, {source: S2, locator: "Cornell University"}], how_known: "The Nobel note and the facts page."}

contribution:
  primary_domain: physics
  era_bucket: 20c_early
  fields: {value: ["nuclear physics", "stellar energy"], certainty: 0.7, cites: [{source: S1, locator: "theory of atomic nuclei"}, {source: S1, locator: "energy in the stars"}], how_known: "The Nobel note. The dated window used is 1934 to 1955. Most of those years are before 1950, so the coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "Theory of the deuteron, with Rudolf Peierls", year: 1934, kind: theory, lasting: "The Nobel note names it as the start of his nuclear work, later extended in 1949.", certainty: 0.7, cites: [{source: S1, locator: "1934"}], how_known: "The Nobel note."}
    - {value: "Theory of nuclear reactions, and the three Reviews of Modern Physics articles", year: 1935, kind: theory, lasting: "The Nobel note says the three articles served for many years as a textbook for nuclear physicists.", certainty: 0.7, cites: [{source: S1, locator: "1935-1938"}, {source: S1, locator: "Reviews of Modern Physics"}], how_known: "The Nobel note. The start of the range is used (P12)."}
    - {value: "The nuclear reactions that supply the energy of stars, including the carbon-nitrogen cycle", year: 1938, kind: theory, lasting: "The Nobel facts page says that in 1938 he proved that fusion produces the energy emitted by stars.", certainty: 1.0, cites: [{source: S1, locator: "carbon-nitrogen cycle"}, {source: S2, locator: "In 1938"}], how_known: "The Nobel note and the facts page. The note does not print 1938; the facts page does."}
    - {value: "The first explanation of the Lamb shift", year: 1947, kind: theory, lasting: "The Nobel note says he thus laid the foundation for the modern development of quantum electrodynamics.", certainty: 0.7, cites: [{source: S1, locator: "1947"}], how_known: "The Nobel note."}
    - {value: "Theory of nuclear matter", year: 1955, kind: theory, lasting: "The Nobel note says the aim is to explain the properties of atomic nuclei in terms of the forces between nucleons.", certainty: 0.7, cites: [{source: S1, locator: "1955"}], how_known: "The Nobel note. This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physics, 1967", kind: "honours in lifetime", certainty: 1.0, cites: [{source: S1, locator: "Nobel Prize"}, {source: S2, locator: "Nobel Prize in Physics 1967"}], how_known: "Two Nobel pages."}
  major_works:
    - {value: "The three Reviews of Modern Physics articles on nuclear physics", year: 1936, kind: other, certainty: 0.5, cites: [{source: S1, locator: "Reviews of Modern Physics"}], how_known: "The Nobel note names the three articles and does not print a year. The interview abstract dates the review articles to 1935-37. Held at 0.5."}
  honours:
    - {value: "Nobel Prize in Physics", year: 1967, certainty: 1.0, cites: [{source: S1, locator: "1967"}, {source: S2, locator: "1967"}], how_known: "Two Nobel pages."}
  definition_fit: {value: "clearly meets", rationale: "The deuteron theory, the nuclear-reaction work, and the stellar-energy reactions are lasting original work. The Nobel award marks the recognition.", certainty: 0.7, cites: [{source: S2, locator: "energy production in stars"}], how_known: "The Nobel facts page."}

childhood:
  family_religion: {value: "In the 1967 interview he says there was not religion in the home. His father was slightly religious. His mother was not religious at all. The instruction he received was Protestant, his father's religion.", certainty: 0.7, cites: [{source: S3, locator: "Was there religion in the home"}], how_known: "The AIP transcript, Session II, 17 November 1967. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: "He was taught to pray in the evening before going to bed, and he attended Protestant religious instruction in the German schools. He was confirmed.", certainty: 0.7, cites: [{source: S3, locator: "taught to pray"}], how_known: "The AIP transcript. Childhood."}
  parents_and_household:
    - {value: "The only child of Anna, née Kuhn, and Albrecht Bethe.", certainty: 0.5, cites: [{source: S3, locator: "my mother"}, {source: S3, locator: "My father"}], how_known: "The interview names the parents as mother and father. The Nobel note does not name them. Held at 0.5 because the full names were not on the Nobel pages read."}
  household_circumstances: {value: UNKNOWN, how_known: "The Nobel note does not describe the household. The interview describes the mother's fear of illness, not the household means."}
  schooling:
    - {value: "Gymnasium in Frankfurt, 1915 to 1924.", stage: "grammar or secondary school", years: "1915-1924", certainty: 0.7, cites: [{source: S1, locator: "1915 to 1924"}], how_known: "The Nobel note."}
    - {value: "University of Frankfurt for two years, then Munich; Ph.D. with Arnold Sommerfeld in July 1928.", stage: university, years: "to 1928", certainty: 0.7, cites: [{source: S1, locator: "July 1928"}], how_known: "The Nobel note."}
  early_mathematics: {value: "advanced mathematics", certainty: 0.5, cites: [{source: S3, locator: "calculus"}], how_known: "In the interview he says that in the last two years of high school he had a good grounding in physics and in calculus. Held at 0.5 because the interview is a retrospective."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "A good grounding in physics in the last two years of high school.", certainty: 0.5, cites: [{source: S3, locator: "grounding in physics"}], how_known: "The AIP transcript. Retrospective."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated on the pages read."}
  notable_events:
    - {value: "At nine or ten, during the First World War, he heard his mother ask what God was to do if both sides prayed for victory.", certainty: 0.7, cites: [{source: S3, locator: "nine or ten"}], how_known: "The AIP transcript. Childhood."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1934-1955", certainty: 0.7, cites: [{source: S1, locator: "1934"}, {source: S1, locator: "1955"}], how_known: "From the deuteron theory to the nuclear-matter work."}
  nominal_affiliations:
    - {value: "Protestant religious instruction and confirmation in Germany. He says the confirmation meant he just didn't believe.", certainty: 0.7, cites: [{source: S3, locator: "confirmed"}], how_known: "The AIP transcript. Membership and instruction are not the adult code."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The interview passage is about the home and the confirmation. He does not state how science stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The 1967 sentence is past tense, about the confirmation: it got religion out of his system, and he just didn't believe. Childhood and the confirmation years are off the adult score (P29). No adult sentence of his was read that says atheist, or that there is no God. ATHE was considered and not coded.", note: "Denis Brian, The Voice of Genius (2001), page 117, is cited by later pages for 'I am an atheist.' That book was not opened. A quotation site is not the interview."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "The confirmation sentence, and a later book interview that was not opened. Against: the sentence read is about the confirmation years, not a present-tense adult profession."}
    - {code: AGNOS, reason: "Not stated. He does not say he suspends judgment."}
    - {code: CHRIST, reason: "The Protestant instruction and the confirmation. He says that instruction ended in disbelief. Not the working code."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The 1967 sentence says that at confirmation he just didn't believe. That is a retrospective about those years, not a placed God and not an adult denial read in the transcript (P29, P20). The 2001 book page was not opened.", note: "The confirmation sentence is the evidence, and it is about those years.", alternatives: [{value: 4, note: "If the confirmation sentence is read as his adult stance in 1967, A is 4. The tense is past, and the question was about the home.", cites: [{source: S3, locator: "didn't believe"}]}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, support: corroborated, cites: [{source: S1, locator: "energy in the stars"}, {source: S2, locator: "fusion produces"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30): the stellar-energy work is a theory of a natural process. No sentence of his was read that says the order of nature has no exceptions. P35: the nuclear and stellar work is B 3 at 0.5, with 4 as the alternative, never 4. Two Nobel pages name the work.", alternatives: [{value: 4, note: "If the stellar-energy theory is read as an exceptionless account, B is 4. The Nobel pages do not say that.", cites: [{source: S2, locator: "In 1938"}]}], rationale: "Leans LIO, from the work alone: fusion as the source of stellar energy is a result about a natural process. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "The pages read do not rank revelation against observation."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "He would not plot."}
  statements:
    - text: "No. My father was, I think, slightly religious. I was taught to pray in the evening before going to bed, and I attended the Protestant religious instruction, which was given in the schools in Germany. I was also confirmed, and the instruction which I got in this connection got religion out of my system completely. It was never very strong before, and the confirmation had the consequence that I just didn't believe."
      cites: [{source: S3, locator: "didn't believe"}]
      date: "1967-11-17"
      context: "AIP oral history, Session II, Cornell University, Charles Weiner asking whether there was religion in the home. The transcript prints 'Just'."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "Read in a Wayback copy of the AIP page. The recording was not heard. The sentence is about the confirmation years."
  changes_over_life:
    - {value: "He says the confirmation meant he just didn't believe. No later sentence in the pages read states a return or a present-tense denial.", certainty: 0.7, cites: [{source: S3, locator: "didn't believe"}], how_known: "The AIP transcript."}
  coder_notes: "Coder's call: A stays below the bar because the sentence read is about the confirmation years. B is 3 at 0.5 from the nuclear and stellar work. He would not plot. The 2001 book page was not opened."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born in Strasbourg. The interview says his mother's father was a professor at the University of Strasbourg.", certainty: 0.7, cites: [{source: S3, locator: "University of Strasbourg"}], how_known: "The AIP transcript. Context only."}
  religious_heritage_by_birth: {value: "Father Protestant. Mother not religious. The interviewer states that the mother was Jewish, and Bethe agrees.", certainty: 0.7, cites: [{source: S3, locator: "your mother was Jewish"}], how_known: "The AIP transcript. Context only."}
  baptism_or_initiation: {value: "He says he was confirmed.", certainty: 0.7, cites: [{source: S3, locator: "confirmed"}], how_known: "The AIP transcript. A baptism was not stated."}
  childhood_catechism: {value: "Protestant religious instruction in the German schools.", certainty: 0.7, cites: [{source: S3, locator: "Protestant religious instruction"}], how_known: "The AIP transcript. Context only."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1934-1955", certainty: 0.7, cites: [{source: S1, locator: "1934"}, {source: S1, locator: "1955"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 28, certainty: 0.7, cites: [{source: S1, locator: "1906"}, {source: S1, locator: "1934"}], how_known: "1934 minus 1906 (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work, which is not an LIO-type view. A is below the bar."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The confirmation sentence is not scored at 3 or 4, and the stellar work is an inference.", certainty: 0.7, cites: [{source: S3, locator: "didn't believe"}, {source: S1, locator: "energy in the stars"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The 1967 interview is after the 1934-1955 span. It describes the confirmation years. No change of adult view is documented in the pages read.", certainty: 0.5, cites: [{source: S3, locator: "didn't believe"}], how_known: "No adult own-voice statement of a locus was read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The deuteron theory and the stellar-energy reactions are mathematical theories of nuclei.", certainty: 0.7, cites: [{source: S1, locator: "theory of the deuteron"}], how_known: "The Nobel note. Lane B only."}
  form_acquired: {value: "adulthood, before major work", certainty: 0.5, cites: [{source: S1, locator: "July 1928"}], how_known: "The doctorate is 1928, before 1934. Lane B only."}
  circle_present: {value: "no", rationale: "No sentence identifies God with nature.", certainty: 0.7, cites: [{source: S3, locator: "didn't believe"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A nuclear theory, with no scored locus, is not the mid-basin shape."
  notes: "The interview is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The 1967 interview describes Protestant instruction and confirmation, and says that confirmation meant he just didn't believe. No adult affiliation was stated on the pages read."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his adult setting."
  practice_gap:
    gap: unknown
    evidence: "No adult stated affiliation was settled, so there is nothing to compare."

institutions:
  - {value: "Cornell University", role: "assistant professor from 1935, then professor", years: "from 1935", kind: university, certainty: 1.0, cites: [{source: S1, locator: "February 1935"}, {source: S2, locator: "Cornell University"}], how_known: "The Nobel note and the facts page."}
collaborators:
  - {value: "Rudolf Peierls", relation: collaborator, note: "deuteron theory, 1934", certainty: 0.7, cites: [{source: S1, locator: "Peierls"}], how_known: "The Nobel note. Peierls is not checked here against the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 311"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The AIP transcript prints 'Just didn't believe' with a capital J."
    - "The Nobel note does not date the stellar-energy work to 1938. The facts page does."
    - "The 2001 Brian interview was not opened. The Internet Archive copy is print-disabled and showed no page text on 2026-12-31."
  open_questions:
    - "Open Denis Brian, The Voice of Genius, page 117, and read the religion answer in the book."
    - "A present-tense adult sentence that says there is no God, or that events have no exceptions."

sources:
  - id: S1
    type: primary
    kind: "institutional page"
    author: "Hans Bethe"
    citation: "Bethe, Hans. Biographical. NobelPrize.org. Born 2 July 1906, Strasbourg. Ph.D. July 1928. Deuteron theory with Peierls, 1934. Nuclear reactions, 1935-1938. Stellar energy. Lamb shift, 1947. Nuclear matter from 1955. Died 6 March 2005. https://www.nobelprize.org/prizes/physics/1967/bethe/biographical/"
    url: "https://www.nobelprize.org/prizes/physics/1967/bethe/biographical/"
    accessed: 2026-12-26
    reliability_note: "His Nobel biographical note, written at the award, plus the later death line."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: tertiary
    kind: "institutional page"
    author: "NobelPrize.org"
    citation: "Hans Bethe – Facts. NobelPrize.org. Born 2 July 1906, Strasbourg, Germany (now France). Died 6 March 2005, Ithaca, NY, USA. In 1938 he proved that fusion produces the energy emitted by stars. https://www.nobelprize.org/prizes/physics/1967/bethe/facts/"
    url: "https://www.nobelprize.org/prizes/physics/1967/bethe/facts/"
    accessed: 2026-12-26
    reliability_note: "The Nobel facts page."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution]
  - id: S3
    type: primary
    kind: other
    author: "Hans Bethe, interviewed by Charles Weiner"
    year: 1967
    citation: "Interview of Hans Bethe by Charles Weiner, 17 November 1967, Session II. Niels Bohr Library and Archives, American Institute of Physics. Wayback copy of 5 April 2016: https://web.archive.org/web/20160405120146/https://www.aip.org/history-programs/niels-bohr-library/oral-histories/4504-2. 'the confirmation had the consequence that I Just didn't believe.'"
    url: "https://web.archive.org/web/20160405120146/https://www.aip.org/history-programs/niels-bohr-library/oral-histories/4504-2"
    accessed: 2026-12-26
    reliability_note: "The AIP transcript, read in a Wayback copy. The recording was not heard."
    source_quality: "primary / own words"
    used_for: [childhood, worldview, heritage, timing, religion_conformity]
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

# Hans Bethe

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Hans Albrecht Bethe was born on 2 July 1906 in Strasbourg and died on 6 March 2005 in Ithaca [S1] [S2]. He worked on nuclear reactions and on the energy of stars [S1] [S2]. In a 1967 interview he said that confirmation meant he just didn't believe [S3]. That sentence is about those years. A stays below the bar. B is 3 at 0.5 from the work. He would not plot. The chart image was not redrawn.

## Life and work

Frankfurt, Munich, and then Cornell [S1]. He died in Ithaca [S2].

## Contribution and impact

The span used is 1934 to 1955. The coarse band is 20c_early. The Nobel Prize is 1967 [S2].

## Childhood and education

The Gymnasium in Frankfurt, then Frankfurt and Munich [S1]. Protestant instruction, then confirmation [S3].

## Adult working worldview

The confirmation sentence is past tense [S3]. A stays below the bar. B is 3 at 0.5 from the work. He would not plot.

## Heritage (context only)

The father's religion was Protestant. The mother was not religious [S3]. Context only.

## Timing

He was 28 in 1934 [S1]. No axis is scored at 3 or 4 above 0.5.

## Lane B notes (labeled belief model)

The deuteron theory is a mathematical theory of a nucleus [S1]. No circle was scored. Belief, not a finding.

## Open questions

The 2001 book page. A present-tense adult sentence on God or on exceptions.

## Research log

- 2026-12-31: Tried the Internet Archive copy of The Voice of Genius. No page text was shown. A stays below the bar.
- 2026-12-26: Read the Nobel note, the facts page, and the AIP Session II transcript in a Wayback copy. A stays below the bar. B is 3 at 0.5. The chart image was not redrawn.
