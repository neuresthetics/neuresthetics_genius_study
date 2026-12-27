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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the College de France, the Guardian obituary, and the INA interview. A BELOW_THRESHOLD: he says he is Catholic, and that sentence does not place God. B UNKNOWN: the listed work is history, including a history of climate. Would not plot. Draft, not reviewed."}

identity:
  id: ladurie-emmanuel-le-roy
  display_name: "Emmanuel Le Roy Ladurie"
  roster:
    canonical_name: "Emmanuel Le Roy Ladurie"
    rank: 651
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: history
    field_bucket: history
  full_name: {value: "Emmanuel Le Roy Ladurie", certainty: 1.0, cites: [{source: S1, locator: "Emmanuel Le Roy Ladurie"}, {source: S2, locator: "Emmanuel Le Roy Ladurie"}], how_known: "The College de France and the Guardian agree. The Library of Congress gives the fuller name Emmanuel Bernard."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases:
    - {name: "Emmanuel Bernard Le Roy Ladurie", kind: other, cites: [{source: S2, locator: "Emmanuel Bernard Le Roy Ladurie"}, {source: S4, locator: "Emmanuel Bernard"}]}

basics:
  birth:
    date: {value: "1929-07-19", certainty: 1.0, cites: [{source: S1, locator: "July 19, 1929"}, {source: S2, locator: "July 19 1929"}, {source: S4, locator: "1929-07-19"}], how_known: "The College de France, the Guardian, and the Library of Congress agree."}
    place: {value: "Les Moutiers-en-Cinglais, Calvados", modern_name: "Les Moutiers-en-Cinglais, France", polity_then: "France", certainty: 1.0, cites: [{source: S1, locator: "Les Moutiers-en-Cinglais"}, {source: S2, locator: "Les Moutiers-en-Cinglais"}], how_known: "The College de France and the Guardian agree. The Library of Congress writes Moutiers-en-Cinglais."}
  death:
    date: {value: "2023-11-22", certainty: 1.0, cites: [{source: S1, locator: "November 22, 2023"}, {source: S2, locator: "22 November 2023"}, {source: S4, locator: "2023-11-22"}], how_known: "The College de France, the Guardian, and the Library of Congress agree."}
    place: {value: "Paris", modern_name: "Paris, France", certainty: 0.7, cites: [{source: S4, locator: "Paris"}], how_known: "The Library of Congress, citing the Washington Post obituary. One source. The Guardian does not name the place of death in the text opened."}
  first_lasting_contribution_year: {value: 1966, certainty: 0.7, cites: [{source: S2, locator: "1966"}], how_known: "Les Paysans de Languedoc, 1966. The Guardian. One source. The book was not opened. The INA biography lists Histoire du Languedoc, 1962. That book was not treated as the first lasting work."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1966"}], how_known: "1966 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "Calvados"}, {source: S2, locator: "Normandy"}], how_known: "France is Western Europe in regions.csv."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "College de France"}], how_known: "The long post is at the College de France. France is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "He"}], how_known: "The Guardian uses he."}
  languages_of_work: {value: [French], certainty: 0.5, cites: [{source: S2, locator: "Montaillou, Village Occitan"}], how_known: "The books named are in French. Held at 0.5."}
  occupations: {value: ["historian"], certainty: 0.7, cites: [{source: S1, locator: "History of Modern Civilization"}], how_known: "The College de France."}

