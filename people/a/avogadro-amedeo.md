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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the RSC Education feature and the Society of Catholic Scientists page. Both repeat the obituary line that he was religious without intolerance. That remains reported speech. The Museo Galileo digital library of his manuscripts did not yield readable text in this pass. A stays unknown. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article by Noel G. Coley and the Encyclopedia.com article. A UNKNOWN: the obituary line that he was religious is reported speech. B 3 at 0.5 from the molecular hypothesis (P35). Would not plot. Draft, not reviewed."}

identity:
  id: avogadro-amedeo
  display_name: "Amedeo Avogadro"
  roster:
    canonical_name: "Amedeo Avogadro"
    rank: 454
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: chemistry
    field_bucket: chemistry
  full_name: {value: "Lorenzo Romano Amedeo Carlo Avogadro, conte di Quaregna e Cerreto", certainty: 0.7, cites: [{source: S1, locator: "in full"}], how_known: "The Britannica Kids scholars article. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Amedeo Avogadro", kind: other, cites: [{source: S1, locator: "Amedeo Avogadro"}]}

basics:
  birth:
    date: {value: "1776-08-09", certainty: 0.7, cites: [{source: S1, locator: "August 9, 1776"}], how_known: "The Britannica article. One source. Encyclopedia.com gives the same day."}
    place: {value: "Turin", modern_name: "Turin, Italy", polity_then: "Kingdom of Sardinia and Piedmont", certainty: 0.7, cites: [{source: S1, locator: "Turin"}], how_known: "The Britannica article. One source."}
  death:
    date: {value: "1856-07-09", certainty: 0.7, cites: [{source: S1, locator: "July 9, 1856"}], how_known: "The Britannica article. One source."}
    place: {value: "Turin", modern_name: "Turin, Italy", certainty: 0.7, cites: [{source: S1, locator: "died July 9, 1856, Turin"}], how_known: "The Britannica article. One source."}
  first_lasting_contribution_year: {value: 1811, certainty: 0.7, cites: [{source: S1, locator: "first stated in 1811"}], how_known: "The Britannica article. One source."}
  era_bucket: {value: "1750 to 1849", certainty: 0.7, cites: [{source: S1, locator: "1811"}], how_known: "1811 is in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Italy"}], how_known: "Italy is Southern Europe."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Turin"}], how_known: "Turin and Vercelli. Italy is Southern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [Italian], certainty: 0.5, cites: [{source: S1, locator: "Italian mathematical physicist"}], how_known: "Inferred. The article names Italian terms from the papers."}
  occupations: {value: ["physicist", "chemist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "mathematical physicist"}], how_known: "The Britannica article."}

contribution:
  primary_domain: chemistry
  era_bucket: 19c
  fields: {value: ["molecular hypothesis", "gases", "atomic weights"], certainty: 0.7, cites: [{source: S1, locator: "1811"}, {source: S1, locator: "1850"}], how_known: "From the 1811 hypothesis to the memoirs before the 1850 retirement. The coarse band is 19c."}
  lasting_original_contributions:
    - {value: "The molecular hypothesis that equal volumes of gases at the same temperature and pressure contain the same number of molecules", year: 1811, kind: theory, lasting: "The article says the hypothesis is now regarded as a law, and that Avogadro's number has become a fundamental constant.", certainty: 0.7, cites: [{source: S1, locator: "Avogadro's law"}], how_known: "The Britannica article."}
  evidence_of_impact:
    - {value: "The article says the hypothesis began to gain broad appeal after Cannizzaro demonstrated its value in 1858.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "Cannizzaro"}], how_known: "The Britannica article."}
  major_works:
    - {value: "The 1811 statement of the molecular hypothesis", year: 1811, kind: "paper or paper series", certainty: 0.7, cites: [{source: S1, locator: "1811"}], how_known: "The Britannica article. The paper was not opened."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The molecular hypothesis is lasting original work. The article marks the later law and the constant.", certainty: 0.7, cites: [{source: S1, locator: "fundamental constant"}], how_known: "The Britannica article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name the household religion. The family is described as ecclesiastical lawyers."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Son of Filippo Avogadro, conte di Quaregna e Cerreto, a lawyer and senator.", certainty: 0.7, cites: [{source: S1, locator: "Filippo Avogadro"}], how_known: "The Britannica article."}
  household_circumstances: {value: "Encyclopedia.com says the family was well established as ecclesiastical lawyers.", certainty: 0.7, cites: [{source: S2, locator: "ecclesiastical lawyers"}], how_known: "Encyclopedia.com."}
  schooling:
    - {value: "Graduated in jurisprudence in 1792, then a doctorate in ecclesiastical law four years later.", stage: university, years: "to 1796", certainty: 0.7, cites: [{source: S1, locator: "1792"}], how_known: "The Britannica article."}
  early_mathematics: {value: UNKNOWN, how_known: "The article says he privately pursued mathematics from 1800, which is adulthood."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1811-1850", certainty: 0.7, cites: [{source: S1, locator: "1811"}, {source: S1, locator: "1850"}], how_known: "From the 1811 hypothesis to the memoirs before the 1850 retirement."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not quote a sentence of his on how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Britannica article and Encyclopedia.com. Encyclopedia.com reports an obituary that called him religious but not a bigot. That is reported speech after his death, not his confession."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The obituary line and the ecclesiastical law degree. Not his sentence. Not scored."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Britannica article, Encyclopedia.com, the RSC Education feature, and the Society of Catholic Scientists page. None quotes a sentence of his that says where God is, or that there is no God. The obituary line is reported speech. The digital manuscripts were not readable in this pass."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "1811"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the molecular hypothesis is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the hypothesis is read as an exceptionless account of gases, B is 4. The article does not say that.", cites: [{source: S1, locator: "equal volumes"}]}], rationale: "Leans LIO, from the work alone: equal volumes of gases are given one molecular count. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The hypothesis is about gases. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. The obituary line is reported speech. Coder's call: B 3 at 0.5 from the molecular hypothesis. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The Britannica article calls him an Italian mathematical physicist of Piedmont.", certainty: 0.7, cites: [{source: S1, locator: "Italian"}], how_known: "The article. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated. The family legal tradition is not a heritage religion."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1811-1850", certainty: 0.7, cites: [{source: S1, locator: "1811"}, {source: S1, locator: "1850"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 35, certainty: 0.7, cites: [{source: S1, locator: "1776"}, {source: S1, locator: "1811"}], how_known: "1811 minus 1776."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown. The B score is inferred from the work, which is not an LIO-type view (P27).", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The pages read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work relates volumes of gases to numbers of molecules.", certainty: 0.7, cites: [{source: S1, locator: "equal volumes"}], how_known: "The Britannica article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1800"}], how_known: "The private study of mathematics and physics began in adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A gas hypothesis with A unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The hypothesis is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages read do not record an adult affiliation in his own words. An obituary line is reported speech."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Academy of Sciences of Turin", role: "corresponding member, then demonstrator", kind: "research institute", years: "from 1804", certainty: 0.7, cites: [{source: S1, locator: "1804"}], how_known: "The Britannica article."}
  - {value: "Royal College of Vercelli", role: "professor of natural philosophy", kind: university, years: "1809-1820", certainty: 0.7, cites: [{source: S1, locator: "Vercelli"}], how_known: "The Britannica article."}
  - {value: "University of Turin", role: "chair of mathematical physics", kind: university, years: "1820-1822 and from 1834", certainty: 0.7, cites: [{source: S1, locator: "University of Turin"}], how_known: "The Britannica article."}
collaborators:
  - {value: "Felice Avogadro, brother, named by Encyclopedia.com on the early electricity work", relation: family, certainty: 0.7, cites: [{source: S2, locator: "brother Felice"}], how_known: "Encyclopedia.com. No roster id."}
  - {value: "Stanislao Cannizzaro, who demonstrated the value of the hypothesis in 1858", relation: influenced, certainty: 0.7, cites: [{source: S1, locator: "Cannizzaro"}], how_known: "The Britannica article. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 454"}], how_known: "The study roster."}
  controversies:
    - {value: "The Britannica article says priority over the molecular hypothesis was disputed, and that some attributed a similar idea to Ampere in 1814.", certainty: 0.7, cites: [{source: S1, locator: "Ampere"}], how_known: "The Britannica article."}
  data_quality_flags:
    - "Life facts rest mainly on one Britannica scholars article by Noel G. Coley."
    - "The 1811 paper was not opened."
    - "The obituary line was read as Encyclopedia.com, RSC Education, and the Society of Catholic Scientists report it."
    - "The Museo Galileo digital library of the manuscripts did not yield readable text in this pass."
  open_questions:
    - "A sentence of his on God, including the religious manuscripts if they can be read. That could score A."
    - "The Gazzetta Piemontese obituary, opened, if a fuller wording is needed."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Noel G. Coley"
    citation: "Coley, Noel G. 'Amedeo Avogadro.' Britannica Kids, Scholars. Born 9 August 1776, Turin. Died 9 July 1856, Turin. Molecular hypothesis, 1811. https://kids.britannica.com/scholars/article/Amedeo-Avogadro/104090"
    url: "https://kids.britannica.com/scholars/article/Amedeo-Avogadro/104090"
    accessed: 2026-12-26
    reliability_note: "A signed Britannica article. One source for the life facts, so those stay at 0.7. Used for the life and the work. Not used for a worldview score on A."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions, collaborators, heritage, review]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Encyclopedia.com"
    citation: "Encyclopedia.com. 'Avogadro, Amedeo.' Born Turin, 9 August 1776. Died Turin, 9 July 1856. Obituary line: religious but not a bigot. https://www.encyclopedia.com/people/science-and-technology/physics-biographies/amedeo-avogadro-conte-di-quaregna"
    url: "https://www.encyclopedia.com/people/science-and-technology/physics-biographies/amedeo-avogadro-conte-di-quaregna"
    accessed: 2026-12-26
    reliability_note: "A reference article. Used for the family legal tradition, the brother, and the obituary line. The obituary line is not used as his own words."
    source_quality: "reference entry"
    used_for: [childhood, worldview, collaborators]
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
---

# Amedeo Avogadro

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Amedeo Avogadro was born on 9 August 1776 in Turin and died on 9 July 1856 in Turin [S1]. In 1811 he stated the molecular hypothesis of gases [S1]. No sentence of his on God was read. An obituary line is reported speech [S2]. A is unknown. B is 3 at 0.5 from the hypothesis. He would not plot. The chart image was not redrawn.

## Life and work

Turin, Vercelli, and the University of Turin [S1].

## Contribution and impact

The span used runs from 1811 to the memoirs before the 1850 retirement. The coarse band is 19c.

## Childhood and education

Jurisprudence and ecclesiastical law [S1]. The household religion was not stated.

## Adult working worldview

No sentence of his on God was read. A is unknown. B is 3 at 0.5 from the molecular hypothesis. He would not plot.

## Heritage (context only)

The article calls him an Italian mathematical physicist [S1]. Context only.

## Timing

The age at the first lasting work is 35. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work relates gas volumes to molecules [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. The 1811 paper, opened.

## Research log

- 2026-12-31: Read the RSC Education feature and the Society of Catholic Scientists page. Both repeat the obituary. The digital manuscripts were not readable. A stays unknown.
- 2026-12-26: Read the Britannica Kids scholars article and the Encyclopedia.com article. The 1811 paper was not opened.
