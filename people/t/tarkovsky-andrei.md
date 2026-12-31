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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Kitty Hunter Blair's English of the diaries, Time Within Time, as a web PDF. One entry says God cannot but exist, and that for man the unknowable is God. A 10 February 1979 entry prays to the Lord and says he wants to see the Lord's world as the Lord made it. The two entries do not agree on a place for God. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Encyclopedia.com and the Treccani cinema encyclopedia. A stays below the bar: in the interview on The Sacrifice he says he cannot imagine an unbeliever making that film, and he declines to say which confession he holds. B UNKNOWN. Would not plot. Draft, not reviewed."}

identity:
  id: tarkovsky-andrei
  display_name: "Andrei Tarkovsky"
  roster:
    canonical_name: "Andrei Tarkovsky"
    rank: 459
    F: 1
    models: [GPT]
    band: "single-source (1)"
    status: core
    field: film
    field_bucket: arts
  full_name: {value: "Andrei Tarkovsky", certainty: 0.7, cites: [{source: S1, locator: "Andrei Tarkovsky"}], how_known: "Encyclopedia.com. One source for the English form."}
  native_name: {value: "Andrej Arsenevič Tarkovskij", certainty: 0.7, cites: [{source: S2, locator: "Andrej Arsenevič Tarkovskij"}], how_known: "Treccani. One source. The Cyrillic form was not on the pages used."}
  aliases:
    - {name: "Andrei Tarkovsky", kind: "roster alias"}

