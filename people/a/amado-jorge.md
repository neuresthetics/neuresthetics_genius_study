---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-26
  change_log:
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from CPDOC and the 1992 El Pais interview. A BELOW_THRESHOLD: he says he is not religious and has no religious feelings, and he does not say there is no God. B UNKNOWN: the listed work is literature. Would not plot. Draft, not reviewed."}

identity:
  id: amado-jorge
  display_name: "Jorge Amado"
  roster:
    canonical_name: "Jorge Amado"
    rank: 910
    F: 1
    models: [Gemini]
    band: "single-source (1)"
    status: core
    field: literature
    field_bucket: literature
  full_name: {value: "Jorge Leal Amado de Faria", certainty: 0.7, cites: [{source: S1, locator: "JORGE LEAL AMADO DE FARIA"}], how_known: "CPDOC. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1912-08-10", certainty: 0.7, cites: [{source: S1, locator: "10 de agosto de 1912"}], how_known: "CPDOC. One source. El Pais says he turned 80 on 10 August 1992."}
    place: {value: "Fazenda Auricidia, Ferradas, Itabuna, Bahia", modern_name: "Itabuna, Bahia, Brazil", polity_then: "Brazil", certainty: 0.5, cites: [{source: S1, locator: "fazenda Auricidia"}], how_known: "CPDOC says he was born on the farm, though the civil register gives Ilheus. Held at 0.5.", alternatives: [{value: "Ilheus, Bahia", cites: [{source: S1, locator: "Ilheus"}], note: "The civil register, as CPDOC reports it."}]}
  death:
    date: {value: "2001-08-05", certainty: 0.7, cites: [{source: S1, locator: "5 de agosto de 2001"}], how_known: "CPDOC. One source."}
    place: {value: "Salvador, Bahia", modern_name: "Salvador, Brazil", certainty: 0.7, cites: [{source: S1, locator: "Salvador"}], how_known: "CPDOC. One source."}
  first_lasting_contribution_year: {value: 1931, certainty: 0.7, cites: [{source: S1, locator: "1931"}], how_known: "O pais do Carnaval, 1931. CPDOC. One source. The book was not opened."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1931"}], how_known: "1931 is in this bucket (P2)."}
  region_of_birth: {value: "Latin America and Caribbean", certainty: 0.7, cites: [{source: S1, locator: "Bahia"}], how_known: "Brazil is Latin America and Caribbean in regions.csv."}
  region_of_work: {value: "Latin America and Caribbean", certainty: 0.7, cites: [{source: S1, locator: "Bahia"}], how_known: "The novels named are of Bahia. He also lived in Paris. Brazil is Latin America and Caribbean."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "escritor"}], how_known: "El Pais uses escritor."}
  languages_of_work: {value: [Portuguese], certainty: 0.5, cites: [{source: S1, locator: "Cacau"}], how_known: "The books named are in Portuguese. Held at 0.5."}
  occupations: {value: ["novelist", "journalist"], certainty: 0.7, cites: [{source: S1, locator: "jornalista"}], how_known: "CPDOC."}