contribution:
  primary_domain: history
  era_bucket: 20c_late
  fields: {value: ["rural history", "historical anthropology", "climate history"], certainty: 0.7, cites: [{source: S2, locator: "1966"}, {source: S2, locator: "1975"}], how_known: "From Les Paysans de Languedoc to Montaillou. The window 1966-1975 sits in 20c_late."}
  lasting_original_contributions:
    - {value: "Les Paysans de Languedoc", year: 1966, kind: work, lasting: "The Guardian calls it his thesis, published in 1966.", certainty: 0.7, cites: [{source: S2, locator: "1966"}], how_known: "The Guardian. The book was not opened."}
    - {value: "Histoire du climat depuis l'an mil", year: 1967, kind: work, lasting: "The Guardian records a 1967 study of the climate. The INA biography lists Histoire du climat depuis l'an mil, Paris, 1967.", certainty: 0.5, cites: [{source: S2, locator: "1967"}, {source: S3, locator: "Histoire du climat depuis l'an mil, Paris, 1967"}], how_known: "The Guardian and the INA biography. The INA page also says 1983 in a later biographical paragraph. Held at 0.5.", alternatives: [{value: 1983, cites: [{source: S3, locator: "Histoire du climat depuis l'an mil (1983)"}], note: "A later paragraph on the same INA page."}]}
    - {value: "Montaillou, village occitan de 1294 a 1324", year: 1975, kind: work, lasting: "The Guardian and the College de France treat Montaillou as the book that carried his work to a wide public.", certainty: 1.0, cites: [{source: S2, locator: "1975"}, {source: S3, locator: "1975"}], how_known: "The Guardian and the INA biography. The book was not opened."}
  evidence_of_impact:
    - {value: "Chair of the History of Modern Civilization at the College de France, 1973-1999. Administrator of the Bibliotheque Nationale, 1987-1994.", kind: other, certainty: 1.0, cites: [{source: S1, locator: "1973"}, {source: S2, locator: "College de France"}], how_known: "The College de France and the Guardian."}
  major_works:
    - {value: "Les Paysans de Languedoc", year: 1966, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1966"}], how_known: "The Guardian."}
    - {value: "Montaillou, village occitan", year: 1975, kind: book, certainty: 1.0, cites: [{source: S2, locator: "1975"}, {source: S3, locator: "1975"}], how_known: "The Guardian and the INA biography."}
  honours:
    - {value: "Member of the Academie des Sciences Morales et Politiques.", certainty: 0.7, cites: [{source: S1, locator: "Academy of Moral and Political Sciences"}], how_known: "The College de France."}
  definition_fit: {value: "clearly meets", rationale: "Les Paysans de Languedoc and Montaillou are lasting original work in history.", certainty: 0.7, cites: [{source: S2, locator: "bestseller"}], how_known: "The Guardian."}

childhood:
  family_religion: {value: "The Guardian says the family milieu was Catholic. In the INA interview he calls the natal village rather right-wing and Catholic.", certainty: 0.7, cites: [{source: S2, locator: "Jacques Le Roy Ladurie"}, {source: S3, locator: "catholique"}], how_known: "The Guardian and the INA interview. The Guardian does not use the word Catholic for the household in the paragraph opened. The INA sentence is his."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father Jacques Le Roy Ladurie, a farmer and agriculture minister in the Vichy government, who then joined the Resistance.", role: father, certainty: 0.7, cites: [{source: S2, locator: "Jacques Le Roy Ladurie"}], how_known: "The Guardian."}
    - {value: "Mother Leontine, nee Dauger.", role: mother, certainty: 0.7, cites: [{source: S2, locator: "Leontine (nee Dauger)"}], how_known: "The Guardian."}
  household_circumstances: {value: UNKNOWN, how_known: "The pages name the parents and the Norman birthplace. They do not describe the household further."}
  schooling:
    - {value: "Lycee in Caen, then Henri-IV in Paris, then the Ecole Normale Superieure.", stage: university, certainty: 0.7, cites: [{source: S2, locator: "Ecole Normale Superieure"}], how_known: "The Guardian. The College de France also records him as a former student of the Ecole normale superieure."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [French], certainty: 0.5, cites: [{source: S2, locator: "Normandy"}], how_known: "A French childhood. Held at 0.5."}
  notable_events:
    - {value: "The Guardian says that in 1945, aged 16, he joined the French Communist party, and that he left in 1956.", certainty: 0.7, cites: [{source: S2, locator: "1956"}], how_known: "The Guardian. In the INA interview he describes five or six years in the party. The years are not identical."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1966-1975", certainty: 0.7, cites: [{source: S2, locator: "1966"}, {source: S2, locator: "1975"}], how_known: "From Les Paysans de Languedoc to Montaillou."}
  nominal_affiliations:
    - {value: "In the INA interview he says he is tala, and therefore Catholic, even if he could stray for a time.", certainty: 0.7, cites: [{source: S3, locator: "je suis catholique"}], how_known: "(interview) The INA transcript."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how science stands to religion. The climate book is a history."}
  primary_system: {value: CHRIST, basis: recorded_interview, certainty: 0.7, cites: [{source: S3, locator: "je suis catholique"}], how_known: "(interview) He says he is Catholic. P8 ceiling 0.7. The interview date was not on the chapter page opened. P31: evidence from any adult year counts unless a change is documented.", alternatives: []}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "His own sentence: he is Catholic."}
    - {code: ATHE, reason: "Against: he says he is Catholic. His remarks on atheism in history are about other people."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "(interview) He says he is Catholic. That names a church. He does not say where God is, and he does not say God is outside the world. Same bar as a church name without a locus.", note: "The Catholic sentence is the evidence. It does not score A."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of history. Histoire du climat is a historical reconstruction of past climate from documents, not a theory or result of his own about a physical system, so he is not a scientist under P30. No sentence of his on whether physical events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "In the INA interview he describes medieval Catholic practice as giving alms and lighting a candle to gain paradise. That is his account of other people's religion, not a ledger he states for himself."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A stays below the bar, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "Ben je vous ferai une confession : je suis tala, de toute facon, meme si j'ai pu m'ecarter un moment. Donc je suis catholique."
      cites: [{source: S3, locator: "je suis catholique"}]
      context: "INA interview, chapter 9. The interviewer has asked about the divide at the Ecole normale between those who went to mass and the others."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "(interview) The transcript page. Accents were not preserved in this file's ASCII rendering of the quote. A recording was not heard. The sentence names the church. It does not place God."
  changes_over_life:
    - {value: "He says he could stray from being tala for a time. He does not date that interval in the sentence used.", certainty: 0.7, cites: [{source: S3, locator: "m'ecarter un moment"}], how_known: "(interview) The INA transcript."}
  coder_notes: "Coder's call: primary_system is CHRIST from the Catholic sentence. A stays below the bar because the sentence does not place God. B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "French, Norman.", certainty: 0.7, cites: [{source: S2, locator: "Normandy"}], how_known: "The Guardian. Context only."}
  religious_heritage_by_birth: {value: "Catholic, on the Guardian's account of the family milieu and his own later sentence.", certainty: 0.5, cites: [{source: S3, locator: "catholique"}], how_known: "Context only. The childhood practice was not described."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1966-1975", certainty: 0.7, cites: [{source: S2, locator: "1966"}, {source: S2, locator: "1975"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 37, certainty: 0.7, cites: [{source: S1, locator: "1929"}, {source: S2, locator: "1966"}], how_known: "1966 minus 1929."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is below the bar. B is unknown.", certainty: 0.7, cites: [{source: S3, locator: "catholique"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "He later says he is Catholic. The interview year was not on the chapter page.", certainty: 0.7, cites: [{source: S3, locator: "je suis catholique"}], how_known: "(interview) P31."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The listed work is history. The climate book reconstructs past climate. No sentence of his was read that treats nature as a geometric order.", certainty: 0.5, cites: [{source: S2, locator: "climate"}], how_known: "The Guardian. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S2, locator: "Ladurie"}], how_known: "The pages read. Lane B only."}
  circle_present: {value: "unclear", rationale: "He says he is Catholic. He does not identify God with the world, and he does not deny a God.", certainty: 0.5, cites: [{source: S3, locator: "catholique"}], how_known: "The INA transcript. Lane B only."}
  reading: "Lane B, as belief, not a finding. A Catholic historian with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The history books are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_catholic
    detail: "In the INA interview he says he is tala, and therefore Catholic."
    cites: [{source: S3, locator: "je suis catholique"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his working years."
  practice_gap:
    gap: unknown
    evidence: "The Catholic sentence is a stated affiliation. The pages used do not add a documented adult act that matches or contradicts a core public claim of it."

institutions:
  - {value: "Ecole Normale Superieure", role: "student", kind: university, certainty: 1.0, cites: [{source: S1, locator: "Ecole normale superieure"}, {source: S2, locator: "Ecole Normale Superieure"}], how_known: "The College de France and the Guardian."}
  - {value: "College de France", role: "professor", kind: university, certainty: 1.0, cites: [{source: S1, locator: "1973"}, {source: S2, locator: "College de France"}], how_known: "The College de France and the Guardian."}
  - {value: "Bibliotheque Nationale", role: "administrator", kind: other, certainty: 1.0, cites: [{source: S1, locator: "1987"}, {source: S2, locator: "Bibliotheque Nationale"}], how_known: "The College de France and the Guardian."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 651"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The INA page dates Histoire du climat depuis l'an mil both 1967 and 1983."
    - "The Communist-party years differ between the Guardian and the INA interview."
  open_questions:
    - "A sentence of his that places God. That could score A."
    - "The date of Histoire du climat depuis l'an mil."

sources:
  - id: S1
    type: secondary
    kind: institutional page
    author: "College de France"
    citation: "College de France. Emmanuel Le Roy Ladurie. Born 19 July 1929 in Les Moutiers-en-Cinglais (Calvados). Died 22 November 2023. Professor of the History of Modern Civilization, 1973-1999. General Administrator of the National Library, 1987-1994. https://www.college-de-france.fr/en/person/emmanuel-le-roy-ladurie"
    url: "https://www.college-de-france.fr/en/person/emmanuel-le-roy-ladurie"
    accessed: 2026-12-26
    reliability_note: "The College's person page. Used for the dates, the birth place, and the posts."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: secondary
    kind: other
    author: "Anne Corbett, The Guardian"
    citation: "Corbett, Anne. Emmanuel Le Roy Ladurie obituary. The Guardian, 24 November 2023. Born 19 July 1929 at Les Moutiers-en-Cinglais. Died 22 November 2023. Les Paysans de Languedoc, 1966. Climate study, 1967. Montaillou, 1975. Father Jacques Le Roy Ladurie. Mother Leontine, nee Dauger. https://www.theguardian.com/books/2023/nov/24/emmanuel-le-roy-ladurie-obituary"
    url: "https://www.theguardian.com/books/2023/nov/24/emmanuel-le-roy-ladurie-obituary"
    accessed: 2026-12-26
    reliability_note: "A newspaper obituary. Used for the life, the books, and the parents."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, institutions, heritage]
  - id: S3
    type: primary
    kind: other
    author: "Institut national de l'audiovisuel"
    citation: "INA. Entretiens patrimoniaux. Emmanuel Le Roy Ladurie, chapter 9. He says: je suis tala, de toute facon, meme si j'ai pu m'ecarter un moment. Donc je suis catholique. The biography on the same site lists Histoire du climat depuis l'an mil, Paris, 1967, and in another paragraph 1983. Montaillou, 1975. https://entretiens.ina.fr/entretien/16/emmanuel-le-roy-ladurie/transcription/9"
    url: "https://entretiens.ina.fr/entretien/16/emmanuel-le-roy-ladurie/transcription/9"
    accessed: 2026-12-26
    reliability_note: "A published transcript of his interview. Used for the Catholic sentence. Interview ceiling 0.7. The recording was not heard."
    source_quality: "primary / own words"
    used_for: [contribution, worldview, religion_conformity, heritage]
  - id: S4
    type: secondary
    kind: database
    author: "Library of Congress"
    citation: "Library of Congress Name Authority. Le Roy Ladurie, Emmanuel. n79059268. Fuller name Emmanuel Bernard. Birth 1929-07-19. Death 2023-11-22. Birth place Moutiers-en-Cinglais. Death place Paris, citing the Washington Post obituary of 25 November 2023. https://id.loc.gov/authorities/names/n79059268"
    url: "https://id.loc.gov/authorities/names/n79059268"
    accessed: 2026-12-26
    reliability_note: "A library authority record. Used for the fuller name, the dates, and the place of death."
    source_quality: "other"
    used_for: [identity, basics]
  - id: S5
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

# Emmanuel Le Roy Ladurie

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Emmanuel Le Roy Ladurie was born on 19 July 1929 and died on 22 November 2023 [S1][S2][S4]. Les Paysans de Languedoc appeared in 1966 [S2]. Montaillou appeared in 1975 [S2]. In the INA interview he says he is Catholic [S3]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Ecole Normale Superieure, the College de France, and the Bibliotheque Nationale [S1][S2].

## Contribution and impact

The span used is 1966-1975.

## Childhood and education

Normandy, a Catholic family milieu, and the Ecole Normale Superieure [S2][S3].

## Adult working worldview

He says he is Catholic. That sentence does not place God. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

French and Norman [S2].

## Timing

The age at the first lasting work is 37. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The listed work is history [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places God. The date of the climate book.

## Research log

- 2026-12-26: Read the College de France page, the Guardian obituary, the INA transcript of chapter 9, and the Library of Congress authority.
