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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the 2021 Relations interview and read the Spanish transcript of the 29 April 2021 conversation. Asked whether he believes in God, he answers 'Dieu merci, non,' and he says the belief question is the wrong frame. In the Spanish transcript he says God is not a character that interests him much, and that Christian religion interests him, but not because there is a God inside. He does not deny God and does not place God. A stays below the bar (P38). Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Royal Anthropological Institute obituary. Interviews say he is Catholic, goes to church, and calls himself agnostic, and that belief in God is the wrong category. A BELOW_THRESHOLD: explicit suspension, with no stated disbelief (P38). B UNKNOWN: he is not a scientist under P30, and no sentence on whether events have exceptions was read. Would not plot. Draft, not reviewed."}

identity:
  id: latour-bruno
  display_name: "Bruno Latour"
  roster:
    canonical_name: "Bruno Latour"
    rank: 529
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: philosophy-sociology
    field_bucket: philosophy
  full_name: {value: "Bruno Latour", certainty: 0.7, cites: [{source: S1, locator: "Bruno Latour"}], how_known: "The Royal Anthropological Institute obituary. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the French name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1947", certainty: 0.7, cites: [{source: S1, locator: "born in 1947"}], how_known: "The obituary. One source. The day is not given."}
    place: {value: "Beaune", modern_name: "Beaune, France", polity_then: "France", certainty: 0.7, cites: [{source: S1, locator: "Beaune in Burgundy"}], how_known: "The obituary. One source."}
  death:
    date: {value: "2022-10-09", certainty: 0.7, cites: [{source: S1, locator: "9 October 2022"}], how_known: "The obituary. One source."}
    place: {value: UNKNOWN, how_known: "The obituary does not name the place of death."}
  first_lasting_contribution_year: {value: 1979, certainty: 0.7, cites: [{source: S1, locator: "1979"}], how_known: "Laboratory Life, 1979. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1979"}], how_known: "1979 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Beaune"}], how_known: "France is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Paris"}], how_known: "The long posts are in Paris. France is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "his"}], how_known: "The obituary uses his."}
  languages_of_work: {value: [French, English], certainty: 0.5, cites: [{source: S1, locator: "We Have Never Been Modern"}], how_known: "The books named were written in French and translated. Held at 0.5 because the obituary does not name the languages."}
  occupations: {value: ["anthropologist", "philosopher", "sociologist"], certainty: 0.7, cites: [{source: S1, locator: "anthropologist and philosopher"}], how_known: "The obituary."}

