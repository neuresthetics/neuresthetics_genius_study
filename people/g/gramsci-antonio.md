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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the 15 June 1931 letter and read the 7 December 1931 letter to Iulca. The later letter says it seems the church itself implicitly understands that God is nothing other than a metaphor for people organized for mutual aid. That is a reading of the church's practice, hedged with 'pare', and it does not say where God is or that there is no God. Two private letters. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids article and the Stanford Encyclopedia. A stays below the bar: the 15 June 1931 letter to his mother says the only real paradise is a mother's heart, and it does not deny God. B UNKNOWN: no sentence on physical events was read. Would not plot. Draft, not reviewed."}

identity:
  id: gramsci-antonio
  display_name: "Antonio Gramsci"
  roster:
    canonical_name: "Antonio Gramsci"
    rank: 471
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: philosophy-political science
    field_bucket: philosophy
  full_name: {value: "Antonio Francesco Gramsci", certainty: 0.7, cites: [{source: S2, locator: "Antonio Francesco Gramsci"}], how_known: "The Stanford Encyclopedia. One source for the middle name."}
  native_name: {value: "Antonio Gramsci", certainty: 0.7, cites: [{source: S1, locator: "Antonio Gramsci"}], how_known: "The Britannica article."}
  aliases: []

basics:
  birth:
    date: {value: "1891-01-22", certainty: 0.5, cites: [{source: S2, locator: "22 January 1891"}], how_known: "The Stanford Encyclopedia gives 22 January 1891. The Britannica Kids article gives 23 January 1891. The two days cannot both be the birth day, so 0.5 (P25).", alternatives: [{value: "1891-01-23", note: "Britannica Kids.", cites: [{source: S1, locator: "Jan. 23, 1891"}]}]}
    place: {value: "Ales, Sardinia, Italy", modern_name: "Ales, Sardinia, Italy", polity_then: "Kingdom of Italy", certainty: 1.0, cites: [{source: S1, locator: "Ales, Sardinia"}, {source: S2, locator: "Ales, Sardinia"}], how_known: "Both sources."}
  death:
    date: {value: "1937-04-27", certainty: 1.0, cites: [{source: S1, locator: "April 27, 1937"}, {source: S2, locator: "27 April"}], how_known: "Both sources."}
    place: {value: "Rome", modern_name: "Rome, Italy", polity_then: "Kingdom of Italy", certainty: 0.7, cites: [{source: S1, locator: "Rome"}], how_known: "Britannica Kids. The Stanford Encyclopedia says he died in the early hours of 27 April and does not name the city in the sentence read. One source for the city."}
  first_lasting_contribution_year: {value: 1919, certainty: 0.5, cites: [{source: S1, locator: "May 1919"}], how_known: "L'Ordine Nuovo was founded in May 1919. The Prison Notebooks begin in 1929 and were published after his death. The year might be earlier if an earlier lasting piece is dated. Certainty 0.5."}
  era_bucket: {value: "1850 to 1949", certainty: 0.5, cites: [{source: S1, locator: "1919"}], how_known: "1919 falls in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 1.0, cites: [{source: S1, locator: "Italy"}, {source: S2, locator: "Italy"}], how_known: "Italy is Southern Europe in the region list."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Turin"}, {source: S1, locator: "Rome"}], how_known: "Turin, then prison in Italy, then Rome. Italy is Southern Europe. The Soviet years were not the later base."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "he"}], how_known: "The Stanford Encyclopedia. One source."}
  languages_of_work: {value: [Italian], certainty: 0.7, cites: [{source: S3, locator: "the letter"}], how_known: "The prison letter read is Italian."}
  occupations: {value: ["journalist", "political theorist", "party leader"], certainty: 0.7, cites: [{source: S1, locator: "founder of the Italian Communist Party"}], how_known: "The Britannica article."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_early
  fields: {value: ["political theory", "hegemony"], certainty: 0.7, cites: [{source: S1, locator: "1919"}, {source: S2, locator: "1929"}], how_known: "From L'Ordine Nuovo in 1919 to the notebooks that begin in 1929. The coarse band is 20c_early. The notebooks were published after his death."}
  lasting_original_contributions:
    - {value: "L'Ordine Nuovo, and the factory-council work", year: 1919, kind: work, lasting: "The Britannica article treats the paper and the councils as the work of 1919 and 1920.", certainty: 0.7, cites: [{source: S1, locator: "May 1919"}], how_known: "The article. The paper was not opened for a God sentence."}
    - {value: "Prison Notebooks, begun 8 February 1929", year: 1929, kind: work, lasting: "The Stanford Encyclopedia says the notebooks account for his later recognition. They were published in full in 1975.", certainty: 0.7, cites: [{source: S2, locator: "8 February 1929"}], how_known: "The Stanford Encyclopedia. The notebooks were not opened for a God sentence in this pass."}
  evidence_of_impact:
    - {value: "The Britannica article says many of his propositions became a fundamental part of Western Marxist thought.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "Western Marxist thought"}], how_known: "The article."}
  major_works:
    - {value: "L'Ordine Nuovo", year: 1919, kind: other, certainty: 0.7, cites: [{source: S1, locator: "1919"}], how_known: "The article. Not opened."}
    - {value: "Quaderni del carcere", year: 1929, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1929"}], how_known: "The notebooks begin in 1929. The full publication is 1975, after his death."}
    - {value: "Lettere dal carcere", year: 1947, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1947"}], how_known: "Published after his death. The 1931 letter was read in a web transcription."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The notebooks and the concept of hegemony are lasting original work.", certainty: 0.7, cites: [{source: S2, locator: "hegemony"}], how_known: "The Stanford Encyclopedia."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The 1931 letter treats the mother's religious opinions as hers. It does not describe the childhood household church."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated in the pages read."}
  parents_and_household:
    - {value: "Mother, Giuseppina Marcias. Father, Francesco Gramsci.", name: "Giuseppina Marcias", role: mother, certainty: 0.7, cites: [{source: S2, locator: "Giuseppina"}, {source: S3, locator: "Carissima mamma"}], how_known: "The Stanford Encyclopedia names the parents. The letter is addressed to his mother."}
  household_circumstances: {value: "The Stanford Encyclopedia says he was the fifth of seven children, and that the family moved near Cagliari in 1897. In infancy he developed Pott's disease.", certainty: 0.7, cites: [{source: S2, locator: "fifth of seven"}], how_known: "The Stanford Encyclopedia."}
  schooling:
    - {value: "University of Turin, from 1911.", stage: university, years: "from 1911", certainty: 0.7, cites: [{source: S1, locator: "1911"}], how_known: "The Britannica article."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Sardinia is the birthplace. The childhood languages were not named in the pages read."}
  notable_events:
    - {value: "Pott's disease in infancy, with a lasting spinal deformity.", certainty: 0.7, cites: [{source: S2, locator: "Pott's Disease"}], how_known: "The Stanford Encyclopedia."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1919-1935", certainty: 0.5, cites: [{source: S1, locator: "1919"}, {source: S2, locator: "1935"}], how_known: "From L'Ordine Nuovo to the years the Stanford Encyclopedia says the writing became mostly correspondence. He died in 1937. The end may be early."}
  nominal_affiliations:
    - {value: "Joined the Socialist Party in 1914. Led the walkout that founded the Italian Communist Party in 1921.", certainty: 0.7, cites: [{source: S1, locator: "1914"}, {source: S1, locator: "1921"}], how_known: "The Britannica article. Party membership is not a worldview code."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The letter to his mother is about paradise, hell, and the soul. It does not say how science stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The June letter says questions of the soul, immortality, paradise, and hell are a way of seeing that actions pass from one generation to the next. The December letter says it seems the church implicitly understands God as a metaphor for mutual aid. Neither letter says there is no God. The notebooks were not opened for a sentence of his on God. ATHE is the candidate. It is not scored from these letters.", note: "Two private letters, published after his death."}
  secondary_system: {value: UNKNOWN, how_known: "No second system scored."}
  candidate_codes_considered:
    - {code: ATHE, reason: "The June letter relocates paradise to a mother's heart. The December letter says it seems the church treats God as a metaphor. Neither letter is a first-person denial of God. Not scored."}
    - {code: CHRIST, reason: "Against as the working code: he tells his mother he does not want to offend her religious opinions, and he does not share them in the letter."}
    - {code: ATHE, reason: "A Marxist political identity is not itself a worldview code in this study. The letter is the text used, and it does not deny God."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The June letter says the only real paradise is a mother's heart. The December letter says it seems the church implicitly understands God as a metaphor for mutual aid. Neither letter says where God is, or that there is no God. Two private letters, published after his death.", note: "The metaphor sentence is about the church's practice, and it is hedged."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). The letter and the life pages do not say whether physical events have exceptions. The notebooks were not opened for such a sentence."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "The letter says every action is passed on according to its value of good or evil, from father to son. That is a this-world passing on, not a stated judgment after death. One private letter. Not scored.", note: "The letter is the evidence, and it is one document."}
    D_authority: {value: UNKNOWN, how_known: "The letter does not rank revelation against observation."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19). A is below the bar as well.", note: "He would not plot."}
  statements:
    - text: "Se ci pensi bene tutte le quistioni dell'anima e dell'immortalità dell'anima e del paradiso e dell'inferno non sono poi in fondo che un modo di vedere questo semplice fatto: che ogni nostra azione si trasmette negli altri secondo il suo valore, di bene e di male, passa di padre in figlio, da una generazione all'altra in un movimento perpetuo. [...] tu sei già da allora, nell'unico paradiso reale che esista, che per una madre penso sia il cuore dei propri figli."
      cites: [{source: S3, locator: "15 giugno 1931"}]
      date: "1931-06-15"
      context: "Letter to his mother, from Turi, 15 June 1931. He has just recalled her correcting his spelling. He then says she should not think he wants to offend her religious opinions."
      axes: [A_locus, C_ledger]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read in a web transcription of Lettere dal carcere. The scholarly edition was not opened. Not used to score an axis."
    - text: "Pare dunque che la chiesa stessa implicitamente intenda che dio non è altro che una metafora per indicare l'insieme degli uomini organizzati per il mutuo aiuto."
      cites: [{source: S5, locator: "metafora"}]
      date: "1931-12-07"
      context: "Letter to Iulca, from Turi, 7 December 1931. He has used the church as an example of solidarity: the church does not trust belief in God alone, and it builds human institutions to help the afflicted."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Read in a web transcription. The scholarly edition was not opened. The sentence is what the church seems to understand, not a first-person denial. Not used to score A."
  changes_over_life: []
  coder_notes: "Coder's call: A, the code, and C stay below the bar. The paradise sentence is not a denial of God. The metaphor sentence is a hedged reading of the church. B is UNKNOWN. He would not plot. The notebooks were not opened. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The Stanford Encyclopedia says the family was of Albanian descent.", certainty: 0.7, cites: [{source: S2, locator: "Albanian descent"}], how_known: "The Stanford Encyclopedia. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1919-1935", certainty: 0.5, cites: [{source: S1, locator: "1919"}, {source: S2, locator: "1935"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 28, certainty: 0.5, cites: [{source: S2, locator: "1891"}, {source: S1, locator: "1919"}], how_known: "1919 minus 1891, no month adjustment (P30). The first year might be earlier."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No axis is scored.", certainty: 0.7, cites: [{source: S3, locator: "1931"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The 1931 letter is inside the span used. The notebooks were not opened.", certainty: 0.5, cites: [{source: S3, locator: "1931"}], how_known: "The notebooks not read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is political theory and history, not a formal system of definition and consequence.", certainty: 0.7, cites: [{source: S2, locator: "hegemony"}], how_known: "The Stanford Encyclopedia. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S1, locator: "Turin"}], how_known: "The university is adulthood. A geometric form is not dated."}
  circle_present: {value: "unclear", rationale: "The letter relocates paradise. It does not identify a God with the world, and it does not deny one.", certainty: 0.5, cites: [{source: S3, locator: "paradiso"}], how_known: "The letter. Lane B only."}
  reading: "Lane B, as belief, not a finding. A letter that relocates paradise, with the axes unscored, is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The letter is Lane A only as a reason the axes stay unscored."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The letter distinguishes his view from his mother's religious opinions. It does not name his own affiliation. The notebooks were not opened."
  conformity_pressure:
    level: unknown
    evidence: "The pages read document fascist imprisonment for politics. They do not document a sanction for religious dissent as such."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "University of Turin", role: "student from 1911", kind: university, years: "from 1911", certainty: 0.7, cites: [{source: S1, locator: "1911"}], how_known: "The Britannica article."}
  - {value: "L'Ordine Nuovo", role: "founder, May 1919", kind: other, years: "1919", certainty: 0.7, cites: [{source: S1, locator: "May 1919"}], how_known: "The article."}
  - {value: "Italian Communist Party", role: "head from April 1924", kind: other, years: "from 1924", certainty: 0.7, cites: [{source: S1, locator: "April 1924"}], how_known: "The article."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 471"}], how_known: "The study roster."}
  controversies:
    - {value: "The birth day. Stanford gives 22 January 1891. Britannica Kids gives 23 January 1891.", certainty: 0.5, cites: [{source: S2, locator: "22 January"}, {source: S1, locator: "Jan. 23"}], how_known: "Named on the birth date."}
  data_quality_flags:
    - "Birth day disputed. Certainty 0.5."
    - "The 1931 letters were read in a web transcription. The scholarly edition was not opened."
    - "The Prison Notebooks were not opened."
    - "The party work is Marxist. That identity is not a system code in systems/. The worldview code stays below the bar."
  open_questions:
    - "Open the Prison Notebooks for a sentence on God or on how events run."
    - "Open the scholarly edition of the 15 June 1931 letter and the 7 December 1931 letter."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Britannica Kids"
    citation: "Britannica Kids, Scholars. 'Antonio Gramsci.' Born 23 January 1891, Ales. Died 27 April 1937, Rome. L'Ordine Nuovo, May 1919. Arrested 1926. https://kids.britannica.com/scholars/article/Antonio-Gramsci/37641"
    url: "https://kids.britannica.com/scholars/article/Antonio-Gramsci/37641"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. The birth day differs from the Stanford Encyclopedia. Used for the life, with the day held at 0.5."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Stanford Encyclopedia of Philosophy"
    citation: "Stanford Encyclopedia of Philosophy. 'Antonio Gramsci.' Born 22 January 1891, Ales. Notebooks begin 8 February 1929. Died 27 April 1937. https://plato.stanford.edu/entries/gramsci/"
    url: "https://plato.stanford.edu/entries/gramsci/"
    accessed: 2026-12-26
    reliability_note: "A signed encyclopedia entry. Used for the birth day as one side of the dispute, the family, and the notebooks."
    source_quality: "reference entry"
    used_for: [identity, basics, childhood, contribution, heritage, timing]
  - id: S3
    type: primary
    kind: letter
    author: "Antonio Gramsci"
    year: 1931
    citation: "Gramsci, Antonio. Letter to his mother, Turi, 15 June 1931. Web transcription of Lettere dal carcere. https://www.abruzzoinmostra.it/letteratura/gramsci_03/lettere-dal-carcere-di-antonio-gramsci-pagt0406.htm"
    url: "https://www.abruzzoinmostra.it/letteratura/gramsci_03/lettere-dal-carcere-di-antonio-gramsci-pagt0406.htm"
    accessed: 2026-12-26
    reliability_note: "A web transcription of the prison letters. The scholarly edition was not opened. One private letter. Not used to score an axis."
    source_quality: "unofficial web copy"
    used_for: [worldview, childhood]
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
    kind: letter
    author: "Antonio Gramsci"
    year: 1931
    citation: "Gramsci, Antonio. Letter to Iulca, Turi, 7 December 1931. Web transcription of Lettere dal carcere. http://www.abruzzoinmostra.it/letteratura/gramsci_03/lettere-dal-carcere-di-antonio-gramsci-pagt0492.htm and pagt0493.htm"
    url: "http://www.abruzzoinmostra.it/letteratura/gramsci_03/lettere-dal-carcere-di-antonio-gramsci-pagt0493.htm"
    accessed: 2026-12-31
    reliability_note: "A web transcription of the prison letters. The scholarly edition was not opened. Used as a check. Not used to score an axis."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Antonio Gramsci

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Antonio Gramsci was born at Ales, Sardinia, in January 1891. The Stanford Encyclopedia gives 22 January. Britannica Kids gives 23 January [S2] [S1]. He died in Rome on 27 April 1937 [S1] [S2]. In a letter of 15 June 1931 he tells his mother that the only real paradise is a mother's heart [S3]. In a letter of 7 December 1931 he says it seems the church understands God as a metaphor for mutual aid [S5]. Neither sentence denies God. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Turin, the Socialist Party, the Communist Party, and prison from 1926 [S1]. The notebooks begin in 1929 [S2].

## Contribution and impact

The span used is 1919 to 1935. The coarse band is 20c_early. The notebooks were published after his death [S1].

## Childhood and education

Ales, then Turin from 1911 [S1] [S2]. The childhood church was not stated.

## Adult working worldview

The June letter relocates paradise and immortality to the passing on of actions [S3]. The December letter reads the church as treating God as a metaphor [S5]. Neither says there is no God. A stays below the bar. No sentence on physical events was read. B is unknown. He would not plot.

## Heritage (context only)

Albanian descent, on the Stanford account [S2]. That does not set the code.

## Timing

He was 28 in 1919 if that year holds. No axis is scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is political theory [S2]. No circle was scored. Belief, not a finding.

## Open questions

The Prison Notebooks. The scholarly edition of the letter.

## Research log

- 2026-12-26: Read the Britannica Kids article, the Stanford Encyclopedia entry, and a web transcription of the letter of 15 June 1931. The notebooks and the scholarly letter edition were not opened.
- 2026-12-31: Re-read the June letter and read the 7 December 1931 letter. The metaphor sentence is hedged and is about the church. A stays below the bar.
