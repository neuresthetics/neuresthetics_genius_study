---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-31)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-31
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article. The Weber interview treats religion as a systematic answer to the question of life and death, and does not place or deny God. An unofficial extract of Pascalian Meditations refuses to replace a creator God with a transcendental subject. A stays BELOW_THRESHOLD. B stays UNKNOWN. Would not plot. Draft, not reviewed."}

identity:
  id: bourdieu-pierre
  display_name: "Pierre Bourdieu"
  roster:
    canonical_name: "Pierre Bourdieu"
    rank: 373
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: sociology
    field_bucket: "social science"
  full_name: {value: "Pierre Bourdieu", certainty: 0.7, cites: [{source: S1, locator: "Pierre Bourdieu"}], how_known: "The Britannica Kids scholars article. One source."}
  native_name: {value: "Pierre Bourdieu", certainty: 0.7, cites: [{source: S1, locator: "Pierre Bourdieu"}], how_known: "The French form is the roster name."}
  aliases:
    - {name: "Pierre-Bourdieu", kind: "roster alias"}

basics:
  birth:
    date: {value: "1930-08-01", certainty: 0.7, cites: [{source: S1, locator: "born August 1, 1930"}], how_known: "Britannica. One source."}
    place: {value: "Denguin, France", modern_name: "Denguin, France", polity_then: "French Third Republic", certainty: 0.7, cites: [{source: S1, locator: "Denguin, France"}], how_known: "Britannica. One source."}
  death:
    date: {value: "2002-01-23", certainty: 0.7, cites: [{source: S1, locator: "died January 23, 2002"}], how_known: "Britannica. One source."}
    place: {value: "Paris", modern_name: "Paris, France", polity_then: "French Republic", certainty: 0.7, cites: [{source: S1, locator: "Paris"}], how_known: "Britannica. One source."}
  first_lasting_contribution_year: {value: 1958, certainty: 0.7, cites: [{source: S1, locator: "Sociologie de l'Algérie (1958)"}], how_known: "Britannica: Sociologie de l'Algérie (1958) established his reputation. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "Derived from first_lasting_contribution_year (1958) under P2. An edge year goes to the later bucket."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Denguin, France"}], how_known: "France is Western Europe in regions.csv."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Collège de France"}], how_known: "The main career after Algeria was in France. The Algerian years are noted and do not move the region of the lasting work."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Britannica uses he."}
  languages_of_work: {value: [French], certainty: 0.7, cites: [{source: S1, locator: "La Distinction"}], how_known: "The named books are French titles."}
  occupations: {value: ["sociologist", "teacher"], certainty: 0.7, cites: [{source: S1, locator: "French sociologist"}], how_known: "Britannica."}