contribution:
  primary_domain: sociology
  era_bucket: living_or_recent
  fields: {value: ["science and technology studies", "actor-network theory", "modes of existence"], certainty: 0.7, cites: [{source: S1, locator: "1979"}, {source: S1, locator: "2020"}], how_known: "From Laboratory Life to the 2020 exhibition. The dated window is 1979-2020. A tie between 20c_late and living_or_recent goes to the later band."}
  lasting_original_contributions:
    - {value: "Laboratory Life, with Steve Woolgar, an ethnography of a neuroendocrinology laboratory", year: 1979, kind: work, lasting: "The obituary calls the book foundational in what became science and technology studies.", certainty: 0.7, cites: [{source: S1, locator: "Laboratory Life"}], how_known: "The obituary. The book was not opened."}
    - {value: "We Have Never Been Modern, an account of the moderns that refuses a clean split of nature and society", year: 1991, kind: work, lasting: "The obituary says the book was translated into over a dozen languages.", certainty: 0.7, cites: [{source: S1, locator: "originally 1991"}], how_known: "The obituary. The French year is the one used (P12)."}
    - {value: "An Inquiry into Modes of Existence, with religion as one mode among others", year: 2013, kind: work, lasting: "The obituary says the inquiry describes sixteen modes and their autonomy from each other.", certainty: 0.7, cites: [{source: S1, locator: "2013"}], how_known: "The obituary. The English year is the one on the page."}
  evidence_of_impact:
    - {value: "Holberg Prize, 2013", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Holberg Prize 2013"}], how_known: "The obituary."}
  major_works:
    - {value: "Laboratory Life", year: 1979, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1979"}], how_known: "The obituary."}
    - {value: "We Have Never Been Modern", year: 1991, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1991"}], how_known: "The obituary."}
    - {value: "Facing Gaia", year: 2017, kind: book, certainty: 0.7, cites: [{source: S1, locator: "2017"}], how_known: "The obituary. The English year."}
    - {value: "Down to Earth", year: 2018, kind: book, certainty: 0.7, cites: [{source: S1, locator: "2018"}], how_known: "The obituary."}
  honours:
    - {value: "Holberg Prize", year: 2013, certainty: 0.7, cites: [{source: S1, locator: "Holberg Prize 2013"}], how_known: "The obituary."}
    - {value: "Kyoto Prize", year: 2021, certainty: 0.7, cites: [{source: S1, locator: "Kyoto Prize 2021"}], how_known: "The obituary."}
  definition_fit: {value: "clearly meets", rationale: "Laboratory Life and the later modes-of-existence work are lasting original work in the study of science and of the moderns.", certainty: 0.7, cites: [{source: S1, locator: "foundational"}], how_known: "The obituary."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The interviews describe a Catholic upbringing in his own later voice. A household religion of the parents is not separately stated on the pages used."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "The youngest of eight children in a winemaking family, Maison Louis Latour.", certainty: 0.7, cites: [{source: S1, locator: "youngest of eight"}], how_known: "The obituary."}
  household_circumstances: {value: "A Burgundy wine family. In the 2018 interview he says the wine business was the only business of his fathers.", certainty: 0.7, cites: [{source: S1, locator: "winemaking family"}, {source: S2, locator: "only business of my fathers"}], how_known: "The obituary and the interview."}
  schooling:
    - {value: "Agrégation in philosophy, 1972, ranked first.", stage: university, years: "1972", certainty: 0.7, cites: [{source: S1, locator: "Agrégation in 1972"}], how_known: "The obituary."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [French], certainty: 0.5, cites: [{source: S1, locator: "Beaune"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1979-2020", certainty: 0.7, cites: [{source: S1, locator: "1979"}, {source: S1, locator: "2020"}], how_known: "From Laboratory Life to the 2020 exhibition named in the obituary."}
  nominal_affiliations:
    - {value: "In 2018 he says he is Catholic and that he goes to church.", certainty: 0.7, cites: [{source: S2, locator: "I'm Catholic"}], how_known: "(interview) The Los Angeles Review of Books interview."}
    - {value: "In 2022 he says he is not an unbeliever and that he is agnostic.", certainty: 0.7, cites: [{source: S4, locator: "sou agnóstico"}], how_known: "(interview) The Portuguese translation of the La Vie interview. The French original was not opened."}
  self_described_science_religion_relation: {value: "He says belief is a misreading of how a religious text is supposed to affect a person, and that science was once treated as mysterious, like the Immaculate Conception.", certainty: 0.7, cites: [{source: S2, locator: "nothing to do with belief"}], how_known: "(interview) The 2018 interview."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "He says he is Catholic and goes to church. He also says he is agnostic, and that belief in God is not the right category. CHRIST and AGNOS are both live. The code stays below the bar.", note: "The Catholic practice and the agnostic label were both checked."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "He says he is Catholic and goes to mass. Not scored, because he also refuses the belief category and calls himself agnostic."}
    - {code: AGNOS, reason: "He uses the word agnostic. He also says he is Catholic. Not scored."}
    - {code: ATHE, reason: "Against: he says he is not an unbeliever."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "(interview) He refuses the question whether he believes in God, and he says belief is the wrong category. Re-read on 2026-12-31: the Relations answer is 'Dieu merci, non,' and the next sentences say belief is the wrong frame (S3). In the April 2021 conversation he says God is not a character that interests him much, and that Christian religion interests him, but not because there is a God inside (S6). He prefers presence, and religious beings, and he says those beings bring one back to the Earth. He does not say there is no God, and he does not place a God outside the world or identify a God with the world. Explicit suspension, with no stated disbelief, stays below the bar (P38).", note: "The 2018, 2021, and 2022 interviews were the passages checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist under P30: the listed lasting contributions are studies of science and of the moderns, not a theory or result about physical or natural systems. The Gaia interview describes Lovelock's chemistry of the Earth's surface. It does not say whether events have exceptions. No sentence of his own on law and exception was read."}
    C_ledger: {value: UNKNOWN, how_known: "The 2022 interview speaks of salvation as being eternal in the time one is in. A judgment of persons was not scored from that answer."}
    D_authority: {value: UNKNOWN, how_known: "He ranks modes of existence beside each other. He does not rank revelation against observation on a question of fact in the pages used."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19).", note: "A stays below the bar. He would not plot."}
  statements:
    - text: "I'm Catholic, which is a very important aspect of my interest in texts."
      cites: [{source: S2, locator: "I'm Catholic"}]
      date: "2018"
      context: "Asked whether he had a religious upbringing, in the Los Angeles Review of Books interview."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "(interview) The magazine page. A recording was not heard. Not scored as a locus."
    - text: "I don't believe in belief as a category. Belief in God is not the right category."
      cites: [{source: S2, locator: "Belief in God is not the right category"}]
      date: "2018"
      context: "Asked whether he goes to church. He has just said that he does."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "(interview) A refusal of the belief category, not a stated disbelief in God."
    - text: "lorsqu'on me demande « est-ce que vous croyez en Dieu ? », je réponds « Dieu merci, non ! »."
      cites: [{source: S3, locator: "Dieu merci, non"}]
      date: "2021"
      context: "Revue Relations, autumn 2021. He has just distinguished faith, as being seized by a being, from belief."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-26
      note: "(interview) The French page, re-read on 2026-12-31. The next sentences say the question of belief is the wrong frame. Not scored as a denial of God."
    - text: "Não sou descrente, sou agnóstico!"
      cites: [{source: S4, locator: "sou agnóstico"}]
      date: "2022"
      context: "Asked whether he still defines himself as a non-believer but a practicing Catholic. The page is a Portuguese translation of a La Vie interview of 2 February 2022."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "(interview) The French original was not opened. The translation is used only as a check on the agnostic label."
    - text: "Por cierto, Dios no es un personaje que me interese demasiado. La religión cristiana sí me interesa, pero no porque haya un Dios dentro."
      cites: [{source: S6, locator: "Dios no es un personaje"}]
      date: "2021-04-29"
      context: "Spanish transcript of the virtual conversation. He has been asked what the idea of God and the sacred is for him."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-31
      note: "(interview) Lack of interest in God as a character is not a denial of God and not a place for God."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The 'Dieu merci, non' answer refuses the belief question, and the 2022 answer says he is not an unbeliever (P38). Coder's call: B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "A Burgundy family is stated. No further label was read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The adult interviews speak of a Catholic upbringing. A baptism is not stated on the pages used."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1979-2020", certainty: 0.7, cites: [{source: S1, locator: "1979"}, {source: S1, locator: "2020"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 32, certainty: 0.7, cites: [{source: S1, locator: "1947"}, {source: S1, locator: "1979"}], how_known: "1979 minus 1947."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. B is unknown.", certainty: 0.7, cites: [{source: S2, locator: "the interview"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The Catholic and agnostic sentences are from 2018 to 2022, inside the working years.", certainty: 0.7, cites: [{source: S2, locator: "I'm Catholic"}, {source: S4, locator: "agnóstico"}], how_known: "The interviews."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is a study of laboratories, networks, and modes of existence.", certainty: 0.7, cites: [{source: S1, locator: "Laboratory Life"}], how_known: "The obituary. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the obituary"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "He speaks of religious beings and of presence. He does not identify a God with the world, and he does not deny one.", certainty: 0.5, cites: [{source: S2, locator: "the interview"}], how_known: "The interviews. Lane B only."}
  reading: "Lane B, as belief, not a finding. A Catholic-agnostic record with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The interviews are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: mixed
    detail: "In 2018 he says he is Catholic and goes to church. In 2022 he says he is agnostic."
    cites: [{source: S2, locator: "I'm Catholic"}, {source: S4, locator: "agnóstico"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: mixed
    evidence: "He says he goes to mass, and he also says belief in God is not the right category."
    cites: [{source: S2, locator: "I go to church"}, {source: S2, locator: "Belief in God is not the right category"}]

institutions:
  - {value: "École des Mines de Paris, Centre de Sociologie de l'Innovation", role: "researcher, then professor", kind: "research institute", years: "1982-2006", certainty: 0.7, cites: [{source: S1, locator: "1982–2006"}], how_known: "The obituary."}
  - {value: "Sciences Po", role: "professor, chair named for Gabriel Tarde", kind: university, years: "from 2006", certainty: 0.7, cites: [{source: S1, locator: "2006"}], how_known: "The obituary."}
collaborators:
  - {value: "Steve Woolgar, coauthor of Laboratory Life", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Steve Woolgar"}], how_known: "The obituary. No roster id was checked."}
  - {value: "Michel Serres, later coauthor of Conversations on Science, Culture, and Time", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Michel Serres"}], how_known: "The obituary. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 529"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Royal Anthropological Institute obituary."
    - "The birth day and the death place were not on the pages used."
    - "The 2022 interview was read in a Portuguese translation. The French original was not opened."
    - "Laboratory Life and the modes-of-existence book were not opened."
  open_questions:
    - "The French text of the 2022 La Vie interview, opened. That could confirm the agnostic sentence."
    - "A sentence of his on whether events have exceptions. That could score B."

sources:
  - id: S1
    type: secondary
    kind: other
    author: "Stephen Muecke"
    citation: "Muecke, Stephen. 'Bruno Latour, 1947–2022.' Royal Anthropological Institute obituaries, April 2024. Born 1947, Beaune. Died 9 October 2022. Laboratory Life, 1979. https://therai.org.uk/archives-and-manuscripts/obituaries/bruno-latour/"
    url: "https://therai.org.uk/archives-and-manuscripts/obituaries/bruno-latour/"
    accessed: 2026-12-26
    reliability_note: "A signed scholarly obituary. Used for the life and the work. Not used for a worldview score."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: primary
    kind: other
    author: "Steve Paulson, interviewer; Bruno Latour, speaker"
    citation: "Paulson, Steve. 'The Critical Zone of Science and Politics: An Interview with Bruno Latour.' Los Angeles Review of Books, 23 February 2018. https://lareviewofbooks.org/article/the-critical-zone-of-science-and-politics-an-interview-with-bruno-latour/"
    url: "https://lareviewofbooks.org/article/the-critical-zone-of-science-and-politics-an-interview-with-bruno-latour/"
    accessed: 2026-12-26
    reliability_note: "A published interview. Used for the Catholic and belief sentences."
    source_quality: "newspaper interview"
    used_for: [worldview, religion_conformity, childhood]
  - id: S3
    type: primary
    kind: other
    author: "Emiliano Arpin-Simonetti, interviewer; Bruno Latour, speaker"
    citation: "Arpin-Simonetti, Emiliano. 'Les apories de la croyance. Entrevue avec Bruno Latour.' Relations, no. 824, autumn 2021. https://cjf.qc.ca/revue-relations/publication/article/entrevue-avec-bruno-latour/"
    url: "https://cjf.qc.ca/revue-relations/publication/article/entrevue-avec-bruno-latour/"
    accessed: 2026-12-26
    reliability_note: "A published French interview. Used for the 'Dieu merci, non' answer."
    source_quality: "newspaper interview"
    used_for: [worldview]
  - id: S4
    type: secondary
    kind: other
    author: "Pascale Tournier and Pierre Jova, interviewers; André Langer, translator"
    citation: "Tournier, Pascale, and Pierre Jova. Interview with Bruno Latour. La Vie, 2 February 2022. Portuguese translation by André Langer, Instituto Humanitas Unisinos, 22 February 2022. https://ihu.unisinos.br/categorias/616124-teria-gostado-de-ser-um-pregador-entrevista-com-bruno-latour"
    url: "https://ihu.unisinos.br/categorias/616124-teria-gostado-de-ser-um-pregador-entrevista-com-bruno-latour"
    accessed: 2026-12-26
    reliability_note: "A translation of a published interview. Used for the agnostic sentence, held as a check. The French original was not opened."
    source_quality: "other"
    used_for: [worldview, religion_conformity]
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
  - id: S6
    type: primary
    kind: other
    author: "Bruno Latour, speaker; Rolando Silla, Néstor Borri, and Santiago Barassi, interviewers"
    year: 2021
    citation: "Silla, Rolando. 'Bruno Latour sobre Francisco, la ecología y la encíclica Laudato si’.' DIVERSA, 21 March 2023. Transcript of the conversation of 29 April 2021. https://www.diversidadreligiosa.com.ar/blog/latour-sobre-francisco-y-laudato-si"
    url: "https://www.diversidadreligiosa.com.ar/blog/latour-sobre-francisco-y-laudato-si"
    accessed: 2026-12-31
    reliability_note: "Spanish transcript of a virtual conversation. Used for the sentence that God is not a character that interests him much, and that Christian religion interests him, but not because there is a God inside. Not a denial of God and not a locus."
    source_quality: "newspaper interview"
    used_for: [worldview]
---

# Bruno Latour

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Bruno Latour was born in 1947 in Beaune and died on 9 October 2022 [S1]. Laboratory Life appeared in 1979 [S1]. In 2018 he says he is Catholic and that belief in God is not the right category [S2]. In 2022 he says he is agnostic [S4]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Beaune, the agrégation, Abidjan, California, the École des Mines, and Sciences Po [S1].

## Contribution and impact

The span used is 1979-2020. The coarse band is living_or_recent.

## Childhood and education

A Burgundy wine family, and the agrégation in 1972 [S1].

## Adult working worldview

He says he is Catholic, and he refuses the belief question [S2] [S3]. In 2021 he says God is not a character that interests him much [S6]. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

The obituary places him in a Burgundy wine family [S1]. Context only.

## Timing

The age at the first lasting work is 32. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work studies laboratories and modes of existence [S1]. No circle was scored. Belief, not a finding.

## Open questions

The French text of the 2022 La Vie interview. A sentence of his on whether events have exceptions.

## Research log

- 2026-12-26: Read the Royal Anthropological Institute obituary, the 2018 Los Angeles Review of Books interview, the 2021 Relations interview, and the Portuguese translation of the 2022 La Vie interview. The French original of the 2022 interview was not opened.
- 2026-12-31: Re-read the Relations interview and read the Spanish transcript of the April 2021 conversation. No denial and no locus. A stays below the bar.