contribution:
  primary_domain: literature
  era_bucket: 20c_early
  fields: {value: ["Brazilian fiction", "Bahian regional novel"], certainty: 0.7, cites: [{source: S1, locator: "1931"}, {source: S1, locator: "1966"}], how_known: "From O pais do Carnaval to Dona Flor e seus dois maridos. The window 1931-1966 has more years before 1950, so the coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "O pais do Carnaval", year: 1931, kind: work, lasting: "CPDOC records it as his first novel, published at 19.", certainty: 0.7, cites: [{source: S1, locator: "1931"}], how_known: "CPDOC. The book was not opened."}
    - {value: "Gabriela, cravo e canela", year: 1958, kind: work, lasting: "CPDOC lists the novel. El Pais names him as the author of Gabriela.", certainty: 1.0, cites: [{source: S1, locator: "1958"}, {source: S2, locator: "Gabriela"}], how_known: "CPDOC and El Pais. The book was not opened."}
    - {value: "Dona Flor e seus dois maridos", year: 1966, kind: work, lasting: "CPDOC lists the novel. El Pais names him as the author of Dona Flor.", certainty: 1.0, cites: [{source: S1, locator: "1966"}, {source: S2, locator: "Dona Flora"}], how_known: "CPDOC and El Pais. The book was not opened."}
  evidence_of_impact:
    - {value: "CPDOC says his books were published in more than 60 countries and translated into 46 languages.", kind: other, certainty: 0.7, cites: [{source: S1, locator: "46 idiomas"}], how_known: "CPDOC."}
  major_works:
    - {value: "Gabriela, cravo e canela", year: 1958, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "CPDOC."}
    - {value: "Dona Flor e seus dois maridos", year: 1966, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1966"}], how_known: "CPDOC."}
  honours:
    - {value: "Member of the Academia Brasileira de Letras, 1961.", certainty: 0.7, cites: [{source: S1, locator: "1961"}], how_known: "CPDOC."}
  definition_fit: {value: "clearly meets", rationale: "Gabriela and Dona Flor are lasting original work in literature.", certainty: 0.7, cites: [{source: S1, locator: "mais famosos"}], how_known: "CPDOC."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father Joao Amado de Faria, a cacao pioneer.", role: father, certainty: 0.7, cites: [{source: S1, locator: "Joao Amado de Faria"}], how_known: "CPDOC."}
    - {value: "Mother Eulalia Leal Amado.", role: mother, certainty: 0.7, cites: [{source: S1, locator: "Eulalia Leal Amado"}], how_known: "CPDOC."}
  household_circumstances: {value: "At one year old the family moved to Ilheus, where he spent his childhood.", certainty: 0.7, cites: [{source: S1, locator: "Ilheus"}], how_known: "CPDOC."}
  schooling:
    - {value: "Primary instruction at home, then Colegio Antonio Vieira in Salvador, a Jesuit boarding school, from 1923. CPDOC says he ran away in 1926.", stage: "grammar or secondary school", years: "1923-1926", run_by: "religious body", certainty: 0.7, cites: [{source: S1, locator: "Colegio Antonio Vieira"}], how_known: "CPDOC."}
    - {value: "Ginasio Ipiranga, Salvador.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "Ginasio Ipiranga"}], how_known: "CPDOC."}
    - {value: "Faculdade de Direito, Universidade do Rio de Janeiro, from 1931. He finished in 1935 and did not practice law.", stage: university, years: "1931-1935", certainty: 0.7, cites: [{source: S1, locator: "1935"}], how_known: "CPDOC."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [Portuguese], certainty: 0.5, cites: [{source: S1, locator: "Bahia"}], how_known: "A Brazilian childhood. Held at 0.5."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1931-1966", certainty: 0.7, cites: [{source: S1, locator: "1931"}, {source: S1, locator: "1966"}], how_known: "From O pais do Carnaval to Dona Flor."}
  nominal_affiliations:
    - {value: "In 1992 he says he is not religious and has no religious feelings, and that he still holds the Candomble office of Oba.", certainty: 0.7, cites: [{source: S2, locator: "nao sou religioso"}], how_known: "(interview) El Pais."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The interview does not give a sentence of his on how science stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "(interview) He says he is not religious and has no religious feelings. He does not say there is no God, and he does not call himself an atheist in the interview opened. The code stays below the bar.", note: "ATHE was considered. The sentence is a denial of religious feeling, not a denial of God."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Against as a scored code: he says he is not religious. He does not say there is no God in the interview opened."}
    - {code: CHRIST, reason: "Against: he says he is not religious."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "(interview) He says he is not religious and has no religious feelings. That is not a sentence that there is no God, and it does not place a God. The Candomble office is a public honor he says he fulfills without religious feeling.", note: "The 1992 sentence is the evidence."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are novels. He is not a scientist under P30. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A stays below the bar, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "me han hecho Oba [sacerdote] del Candomble, que impone obligaciones religiosas que en mi caso resultan curiosas porque yo no soy religioso ni tengo sentimientos religiosos, pero recibi este honor de la gente de Bahia y cumplo escrupulosamente con ello."
      cites: [{source: S2, locator: "no soy religioso"}]
      date: "1992-08-10"
      context: "El Pais interview by Juan Cruz, published 10 August 1992. The interview is in Spanish."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "(interview) The newspaper page. Accents were not preserved in this ASCII rendering. A recording was not heard. The sentence does not deny God."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Brazilian, Bahian.", certainty: 0.7, cites: [{source: S2, locator: "bahiano"}], how_known: "El Pais. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1931-1966", certainty: 0.7, cites: [{source: S1, locator: "1931"}, {source: S1, locator: "1966"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 19, certainty: 0.7, cites: [{source: S1, locator: "1912"}, {source: S1, locator: "1931"}], how_known: "1931 minus 1912. CPDOC also says he was 19."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is below the bar. B is unknown.", certainty: 0.7, cites: [{source: S2, locator: "religioso"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The 1992 sentence is after the 1931-1966 span. P31: it counts unless a change is documented. No change on this point was documented in the pages used.", certainty: 0.7, cites: [{source: S2, locator: "no soy religioso"}], how_known: "(interview) P31."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The listed work is fiction. No geometric form of nature was read.", certainty: 0.5, cites: [{source: S1, locator: "romance"}], how_known: "CPDOC. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Amado"}], how_known: "The pages read. Lane B only."}
  circle_present: {value: "unclear", rationale: "He says he is not religious. He does not identify a God with the world, and he does not deny a God in the sentence used.", certainty: 0.5, cites: [{source: S2, locator: "religioso"}], how_known: "El Pais. Lane B only."}
  reading: "Lane B, as belief, not a finding. A novelist with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The novels are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "In 1992 he says he is not religious and has no religious feelings."
    cites: [{source: S2, locator: "no soy religioso"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his working years. CPDOC records political imprisonment, not a religious sanction."
  practice_gap:
    gap: mixed
    evidence: "He says he is not religious, and he also says he holds the Candomble office of Oba and fulfills its obligations."
    cites: [{source: S2, locator: "Oba"}]

institutions:
  - {value: "Universidade do Rio de Janeiro", role: "student", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Universidade do Rio de Janeiro"}], how_known: "CPDOC."}
  - {value: "Partido Comunista Brasileiro", role: "member, then deputy", kind: other, certainty: 0.7, cites: [{source: S1, locator: "PCB"}], how_known: "CPDOC."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 910"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth place differs between the farm and the civil register."
  open_questions:
    - "A sentence of his that there is no God. That could score A."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "CPDOC, Fundacao Getulio Vargas"
    citation: "CPDOC. Jorge Leal Amado de Faria. Born 10 August 1912 on the fazenda Auricidia, Ferradas, Itabuna, Bahia; civil register Ilheus. Father Joao Amado de Faria. Mother Eulalia Leal Amado. O pais do Carnaval, 1931. Gabriela, 1958. Dona Flor e seus dois maridos, 1966. Died Salvador, 5 August 2001. https://www.fgv.br/cpdoc/acervo/dicionarios/verbete-biografico/jorge-leal-amado-de-faria"
    url: "https://www.fgv.br/cpdoc/acervo/dicionarios/verbete-biografico/jorge-leal-amado-de-faria"
    accessed: 2026-12-26
    reliability_note: "A signed biographical dictionary entry. Used for the life and the books."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions, review]
  - id: S2
    type: secondary
    kind: other
    author: "Juan Cruz, El Pais"
    citation: "Cruz, Juan. No quiero liberarme de la vida, quiero vivir. El Pais, 10 August 1992. Interview with Jorge Amado. He says he is not religious and has no religious feelings, and that he was made Oba of Candomble. https://elpais.com/diario/1992/08/10/cultura/713397602_850215.html"
    url: "https://elpais.com/diario/1992/08/10/cultura/713397602_850215.html"
    accessed: 2026-12-26
    reliability_note: "A newspaper interview. Used for the religion sentence. Interview ceiling 0.7."
    source_quality: "newspaper interview"
    used_for: [basics, worldview, religion_conformity, heritage]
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

# Jorge Amado

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Jorge Amado was born on 10 August 1912 and died on 5 August 2001 [S1]. O pais do Carnaval appeared in 1931 [S1]. In 1992 he says he is not religious and has no religious feelings [S2]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Bahia, journalism, the Communist party, and the novels [S1].

## Contribution and impact

The span used is 1931-1966.

## Childhood and education

Ilheus, a Jesuit boarding school, and the law faculty [S1].

## Adult working worldview

He says he is not religious. That sentence does not deny God. A stays below the bar. He would not plot.

## Heritage (context only)

Brazilian and Bahian [S2].

## Timing

The age at the first lasting work is 19. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The listed work is fiction [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that there is no God.

## Research log

- 2026-12-26: Read the CPDOC entry and the 1992 El Pais interview.
