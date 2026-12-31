---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the Gutenberg English of L'Art. The unknown-force answer is the same. It still does not say where the force is. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from Bazin's Britannica article body. The religion sentence is the 1911 conversation with Paul Gsell. A below the bar: an unknown force, not a stated place for God. B 3 at 0.7, alternative 4: he says the force maintains the universal laws, and he does not rule exceptions out. Would not plot. Draft, not reviewed."}

identity:
  id: rodin-auguste
  display_name: "Auguste Rodin"
  roster:
    canonical_name: "Auguste Rodin"
    rank: 250
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: art
    field_bucket: arts
  full_name: {value: "Auguste Rodin", certainty: 0.7, cites: [{source: S1, locator: "Auguste Rodin"}], how_known: "Bazin's article body. The page header also gives François-Auguste-René Rodin. That header was not used as a second source."}
  native_name: {value: UNKNOWN, how_known: "The article and the French book use Auguste Rodin."}
  aliases: []

basics:
  birth:
    date: {value: "1840-11-12", certainty: 0.7, cites: [{source: S1, locator: "November 12, 1840"}], how_known: "The article body, not the Top Questions. One source."}
    place: {value: "Paris, France", modern_name: "Paris, France", polity_then: "France", certainty: 0.7, cites: [{source: S1, locator: "Paris, France"}], how_known: "The article."}
  death:
    date: {value: "1917-11-17", certainty: 0.7, cites: [{source: S1, locator: "November 17, 1917"}], how_known: "The article body. It also says he died aged 77."}
    place: {value: "Meudon", modern_name: "Meudon, France", polity_then: "France", certainty: 0.7, cites: [{source: S1, locator: "Meudon"}], how_known: "The article. The conversation is set at his house at Meudon."}
  first_lasting_contribution_year: {value: 1877, certainty: 0.7, cites: [{source: S1, locator: "1877"}], how_known: "The Age of Bronze, exhibited at the Paris Salon in 1877. The Man with the Broken Nose was rejected in 1864. The Gates of Hell was commissioned in 1880 and left unfinished in 1917."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1877"}], how_known: "1877 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Paris"}], how_known: "France is Western Europe in regions.csv."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Paris"}, {source: S1, locator: "Brussels"}], how_known: "Paris, Brussels, and Meudon. The Italian trip of 1875 is a visit."}
  sex_as_recorded: {value: "male", certainty: 1.0, cites: [{source: S1, locator: "he"}, {source: S2, locator: "je"}], how_known: "The article uses he. In the conversation he says je. Two sources."}
  languages_of_work: {value: [French], certainty: 0.7, cites: [{source: S2, locator: "1911"}], how_known: "The conversation was published in French. The English Gutenberg text is a translation of that book."}
  occupations: {value: ["sculptor"], certainty: 0.7, cites: [{source: S1, locator: "sculptor"}], how_known: "The article."}