basics:
  birth:
    date: {value: "1932-04-04", certainty: 1.0, cites: [{source: S1, locator: "4 April 1932"}, {source: S2, locator: "4 aprile 1932"}], how_known: "Both sources."}
    place: {value: "Ivanovo Oblast", modern_name: "Ivanovo Oblast, Russia", polity_then: "Soviet Union", certainty: 0.5, cites: [{source: S1, locator: "Ivanovo Oblast"}, {source: S2, locator: "Zavraž′e (Ivanovo)"}], how_known: "Encyclopedia.com says Ivanovo Oblast, near Moscow. Treccani says Zavrazhye, Ivanovo. The values may name the same district. The place is held at 0.5 because the pages differ."}
  death:
    date: {value: "1986-12-29", certainty: 1.0, cites: [{source: S1, locator: "29 December 1986"}, {source: S2, locator: "29 dicembre 1986"}], how_known: "Both sources."}
    place: {value: "Paris, France", modern_name: "Paris, France", certainty: 0.7, cites: [{source: S2, locator: "Parigi"}], how_known: "Treccani. Encyclopedia.com says Paris in the search extract; the page fetched says he died of cancer on 29 December 1986 and does not name the city in the sentences read. One source for the city."}
  first_lasting_contribution_year: {value: 1962, certainty: 1.0, cites: [{source: S1, locator: "1962"}, {source: S2, locator: "1962"}], how_known: "Both sources date Ivan's Childhood to 1962."}
  era_bucket: {value: "1950 on", certainty: 1.0, cites: [{source: S1, locator: "1962"}, {source: S2, locator: "1962"}], how_known: "1962 is in this bucket (P2)."}
  region_of_birth: {value: "Eastern Europe", certainty: 0.7, cites: [{source: S1, locator: "Ivanovo Oblast"}], how_known: "Russia is Eastern Europe."}
  region_of_work: {value: "Eastern Europe", certainty: 0.5, cites: [{source: S1, locator: "USSR"}], how_known: "The first five features were made in the Soviet Union. The last two were made abroad. The region is the earlier base, at 0.5 because the later films were made in Italy and Sweden."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Encyclopedia.com uses he."}
  languages_of_work: {value: [Russian], certainty: 0.7, cites: [{source: S1, locator: "Soviet"}], how_known: "The Soviet films. The interview used here was read in Russian."}
  occupations: {value: ["film director", "screenwriter"], certainty: 0.7, cites: [{source: S1, locator: "film director"}], how_known: "Encyclopedia.com."}

contribution:
  primary_domain: visual_arts
  era_bucket: 20c_late
  fields: {value: ["film"], certainty: 0.7, cites: [{source: S1, locator: "1962"}, {source: S1, locator: "1986"}], how_known: "From Ivan's Childhood in 1962 to The Sacrifice in 1986. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Ivan's Childhood", year: 1962, kind: work, lasting: "Encyclopedia.com says the film created a stunning impression in the USSR and the West.", certainty: 0.7, cites: [{source: S1, locator: "1962"}], how_known: "Encyclopedia.com. He is not a scientist under P30."}
    - {value: "Andrei Rublev", year: 1966, kind: work, lasting: "Encyclopedia.com says Soviet censors limited the prints, and that the film was read abroad as a work of artistic freedom.", certainty: 0.7, cites: [{source: S1, locator: "1966"}], how_known: "Encyclopedia.com."}
    - {value: "The Sacrifice", year: 1986, kind: work, lasting: "Encyclopedia.com says the film was dedicated to his son.", certainty: 0.7, cites: [{source: S1, locator: "1986"}], how_known: "Encyclopedia.com."}
  evidence_of_impact:
    - {value: "Treccani lists the Venice prize for Ivan's Childhood and Cannes prizes for later films, including The Sacrifice in 1986.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "1986"}], how_known: "Treccani."}
  major_works:
    - {value: "Ivan's Childhood", year: 1962, kind: other, certainty: 0.7, cites: [{source: S1, locator: "1962"}], how_known: "Encyclopedia.com."}
    - {value: "Sculpting in Time", year: 1986, kind: book, certainty: 0.7, cites: [{source: S1, locator: "Sculpting in Time"}], how_known: "The Encyclopedia.com bibliography names the English translation of 1987. The book was read in an archive text and was not used to score an axis."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The films are lasting original work. Treccani marks the festival prizes.", certainty: 0.7, cites: [{source: S2, locator: "Leone d'oro"}], how_known: "Treccani."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The life pages do not name the household church."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father Arseny Tarkovsky, a poet. Encyclopedia.com says the father deserted the family when Andrei was four.", role: father, certainty: 0.7, cites: [{source: S1, locator: "Arseny Tarkovsky"}], how_known: "Encyclopedia.com."}
  household_circumstances: {value: UNKNOWN, how_known: "The birth district is named. The household beyond the father's leaving is not described on the pages used."}
  schooling:
    - {value: "All-Union State Institute of Cinematography, diploma 1960.", stage: university, years: "to 1960", certainty: 0.7, cites: [{source: S2, locator: "1960"}], how_known: "Treccani."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1962-1986", certainty: 0.7, cites: [{source: S1, locator: "1962"}, {source: S1, locator: "1986"}], how_known: "From Ivan's Childhood to The Sacrifice and his death in 1986. One source for the span as written."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "Sculpting in Time contrasts science and art. The pages read do not say how science stands to God."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "In the interview he says he does not think it important to know whether he holds pagan, Catholic, Orthodox, or Christian beliefs, and that he cannot imagine an unbeliever making The Sacrifice. That is a refusal to name a confession, and a claim about the film. CHRIST is the candidate. It is not scored from this interview alone.", note: "The refusal to name a confession is why the code stays below the bar."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "He cannot imagine an unbeliever making the film, and he speaks of faith. He declines to name Orthodox, Catholic, or Christian belief. Not scored."}
    - {code: ATHE, reason: "Against: he sets himself apart from an unbeliever."}
    - {code: AGNOS, reason: "He does not say he suspends judgment. Not scored."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "(interview) He says he cannot imagine an unbeliever making The Sacrifice, and he declines to say which beliefs he holds. He does not say where God is. The diary says God cannot but exist, and that the unknowable is God, and a later prayer asks to see the Lord's world as the Lord made it (S5). Those lines do not agree on a place for God. The father's answer, that God exists for the believer and not for the unbeliever, is the father's sentence, reported by him.", note: "The diary and the interview were checked. Neither settles a locus."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). The interview and the life pages do not say whether physical events have exceptions. Sculpting in Time speaks of the laws of this world as what art grasps. That sentence was not used: it is about art, and the printed book was not opened."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was scored."}
    D_authority: {value: UNKNOWN, how_known: "The interview does not rank revelation against observation."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19). A is below the bar as well.", note: "He would not plot."}
  statements:
    - text: "Ну, а в конце концов можете ли вы представить себе, чтобы такой фильм сделал неверующий человек? Я не могу!"
      cites: [{source: S3, locator: "неверующий"}]
      context: "Interview on The Sacrifice, read in a Russian reprint. He has just said the viewer may take the film according to the viewer's own inner world. In English: can you imagine such a film made by an unbeliever? I cannot."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read in a Russian web reprint. The original publication was not opened. The sentence does not place God."
    - text: "Не думаю, что так уж важно знать, разделяю ли я какие-то определенные представления или верования — языческие, католические, православные, христианские вообще."
      cites: [{source: S3, locator: "православные"}]
      context: "The same interview, opening answer. He says the film matters, not which confession he holds."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Same reprint. The refusal is why the code stays below the bar."
    - text: "By virtue of the infinite laws, or the laws of infinity that lie beyond what we can reach, God cannot but exist. For man, who is unable to grasp the essence of what lies beyond, the unknown—the unknowable—is GOD. And in a moral sense, God is love."
      cites: [{source: S5, locator: "God cannot but exist"}]
      context: "Diary entry in Time Within Time. The web PDF places the entry among the early diary pages. The year heading was not pinned on this pass."
      axes: [A_locus]
      kind: "notebook or diary"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "English translation, read as a web PDF. The unknowable is not a stated place outside the world or in it."
    - text: "Lord! I feel You drawing near, I can feel Your hand upon the back of my head. Because I want to see Your world as You made it, and Your people as You would have them be. I love You, Lord, and want nothing else from You."
      cites: [{source: S5, locator: "10 February"}]
      date: "1979-02-10"
      context: "Diary entry dated 10 February, under the 1979 heading in the same PDF. Inside the 1962-1986 span."
      axes: [A_locus]
      kind: "notebook or diary"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "A prayer that the world is the Lord's making. It does not say whether God is outside the world or in it. Read with the unknowable entry, the diary does not settle A."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay below the bar. He declines to name a confession, and the unbeliever sentence does not place God. B is unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated beyond the Soviet Russian setting."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1962-1986", certainty: 0.7, cites: [{source: S1, locator: "1962"}, {source: S1, locator: "1986"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 30, certainty: 0.7, cites: [{source: S1, locator: "1932"}, {source: S1, locator: "1962"}], how_known: "1962 minus 1932, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No axis is scored.", certainty: 0.7, cites: [{source: S3, locator: "the interview"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The interview is about The Sacrifice, inside the span.", certainty: 0.7, cites: [{source: S3, locator: "Жертвоприношение"}], how_known: "The interview."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is film, not a formal system of definition and consequence.", certainty: 0.7, cites: [{source: S1, locator: "film director"}], how_known: "Encyclopedia.com. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S2, locator: "1960"}], how_known: "The film school is adulthood. A geometric form is not dated."}
  circle_present: {value: "unclear", rationale: "The interview does not identify a God with the world, and it does not deny one.", certainty: 0.5, cites: [{source: S3, locator: "неверующий"}], how_known: "The interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. A film about faith with the axes unscored is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The interview is Lane A only as a reason the axes stay unscored."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "He says it is not important to know whether he holds pagan, Catholic, Orthodox, or Christian beliefs. He does not name an affiliation."
  conformity_pressure:
    level: unknown
    evidence: "Encyclopedia.com records a conflict with Soviet film authorities. The pages read do not document a sanction for religious dissent as such."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "All-Union State Institute of Cinematography", role: "student, diploma 1960", kind: university, years: "to 1960", certainty: 0.7, cites: [{source: S2, locator: "1960"}], how_known: "Treccani."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 459"}], how_known: "The study roster."}
  controversies:
    - {value: "The birth place. Encyclopedia.com says Ivanovo Oblast. Treccani says Zavrazhye, Ivanovo.", certainty: 0.5, cites: [{source: S1, locator: "Ivanovo Oblast"}, {source: S2, locator: "Zavraž′e"}], how_known: "Named on the birth place."}
  data_quality_flags:
    - "The birth place differs between the two life pages."
    - "The interview was read in a Russian web reprint. The original publication was not opened."
    - "Sculpting in Time was not used to score an axis."
  open_questions:
    - "A sentence of his that places God, or that names a confession. That could score A."
    - "Open the printed Sculpting in Time for a sentence on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Evgeny Dobrenko"
    citation: "Dobrenko, Evgeny. 'Tarkovsky, Andrei (1932-1986).' Encyclopedia.com. Born 4 April 1932, Ivanovo Oblast. Ivan's Childhood, 1962. Died 29 December 1986. https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/tarkovsky-andrei-1932-1986"
    url: "https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/tarkovsky-andrei-1932-1986"
    accessed: 2026-12-26
    reliability_note: "A signed encyclopedia entry. Used for the life and the films."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Alessio Scarlato"
    citation: "Scarlato, Alessio. 'Tarkovskij, Andrej Arsenevič.' Enciclopedia del Cinema, Treccani, 2004. Born Zavrazhye, 4 April 1932. Died Paris, 29 December 1986. VGIK diploma 1960. https://www.treccani.it/enciclopedia/andrej-arsenevic-tarkovskij_(Enciclopedia-del-Cinema)/"
    url: "https://www.treccani.it/enciclopedia/andrej-arsenevic-tarkovskij_(Enciclopedia-del-Cinema)/"
    accessed: 2026-12-26
    reliability_note: "A signed Treccani entry. Used with Encyclopedia.com for the dates, and for the death place."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S3
    type: primary
    kind: other
    author: "Andrei Tarkovsky"
    citation: "Tarkovsky, Andrei. Interview on The Sacrifice. Russian reprint, Pravoslavie.ru, 2 March 2012, citing Tarkovskiy.su. https://pravoslavie.ru/51944.html"
    url: "https://pravoslavie.ru/51944.html"
    accessed: 2026-12-26
    reliability_note: "A Russian web reprint of an interview. The original publication was not opened. Used for the sentences on belief. Not used to score A."
    source_quality: "unofficial web copy"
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
  - id: S5
    type: primary
    kind: "diary or notebook"
    author: "Andrei Tarkovsky; Kitty Hunter Blair, translator"
    year: 1994
    citation: "Tarkovsky, Andrei. Time Within Time: The Diaries 1970-1986. Translated by Kitty Hunter Blair. London: Faber and Faber, 1994. Web PDF. https://monoskop.org/images/d/dd/Tarkovsky_Andrey_Time_Within_Time_The_Diaries_1970-1986.pdf"
    url: "https://monoskop.org/images/d/dd/Tarkovsky_Andrey_Time_Within_Time_The_Diaries_1970-1986.pdf"
    accessed: 2026-12-31
    reliability_note: "English translation of the diaries, read as a web PDF. The Russian manuscript was not opened. Used for the God-cannot-but-exist entry and the 10 February 1979 prayer."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Andrei Tarkovsky

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Andrei Tarkovsky was born on 4 April 1932 and died on 29 December 1986 [S1] [S2]. Ivan's Childhood is 1962 [S1]. In an interview on The Sacrifice he says he cannot imagine an unbeliever making that film, and he declines to name a confession [S3]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

The film institute, the Soviet films, and the last films abroad [S1] [S2].

## Contribution and impact

The span used is 1962 to 1986. The coarse band is 20c_late.

## Childhood and education

The father left when he was four, on the Encyclopedia.com account [S1]. The household church was not stated.

## Adult working worldview

The interview refuses to name a confession and says an unbeliever could not have made the film [S3]. The diary says God cannot but exist, and that the unknowable is God, and a 1979 prayer speaks of the Lord's world as the Lord made it [S5]. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

No heritage line was taken beyond the life pages.

## Timing

He was 30 in 1962. No axis is scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is film [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places God. The printed Sculpting in Time.

## Research log

- 2026-12-26: Read Encyclopedia.com, Treccani, and a Russian reprint of the interview on The Sacrifice. Sculpting in Time was seen in an archive text and was not used to score an axis.
- 2026-12-31: Read the English diary PDF. Two God entries do not agree on a locus. A stays below the bar.
