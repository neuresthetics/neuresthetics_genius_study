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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Dunikowska's account of a 1926 conversation with Rudolf Stern. Haber is reported to have said he no longer felt any ties to the Jewish religion. That is Stern's recollection, printed by a later writer. It does not place or deny God. A moves from unknown to below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids article by William B. Jensen. A UNKNOWN: no sentence of his on God was read. The conversion reported by historians was not used, because those pages were not the life source and no sentence of his was opened. B 3 at 0.5 from the ammonia synthesis (P35). Would not plot. Draft, not reviewed."}

identity:
  id: haber-fritz
  display_name: "Fritz Haber"
  roster:
    canonical_name: "Fritz Haber"
    rank: 300
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: chemistry
    field_bucket: chemistry
  full_name: {value: "Fritz Haber", certainty: 0.7, cites: [{source: S1, locator: "Fritz Haber"}], how_known: "The Britannica Kids article. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases: []

basics:
  birth:
    date: {value: "1868-12-09", certainty: 0.7, cites: [{source: S1, locator: "December 9, 1868"}], how_known: "The Britannica Kids article. One source."}
    place: {value: "Breslau, Silesia, Prussia", modern_name: "Wrocław, Poland", polity_then: "Prussia", certainty: 0.7, cites: [{source: S1, locator: "Breslau"}], how_known: "The article. One source."}
  death:
    date: {value: "1934-01-29", certainty: 0.7, cites: [{source: S1, locator: "January 29, 1934"}], how_known: "The article. One source."}
    place: {value: "Basel, Switzerland", modern_name: "Basel, Switzerland", certainty: 0.7, cites: [{source: S1, locator: "Basel, Switzerland"}], how_known: "The article. One source."}
  first_lasting_contribution_year: {value: 1908, certainty: 0.7, cites: [{source: S1, locator: "1908"}], how_known: "The article says that by 1908 he had shown that high pressure and a catalyst made ammonia synthesis practical. The industrial handover is 1909. The year used is 1908."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1908"}], how_known: "1908 is in this bucket (P2)."}
  region_of_birth: {value: "Eastern Europe", certainty: 0.7, cites: [{source: S1, locator: "now Wroclaw, Poland"}], how_known: "The article places Breslau in present Poland. Poland is Eastern Europe in the region list."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Karlsruhe"}, {source: S1, locator: "Berlin"}], how_known: "Karlsruhe and Berlin. Germany is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [German], certainty: 0.7, cites: [{source: S1, locator: "Experimental-Untersuchungen"}], how_known: "The book titles given are German."}
  occupations: {value: ["chemist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "physical chemist"}], how_known: "The article."}

contribution:
  primary_domain: chemistry
  era_bucket: 20c_early
  fields: {value: ["ammonia synthesis", "electrochemistry", "physical chemistry"], certainty: 0.7, cites: [{source: S1, locator: "1908"}, {source: S1, locator: "1918"}], how_known: "From the 1908 ammonia work to the institute years that end in 1933. The coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "The high-pressure catalytic synthesis of ammonia from nitrogen and hydrogen", year: 1908, kind: discovery, lasting: "The article says the Haber-Bosch process made industrial ammonia for fertilizer and munitions, and that he received the 1918 Nobel Prize for nitrogen fixation.", certainty: 0.7, cites: [{source: S1, locator: "1908"}, {source: S1, locator: "1918"}], how_known: "The article. He is a scientist under P30: the lasting work is a result about a chemical reaction."}
  evidence_of_impact:
    - {value: "Nobel Prize in Chemistry, 1918, for nitrogen fixation.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1918"}], how_known: "The article."}
  major_works:
    - {value: "The ammonia synthesis, handed to Carl Bosch for industrial development in 1909", year: 1909, kind: other, certainty: 0.7, cites: [{source: S1, locator: "1909"}], how_known: "The article. The papers were not opened."}
  honours:
    - {value: "Nobel Prize in Chemistry", year: 1918, certainty: 0.7, cites: [{source: S1, locator: "1918"}], how_known: "The article."}
  definition_fit: {value: "clearly meets", rationale: "The ammonia synthesis is lasting original work in chemistry. The article marks the prize and the industrial process.", certainty: 0.7, cites: [{source: S1, locator: "Haber-Bosch"}], how_known: "The article."}

childhood:
  family_religion: {value: "Born to a German Jewish family in Breslau.", certainty: 0.7, cites: [{source: S1, locator: "German Jewish family"}], how_known: "The article. Childhood, not the adult code."}
  family_religious_practice: {value: UNKNOWN, how_known: "The article does not describe household practice."}
  parents_and_household:
    - {value: "Father, a successful importer of natural dyes and pigments. Mother Paula, who died from complications of his birth.", role: parents, certainty: 0.7, cites: [{source: S1, locator: "Paula"}], how_known: "The article. The father's name is not on the page read."}
  household_circumstances: {value: "Breslau. The mother died from complications of his birth, and the article says this left a lifelong strain with the father.", certainty: 0.7, cites: [{source: S1, locator: "lifelong strain"}], how_known: "The article."}
  schooling:
    - {value: "Local gymnasium in Breslau.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "gymnasium"}], how_known: "The article."}
    - {value: "University of Berlin from 1886, then Heidelberg, then the Charlottenburg Technische Hochschule. Doctorate from the University of Berlin, 1891.", stage: university, years: "1886-1891", certainty: 0.7, cites: [{source: S1, locator: "1891"}], how_known: "The article."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [German], certainty: 0.5, cites: [{source: S1, locator: "Breslau"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1908-1933", certainty: 0.7, cites: [{source: S1, locator: "1908"}, {source: S1, locator: "1933"}], how_known: "From the ammonia work to the resignation from the institute in 1933. He died in 1934."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not say how science stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Dunikowska reports that in 1926 he told Rudolf Stern he no longer felt any ties to the Jewish religion. Stern's recollections were not opened. The sentence, as printed, does not confess a church and does not deny God."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: JUDA, reason: "The family of birth. The article does not give an adult confession. Not scored."}
    - {code: CHRIST, reason: "A baptism is reported. The 1926 recollection, as printed, is about leaving ties to the Jewish religion, not a confession of Christ. Not scored."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The 1926 recollection, as printed by Dunikowska, says he no longer felt any ties to the Jewish religion. That is about a tie. It does not say where God is, or that there is no God. Stern's text was not opened.", note: "The printed recollection is the evidence, and it is not a locus."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "ammonia"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the ammonia work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the synthesis is read as an exceptionless account of that reaction, B is 4. The article does not say that, and the papers were not opened.", cites: [{source: S1, locator: "1908"}]}], rationale: "Leans LIO, from the work alone: nitrogen and hydrogen combine under stated physical conditions. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "He would not plot."}
  statements:
    - text: "I considered myself a hundred per cent German and under the impact of philosophy and science, of the whole rational temper of the word, no longer felt any ties to the Jewish religion"
      cites: [{source: S3, locator: "Jewish religion"}]
      date: "1926"
      context: "Dunikowska, reporting a 1926 conversation with Rudolf Stern. The footnote cites Stern, Fritz Haber: Personal Recollections, Leo Baeck Yearbook 8 (1963). Stern's text was not opened. The PDF prints 'word' where the sense may be 'world'."
      axes: [A_locus]
      kind: "reported speech"
      verified_against: "secondary quotation"
      verified_on: 2026-12-31
      note: "Reported speech. It cannot score A on its own."
  changes_over_life: []
  coder_notes: "Coder's call: A moves from unknown to below the bar. The 1926 recollection does not place or deny God. B is 3 at 0.5 from the work. He would not plot."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born to a German Jewish family in Breslau.", certainty: 0.7, cites: [{source: S1, locator: "German Jewish family"}], how_known: "The article. Context only."}
  religious_heritage_by_birth: {value: "Jewish", certainty: 0.7, cites: [{source: S1, locator: "German Jewish family"}], how_known: "The article. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "The article used here does not state a baptism."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1908-1933", certainty: 0.7, cites: [{source: S1, locator: "1908"}, {source: S1, locator: "1933"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 40, certainty: 0.7, cites: [{source: S1, locator: "1868"}, {source: S1, locator: "1908"}], how_known: "1908 minus 1868, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work, which is not an LIO-type view. No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored B is an inference. A is unknown.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work is a chemical process under stated physical conditions.", certainty: 0.7, cites: [{source: S1, locator: "ammonia"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1891"}], how_known: "The doctorate is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A chemical process with the locus unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Jewish birth is heritage. It is not the adult code."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The article names a Jewish family of birth. It does not give an adult affiliation in his own words. Historians' pages on a conversion were not used."
  conformity_pressure:
    level: unknown
    evidence: "The article records his resignation in 1933 over Nazi race laws. That is a racial bar, not a sanction for religious dissent as such. It was not coded as pressure for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation of his own to compare."

institutions:
  - {value: "University of Berlin", role: "doctorate, 1891", kind: university, years: "to 1891", certainty: 0.7, cites: [{source: S1, locator: "1891"}], how_known: "The article."}
  - {value: "Technische Hochschule Karlsruhe", role: "assistant from 1894, full professor 1906", kind: university, years: "1894-1911", certainty: 0.7, cites: [{source: S1, locator: "Karlsruhe"}], how_known: "The article."}
  - {value: "Kaiser Wilhelm Institute for Physical Chemistry and Electrochemistry", role: "director, 1911 to early 1933", kind: "research institute", years: "1911-1933", certainty: 0.7, cites: [{source: S1, locator: "1911"}], how_known: "The article."}
collaborators:
  - {value: "Carl Bosch, who developed the industrial process", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Carl Bosch"}], how_known: "The article. No roster id was checked for this name in this run."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 300"}], how_known: "The study roster."}
  controversies:
    - {value: "The article records the poison-gas program and the later criticism. That is not a worldview score.", certainty: 0.7, cites: [{source: S1, locator: "poison gas"}], how_known: "The article."}
  data_quality_flags:
    - "Life facts rest on one Britannica article by William B. Jensen."
    - "The ammonia papers were not opened."
    - "Historians' accounts of a conversion and of a late return were seen in search and were not used. No sentence of his was opened."
  open_questions:
    - "Open Stern's 1963 recollections. A sentence that places or denies God could score A."
    - "Open a paper on the ammonia synthesis for a sentence on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "William B. Jensen"
    citation: "Jensen, William B. 'Fritz Haber.' Britannica Kids, Scholars. Born 9 December 1868, Breslau. Died 29 January 1934, Basel. Ammonia synthesis by 1908. Nobel Prize 1918. Resigned 1933. https://kids.britannica.com/scholars/article/Fritz-Haber/38696"
    url: "https://kids.britannica.com/scholars/article/Fritz-Haber/38696"
    accessed: 2026-12-26
    reliability_note: "A signed Britannica article. One source for the life facts, so those stay at 0.7. Used for the life and the work. Not used for a worldview score."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions, collaborators]
  - id: S3
    type: secondary
    kind: "journal article"
    author: "Magda Dunikowska and Ludwik Turko"
    citation: "Dunikowska, Magda, and Ludwik Turko. 'Fritz Haber: The Damned Scientist.' Angewandte Chemie International Edition, 2011. The 1926 recollection is printed from Stern. PDF. https://www.pmf.unizg.hr/_download/repository/10_Dunikowska_Haber.pdf"
    url: "https://www.pmf.unizg.hr/_download/repository/10_Dunikowska_Haber.pdf"
    accessed: 2026-12-31
    reliability_note: "A scholarly article. The 1926 sentence is reported from Stern. Stern's text was not opened. Not used to score A."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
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
---

# Fritz Haber

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Fritz Haber was born on 9 December 1868 in Breslau and died on 29 January 1934 in Basel [S1]. By 1908 he had shown that ammonia could be made from nitrogen and hydrogen under high pressure with a catalyst [S1]. A 1926 recollection says he no longer felt ties to the Jewish religion [S3]. That is reported speech, and it does not place God. A stays below the bar. B is 3 at 0.5 from the work. He would not plot. The chart image was not redrawn.

## Life and work

Breslau, Karlsruhe, the Kaiser Wilhelm Institute, and a resignation in 1933 [S1].

## Contribution and impact

The span used is 1908 to 1933. The coarse band is 20c_early. The Nobel Prize is 1918 [S1].

## Childhood and education

A German Jewish family in Breslau [S1]. That does not set the adult code.

## Adult working worldview

The 1926 recollection does not place or deny God [S3]. A stays below the bar. The ammonia work supports B 3 at 0.5. He would not plot.

## Heritage (context only)

The Jewish family of birth is context only [S1].

## Timing

He was 40 in 1908 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is chemistry [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. The ammonia papers.

## Research log

- 2026-12-31: Read Dunikowska and Turko on the 1926 conversation with Stern. Stern's text was not opened. A moves to below the bar.
- 2026-12-26: Read the Britannica Kids article by William B. Jensen. Historians' pages on a conversion were seen in search and were not used. The papers were not opened.