contribution:
  primary_domain: visual_arts
  era_bucket: 19c
  fields: {value: ["sculpture"], certainty: 0.7, cites: [{source: S1, locator: "1877"}, {source: S1, locator: "1917"}], how_known: "From The Age of Bronze in 1877 to his death in 1917, with The Gates of Hell still unfinished. More of those years fall before 1900 than after, so the coarse band is 19c. He is not a scientist under P30."}
  lasting_original_contributions:
    - {value: "The Age of Bronze", year: 1877, kind: work, lasting: "The article calls it his first original work, exhibited in 1877, and says the realism caused a scandal and a charge that the mold was taken from a living person.", certainty: 0.7, cites: [{source: S1, locator: "1877"}], how_known: "The article. The sculpture was not examined."}
    - {value: "The Gates of Hell", year: 1880, kind: work, lasting: "Commissioned in 1880, unfinished at his death, and the source of The Thinker and The Kiss. The article says the first cast was posthumous, in 1917.", certainty: 0.7, cites: [{source: S1, locator: "1880"}], how_known: "The article."}
  evidence_of_impact:
    - {value: "The article says some critics consider him the greatest portraitist in the history of sculpture, and that posthumous casts continue to be made", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "greatest portraitist"}], how_known: "Bazin's article. One source."}
  major_works:
    - {value: "The Gates of Hell", year: 1880, kind: other, certainty: 0.7, cites: [{source: S1, locator: "1880"}], how_known: "The article. A sculpture, not a book."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Age of Bronze and The Gates of Hell are lasting original works in sculpture, and the article marks them.", certainty: 0.7, cites: [{source: S1, locator: "The Gates of Hell"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not in the article or in the conversation that was read."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: "Born into a poor family.", certainty: 0.7, cites: [{source: S1, locator: "poor family"}], how_known: "The article. No further description."}
  schooling:
    - {value: "At 13, a drawing school, where he learned drawing and modeling. At 17 he failed the École des Beaux-Arts examinations three times.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "age 13"}], how_known: "The article. 13 is 1853, from the 1840 birth. The month is not used."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Drawing and modeling at 13 are not a definition-to-consequence training."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [French], certainty: 0.5, cites: [{source: S1, locator: "Paris"}], how_known: "Inferred from a Paris childhood and the later French conversation. Not named."}
  notable_events:
    - {value: "His sister Marie died in 1862, and he considered entering the church. In 1864 he met Rose Beuret.", certainty: 0.7, cites: [{source: S1, locator: "1862"}], how_known: "The article. He was 22 in 1862. It is not the adult code. He married Beuret a few weeks before her death in February 1917."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1877-1917", certainty: 0.7, cites: [{source: S1, locator: "1877"}, {source: S1, locator: "1917"}], how_known: "From The Age of Bronze to his death. The 1911 conversation is inside the span."}
  nominal_affiliations:
    - {value: "Asked if he is religious, he says that if the word means practices and dogmas, he is evidently not religious, and that in his own sense he is.", certainty: 0.7, cites: [{source: S2, locator: "évidemment je ne suis pas religieux"}], how_known: "(interview) The 1911 conversation."}
  self_described_science_religion_relation: {value: "He calls religion the adoration of the unknown force that maintains the universal laws.", certainty: 0.7, cites: [{source: S2, locator: "lois universelles"}], how_known: "(interview) The conversation."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "He refuses practices and dogmas, and he adores an unknown force that maintains the universal laws. That is not CHRIST. DEISM needs a rejection of revelation (P27), and he does not say that. PANT needs identity with nature, and he does not say that. The force is not given a tradition's name.", note: "DEISM and PANT were the candidates. Neither is stated."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: DEISM, reason: "An unknown force and a refusal of dogmas. He does not reject revelation. Not scored."}
    - {code: PANT, reason: "Against: the force maintains the laws. He does not say the force is nature."}
    - {code: CHRIST, reason: "Against: if religious means practices and dogmas, he says he is not."}
    - {code: ATHE, reason: "Against: he says that in his sense he is religious, and he names the force."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "(interview) The force is unknown. He does not say it is a person outside the world, or that it is the world, or that there is no such force. The unseen realm is part of the same answer and does not locate it.", note: "Unknown force, not a stated place."}
    B_cause: {value: 3, basis: recorded_interview, certainty: 0.7, cites: [{source: S2, locator: "lois universelles"}], how_known: "(interview) Scored on his account of nature (P6). He is not a scientist (P30). One conversation, so not 1.0. He names universal laws and does not say they have no exceptions, so not 4.", alternatives: [{value: 4, note: "If the force only maintains the laws and is not itself an exception, and the laws are universal, B is 4. He does not say there are no exceptions.", cites: [{source: S2, locator: "maintient les lois"}]}, {value: 2, note: "If the unknown force is a live action in events, and not only the maintainer of laws, B is 2. He says it maintains the laws.", cites: [{source: S2, locator: "Force ignorée"}]}], rationale: "Leans LIO, on nature: an unknown force maintains the universal laws and preserves the types of beings. The force is the stated limit. Not B 4, because he does not rule exceptions out. Not B 2 as the value, because what he states is the maintenance of laws."}
    C_ledger: {value: UNKNOWN, how_known: "Not stated in the pages read. The impulse toward eternity is not a ledger of reward."}
    D_authority: {value: UNKNOWN, how_known: "He refuses dogmas and speaks of an unknown force. He does not rank revelation against observation on a question of fact."}
    E_scope: {value: 3, basis: recorded_interview, certainty: 0.5, cites: [{source: S2, locator: "lois universelles"}], how_known: "(interview) Scored on the world's order (P7). Universal laws, and the preservation of the types of beings. Certainty 0.5 because he does not say the laws cover every kind of being in one sentence, and the alternative is live.", alternatives: [{value: 4, note: "If universal laws and the types of all beings are the whole of E, with no in-group exception, the score is 4.", cites: [{source: S2, locator: "types des êtres"}]}], rationale: "Leans LIO on the world's order: universal laws, and the types of beings preserved. No in-group exception is stated. The limit is that the sentence is laws and types, not a roll call from stars to humans."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The true branch is not available (P4).", note: "B is 3 at 0.7. A is the axis under the bar."}
  statements:
    - text: "C'est l'adoration de la Force ignorée qui maintient les lois universelles, et qui conserve les types des êtres."
      cites: [{source: S2, locator: "lois universelles"}]
      date: "1911"
      context: "Asked whether he is religious, he first says that if the word means practices and dogmas, he is not. Then he gives this sense, and says that in this sense he is religious."
      axes: [A_locus, B_cause, E_scope]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "(interview) French text of the 1911 book. The English translation on Gutenberg has the same sentence: the adoration of the unknown force which maintains the universal laws and which preserves the types of all beings. Page images of the print were not viewed."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. B is 3. He would not plot. The 1862 thought of entering the church is not the adult score. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "A Paris family is stated. No further label was read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1877-1917", certainty: 0.7, cites: [{source: S1, locator: "1877"}, {source: S1, locator: "1917"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 37, certainty: 0.7, cites: [{source: S1, locator: "1840"}, {source: S1, locator: "1877"}], how_known: "1877 minus 1840, no month adjustment (P30). He was born in November, and the rule does not use the month."}
  first_evidence_of_lio_type_views: {value: "1911: the conversation with Gsell", certainty: 0.7, cites: [{source: S2, locator: "1911"}], how_known: "B is 3 in the 1911 conversation. No earlier sentence at 3 or 4 was read."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1911 is inside 1877-1917.", certainty: 0.7, cites: [{source: S2, locator: "1911"}], how_known: "The conversation and the span."}
  worldview_during_major_work: {value: "The 1911 conversation is the unknown force that maintains the universal laws. No earlier or later reversal was read.", certainty: 0.7, cites: [{source: S2, locator: "1911"}], how_known: "The sculptures were not read for a different view."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is sculpture, not a formal system.", certainty: 0.7, cites: [{source: S1, locator: "sculpture"}], how_known: "The article. Lane B only."}
  form_acquired: {value: UNKNOWN, how_known: "Drawing at 13 is not dated as a formal system."}
  circle_present: {value: "no", rationale: "He does not identify the unknown force with nature.", certainty: 0.7, cites: [{source: S2, locator: "Force ignorée"}], how_known: "The conversation. Lane B only."}
  reading: "Lane B, as belief, not a finding. Universal laws maintained by an unlocated force are not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The 1862 church thought is not this score."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "He says he is not religious if that means practices and dogmas, and that he is religious as the adoration of the unknown force that maintains the universal laws."
    cites: [{source: S2, locator: "En ce sens-là, je suis religieux"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in Paris in his years."
  practice_gap:
    gap: aligned
    evidence: "The conversation is his own statement of the sense in which he is religious, and of the practices he refuses. No text in the pages read contradicts that pair."
    cites: [{source: S2, locator: "En ce sens-là"}]

institutions:
  - {value: "École des Beaux-Arts", role: "failed the entrance examinations three times, around age 17", kind: university, certainty: 0.7, cites: [{source: S1, locator: "École des Beaux-Arts"}], how_known: "The article. He did not enter."}
collaborators:
  - {value: "Albert Carrier-Belleuse, with whom he worked, including in Brussels in 1871, and who later dismissed him", relation: "mentor or employer", certainty: 0.7, cites: [{source: S1, locator: "Carrier-Belleuse"}], how_known: "The article. Not on the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 250"}], how_known: "The study roster."}
  controversies:
    - {value: "The article records the charge that The Age of Bronze was molded on a living person.", certainty: 0.7, cites: [{source: S1, locator: "living person"}], how_known: "The article. Not a worldview score."}
  data_quality_flags:
    - "The religion sentence is Gsell's 1911 book of conversations, not a recording. The French transcription and the English translation agree. The print's page images were not viewed."
  open_questions:
    - "A letter in his hand that says where the force is, or that the laws have no exceptions."
    - "The full name François-Auguste-René is on the page header. It was not taken from the article body."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Germain René Michel Bazin"
    citation: "Bazin, Germain René Michel. 'Auguste Rodin.' Encyclopaedia Britannica. https://www.britannica.com/biography/Auguste-Rodin"
    url: "https://www.britannica.com/biography/Auguste-Rodin"
    accessed: 2026-12-12
    reliability_note: "A signed article. The body was used. The Top Questions box was not used."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: primary
    kind: other
    author: "Auguste Rodin, recorded by Paul Gsell"
    citation: "Rodin, Auguste. L'Art, entretiens réunis par Paul Gsell. Paris: Bernard Grasset, 1911. https://fr.wikisource.org/wiki/L%E2%80%99Art_(Rodin)/Texte_entier English translation: https://www.gutenberg.org/files/59799/59799-h/59799-h.htm"
    url: "https://fr.wikisource.org/wiki/L%E2%80%99Art_(Rodin)/Texte_entier"
    accessed: 2026-12-12
    reliability_note: "His answers in a book of conversations. The French is the text scored. The English was read as the same book, not as a second source. Interview (P8)."
    source_quality: "primary / own words"
    used_for: [worldview, religion_conformity]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-12
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Auguste Rodin

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Auguste Rodin was born in Paris on 12 November 1840 and died at Meudon on 17 November 1917 [S1]. The Age of Bronze was exhibited in 1877 [S1]. In a 1911 conversation he says he adores the unknown force that maintains the universal laws [S2]. primary_system is below the bar. A is below the bar. B is 3 at 0.7. He would not plot. The chart image was not redrawn.

## Life and work

A poor family, a drawing school at 13, three failed examinations for the Beaux-Arts, decorative work, Brussels, and the Italian trip of 1875 are the article's account [S1]. The Gates of Hell was commissioned in 1880 and left unfinished [S1].

## Contribution and impact

The span used is 1877 to 1917. The coarse band is 19c.

## Childhood and education

The drawing school and the sister's death in 1862 are in the article [S1]. The church thought of 1862 is not the adult score.

## Adult working worldview

If religious means practices and dogmas, he says he is not [S2]. In his sense, religion is the adoration of the unknown force that maintains the universal laws and preserves the types of beings [S2]. The force is not located. A stays below the bar. The laws are universal, and he does not say they never break, so B is 3, with 4 as the alternative.

## Heritage (context only)

A Paris birth is stated [S1]. It does not set the code.

## Timing

He was 37 in 1877 [S1]. The conversation is 1911, inside the span.

## Lane B notes (labeled belief model)

Sculpture is not a formal system [S1]. The force is not identified with nature [S2]. Not a completed mid-basin case. Belief, not a finding.

## Open questions

A letter that locates the force, or that rules exceptions out. The full name on the page header.

## Research log

- 2026-12-31: Re-read the Gutenberg English of the religion answer. A stays below the bar.
- 2026-12-12: Read Bazin's Britannica article body, skipping the Top Questions, the French text of L'Art (1911), and the Gutenberg English of the same book.