contribution:
  primary_domain: sociology
  era_bucket: 20c_late
  fields: {value: ["sociology", "anthropology"], certainty: 0.7, cites: [{source: S1, locator: "habitus"}, {source: S1, locator: "Kabyle"}], how_known: "Britannica. The dated window runs from 1958 to the last named book in 1996, and the Collège de France chair from 1981. Most of the window is before 2000, so the coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Sociologie de l'Algérie", year: 1958, kind: work, lasting: "Britannica says the book established his reputation.", certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "Britannica. One source."}
    - {value: "Outline of a Theory of Practice, and the concept of habitus", year: 1972, kind: work, lasting: "Britannica: habitus was influential in the humanities and social sciences. The French title is Esquisse d'une théorie de la pratique.", certainty: 0.7, cites: [{source: S1, locator: "habitus; 1972"}], how_known: "Britannica."}
    - {value: "Distinction", year: 1979, kind: work, lasting: "Britannica calls it his best-known work, on taste, class, and cultural capital.", certainty: 0.7, cites: [{source: S1, locator: "La Distinction (1979)"}], how_known: "Britannica."}
  evidence_of_impact:
    - {value: "Britannica says the concept of habitus was influential in recent humanities and social sciences.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "habitus"}], how_known: "Britannica."}
  major_works:
    - {value: "Distinction", year: 1979, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1979"}], how_known: "Britannica."}
    - {value: "Pascalian Meditations", year: 1997, kind: book, certainty: 0.5, cites: [{source: S3, locator: "Méditations pascaliennes"}], how_known: "The year 1997 is on the unofficial extract's framing and on a university catalogue note that was not used as a cite. Held at 0.5. The book was not opened in a printed edition."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Habitus, cultural capital, and Distinction are lasting original work in sociology.", certainty: 0.7, cites: [{source: S1, locator: "habitus"}], how_known: "Britannica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Britannica says a working-class family and does not name a religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: "A working-class family in southern France.", certainty: 0.7, cites: [{source: S1, locator: "working-class family"}], how_known: "Britannica. The parents are not named."}
  schooling:
    - {value: "Secondary school in Pau, then a school in Paris, then the École Normale Supérieure, where he studied philosophy under Louis Althusser.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "École Normal Supérieure"}], how_known: "Britannica. The spelling on the page is École Normal Supérieure."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated. The adult work is in French."}
  notable_events:
    - {value: "Drafted, and sent to Algeria in 1955.", certainty: 0.7, cites: [{source: S1, locator: "1955"}], how_known: "Britannica."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1958-1996", certainty: 0.7, cites: [{source: S1, locator: "1958; Sur la télévision (1996)"}], how_known: "Same span as timing.major_work_period. From Sociologie de l'Algérie to On Television, the last named book on the Britannica page. Pascalian Meditations (1997) is noted and was not used to extend the span, because the year rests on a weaker source."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "Religion is treated as a social answer to the question of life and death. The interview does not say how science stands to a God he affirms or denies.", certainty: 0.5, cites: [{source: S2, locator: "systematic answer to the question of life and death"}], how_known: "(interview) The 1999 conversation, read in Susen's English of the accepted manuscript. One interview. The sentence adopts Weber's definition. It does not place God."}
  primary_system: {value: UNKNOWN, how_known: "No sentence read says atheist, agnostic, or a named creed in his own voice. A scholar's adjective is not enough. The Weber interview analyses religion. The unofficial Pascal extract refuses a philosophical substitute for a creator God and does not confess or deny God."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Lead only if a first-person denial of God is found. Not scored: the pages read do not contain that denial."}
    - {code: AGNOS, reason: "Not stated."}
    - {code: SECHUM, reason: "Not stated as a public humanist identity."}
    - {code: CHRIST, reason: "Not stated. Childhood religion was not named."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The Weber interview defines religion and does not say where God is, or that there is no God. The unofficial Pascal extract says the task is to refuse to replace the creator God of eternal truths and values with a creative Subject, and to give back to history and society what had been given to a transcendence. That refuses a philosophical substitute. It does not say there is no God, and it does not place God. P20: an unsettled locus stays below the bar. A scholar's 'atheist' was not used.", note: "The Weber sentence and the Pascal extract were the passages checked.", alternatives: [{value: 4, note: "If the refusal of a creator God and of transcendence is a denial that God exists, A is 4. The extract does not say there is no God.", cites: [{source: S3, locator: "Dieu créateur"}]}]}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist under P30: the lasting work is sociology, not a theory of physical or natural systems. The pages read do not say whether physical events have exceptions."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was scored."}
    D_authority: {value: UNKNOWN, how_known: "The pages read do not rank revelation against observation."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, which takes precedence (P19). A is below the bar.", note: "He would not plot."}
  statements:
    - text: "I am satisfied with the Weberian definition: religion is a systematic answer to the question of life and death. Actually, this is a beautiful definition."
      cites: [{source: S2, locator: "systematic answer"}]
      date: "1999"
      context: "Conversation with Franz Schultheis and Andreas Pfeuffer in Paris, spring 1999. English by Simon Susen, accepted manuscript."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "scholarly edition"
      verified_on: 2026-12-31
      note: "(interview) The English is a translation of the conversation. It does not place or deny God."
    - text: "C'est refuser de remplacer le Dieu créateur des « vérités et des valeurs éternelles » par le Sujet créateur et rendre à l'histoire, et à la société, ce que l'on a donné à une transcendance ou à un sujet transcendantal."
      cites: [{source: S3, locator: "L'anamnèse de l'origine"}]
      date: "1997"
      context: "Pascalian Meditations, the section on the anamnesis of the origin, as printed in an unofficial extract. The published book was not opened."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Unofficial extract. Not used to score A. One TODO: check the sentence against a printed edition of Méditations pascaliennes."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. Prefer UNKNOWN or BELOW_THRESHOLD over a guessed atheism. B stays unknown. He would not plot. The Pascal extract is unofficial and was not used to score."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "French, of southern France.", certainty: 0.7, cites: [{source: S1, locator: "southern France"}], how_known: "Britannica. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1958-1996", certainty: 0.7, cites: [{source: S1, locator: "1958; 1996"}], how_known: "From the Algeria book to On Television."}
  age_at_first_lasting_contribution: {value: 28, certainty: 0.7, cites: [{source: S1, locator: "1930; 1958"}], how_known: "1958 minus 1930."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are not scored.", certainty: 0.7, cites: [{source: S1, locator: "sociologist"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No sentence read places or denies God."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The listed work is sociology. No sentence read treats nature as a geometric order.", certainty: 0.5, cites: [{source: S1, locator: "sociology"}], how_known: "Britannica. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "philosophy"}], how_known: "Philosophy at the École Normale is named. A geometric form is not."}
  circle_present: {value: "unclear", rationale: "No sentence read identifies a God with the world, or denies one.", certainty: 0.5, cites: [{source: S2, locator: "religion"}], how_known: "The interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. An unscored locus is not a completed case. The fear hypothesis is not applied."
  notes: "The sociology is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation in his own words. A scholar's atheist label was not used."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "University of Algiers", role: "lecturer and researcher", years: "1958-1960", kind: university, certainty: 0.7, cites: [{source: S1, locator: "University of Algiers"}], how_known: "Britannica."}
  - {value: "École Pratique des Hautes Études", role: "teacher", years: "from 1964", kind: university, certainty: 0.7, cites: [{source: S1, locator: "1964"}], how_known: "Britannica."}
  - {value: "Collège de France", role: "chair of sociology", years: "from 1981", kind: university, certainty: 0.7, cites: [{source: S1, locator: "1981"}], how_known: "Britannica."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 373"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life dates rest on Britannica only."
    - "The Pascalian Meditations sentence was read in an unofficial extract, not in a printed edition."
    - "Britannica spells the school École Normal Supérieure."
  open_questions:
    - "A printed-page check of Méditations pascaliennes on the creator God."
    - "A first-person sentence that places God or says there is no God."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica, Britannica Kids scholars"
    citation: "Pierre Bourdieu. Britannica Kids scholars article. Born 1 August 1930, Denguin. Died 23 January 2002, Paris. Sociologie de l'Algérie, 1958. Distinction, 1979. Collège de France, 1981. https://kids.britannica.com/scholars/article/Pierre-Bourdieu/444140"
    url: "https://kids.britannica.com/scholars/article/Pierre-Bourdieu/444140"
    accessed: 2026-12-31
    reliability_note: "A Britannica reference article. Used for the life, the books, and the posts. The body was read."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, heritage]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Pierre Bourdieu, with Franz Schultheis and Andreas Pfeuffer, translated by Simon Susen"
    year: 2011
    citation: "Bourdieu, Pierre, Franz Schultheis, and Andreas Pfeuffer. With Weber against Weber: In Conversation with Pierre Bourdieu. Translated by Simon Susen. Accepted manuscript, City Research Online. Conversation in Paris, spring 1999. Religion as a systematic answer to the question of life and death. https://openaccess.city.ac.uk/id/eprint/18955/1/3.%20CRO%20%28Accepted%20Version%29%20P.%20Bourdieu%2C%20F.%20Schultheis%2C%20A.%20Pfeuffer%20%282011%29%20%E2%80%98With%20Weber%20Against%20Weber.%20In%20Conv%20with%20PB%E2%80%99.pdf"
    url: "https://openaccess.city.ac.uk/id/eprint/18955/1/3.%20CRO%20%28Accepted%20Version%29%20P.%20Bourdieu%2C%20F.%20Schultheis%2C%20A.%20Pfeuffer%20%282011%29%20%E2%80%98With%20Weber%20Against%20Weber.%20In%20Conv%20with%20PB%E2%80%99.pdf"
    accessed: 2026-12-31
    reliability_note: "An accepted manuscript of a translated interview. Used for the Weber definition. It does not place or deny God."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Pierre Bourdieu"
    year: 1997
    citation: "Bourdieu, Pierre. Méditations pascaliennes. Unofficial extract, 'Méditations pascaliennes sans notes.' The sentence refusing to replace the creator God with a creative Subject. https://www.psychaanalyse.com/pdf/BOURDIEU_MEDITATIONS_PASCALIENNES_SANS_NOTE_26PAGES.pdf"
    url: "https://www.psychaanalyse.com/pdf/BOURDIEU_MEDITATIONS_PASCALIENNES_SANS_NOTE_26PAGES.pdf"
    accessed: 2026-12-31
    reliability_note: "An unofficial extract, mixed with notes. Not used to score an axis. One TODO: check the sentence against a printed edition."
    source_quality: "unofficial web copy"
    used_for: [worldview]
  - id: S4
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-31
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Pierre Bourdieu

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Pierre Bourdieu was born on 1 August 1930 at Denguin and died on 23 January 2002 in Paris [S1]. Habitus, cultural capital, and Distinction are the lasting sociology [S1]. The 1999 interview adopts Weber's definition of religion and does not place or deny God [S2]. A stays below the bar. B stays unknown. He would not plot. The chart image was not redrawn.

## Life and work

Pau, Paris, Algeria, then the École Pratique des Hautes Études and the Collège de France [S1].

## Contribution and impact

The span used is 1958 to 1996. The coarse band is 20c_late.

## Childhood and education

A working-class family in southern France. Philosophy at the École Normale [S1].

## Adult working worldview

No sentence read places God or says there is no God [S2][S3]. A stays below the bar. B stays unknown. He would not plot.

## Heritage (context only)

French, of southern France [S1]. Context only.

## Timing

He was 28 in 1958 [S1].

## Lane B notes (labeled belief model)

The listed work is sociology [S1]. No circle was scored. Belief, not a finding.

## Open questions

A printed check of Pascalian Meditations. A first-person sentence on God.

## Research log

- 2026-12-31: Read the Britannica Kids scholars article, the Weber interview in Susen's English, and an unofficial extract of Pascalian Meditations. A stays below the bar. B stays unknown.
