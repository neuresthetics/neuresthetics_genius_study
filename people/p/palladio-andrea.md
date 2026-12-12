---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-12
  change_log:
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from Richardson's Britannica article body. A 0 and B 3, both at 0.7, from the English text of the fourth book's preface: maker of all things, and the world a machine whose motion preserves itself, completed by one word. Alternative B 4. mid_basin true at 0.7. Would plot dark. Draft, not reviewed."}

identity:
  id: palladio-andrea
  display_name: "Andrea Palladio"
  roster:
    canonical_name: "Andrea Palladio"
    rank: 243
    F: 2
    models: [Claude, Gemini]
    band: "extended (2)"
    status: core
    field: architecture
    field_bucket: arts
  full_name: {value: "Andrea Palladio", certainty: 0.7, cites: [{source: S1, locator: "Andrea Palladio"}], how_known: "Richardson's article body. The page's name line also gives Andrea di Pietro della Gondola. That line was not used as a second source."}
  native_name: {value: UNKNOWN, how_known: "The article says the name Palladio was given to him. The birth name is on the page header and was not taken from the body."}
  aliases: []

basics:
  birth:
    date: {value: "1508-11-30", certainty: 0.7, cites: [{source: S1, locator: "Nov. 30, 1508"}], how_known: "The article body, in the opening sentence. One source."}
    place: {value: "Padua, Republic of Venice", modern_name: "Padua, Italy", polity_then: "Republic of Venice", certainty: 0.7, cites: [{source: S1, locator: "Republic of Venice"}], how_known: "The article."}
  death:
    date: {value: "1580-08", certainty: 0.7, cites: [{source: S1, locator: "August 1580"}], how_known: "The article gives the month and the year, not the day. It also says he died aged 71."}
    place: {value: "Vicenza", modern_name: "Vicenza, Italy", polity_then: "Republic of Venice", certainty: 0.7, cites: [{source: S1, locator: "Vicenza"}], how_known: "The article names Vicenza. The republic is the polity of the birth sentence. The death sentence does not repeat it."}
  first_lasting_contribution_year: {value: 1540, certainty: 0.7, cites: [{source: S1, locator: "about 1540"}], how_known: "The article says that in about 1540 he designed his first villa, at Lonedo, and his first palace, in Vicenza. I quattro libri is 1570."}
  era_bucket: {value: "1400 to 1599", certainty: 0.7, cites: [{source: S1, locator: "about 1540"}], how_known: "1540 is in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Padua"}], how_known: "Italy is Southern Europe in regions.csv."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Vicenza"}], how_known: "Vicenza, Venice, and the Roman visits. The visits are not a move of the work."}
  sex_as_recorded: {value: "male", certainty: 1.0, cites: [{source: S1, locator: "he"}, {source: S2, locator: "I shall shew"}], how_known: "The article uses he. The preface is first person. Two sources."}
  languages_of_work: {value: [Italian], certainty: 0.7, cites: [{source: S1, locator: "1570"}], how_known: "I quattro libri is 1570. The text scored here is an English translation of that book."}
  occupations: {value: ["architect", "mason"], certainty: 0.7, cites: [{source: S1, locator: "architect"}], how_known: "The article. He was a mason before the first villa."}

contribution:
  primary_domain: architecture
  era_bucket: early_modern
  fields: {value: ["architecture", "villas", "treatise"], certainty: 0.7, cites: [{source: S1, locator: "about 1540"}, {source: S1, locator: "1570"}], how_known: "From the first villa, about 1540, to I quattro libri in 1570. The coarse band is early_modern. He is not a scientist under P30. The book is not a theory of physical systems."}
  lasting_original_contributions:
    - {value: "Villa Rotonda", year: 1550, kind: work, lasting: "The article calls it the least typical and most widely copied of the villa designs, 1550-51, near Vicenza.", certainty: 0.7, cites: [{source: S1, locator: "1550–51"}], how_known: "The article. The first villa is the one at Lonedo, about 1540."}
    - {value: "I quattro libri dell'architettura", year: 1570, kind: work, lasting: "The article says that at the end of twenty years of building he published it in 1570, a summary of his classical studies, and that it made him one of the most influential figures in Western architecture.", certainty: 0.7, cites: [{source: S1, locator: "1570"}], how_known: "The article. The fourth book is the temples."}
  evidence_of_impact:
    - {value: "The article says the book and the buildings made him one of the most influential figures in Western architecture, and names the later style Palladianism", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "most influential"}], how_known: "Richardson's article."}
  major_works:
    - {value: "I quattro libri dell'architettura", year: 1570, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1570"}], how_known: "The article. The English text of the fourth book's preface was read. The Italian print was not."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The villas and I quattro libri are lasting original works in architecture, and the article marks both.", certainty: 0.7, cites: [{source: S1, locator: "1570"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not stated."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Padua is the birthplace. The household is not described."}
  schooling:
    - {value: "Apprenticed to a sculptor in Padua. At 16 he moved to Vicenza and enrolled in the guild of bricklayers and stonemasons.", stage: apprenticeship, certainty: 0.7, cites: [{source: S1, locator: "age of 16"}], how_known: "The article. 16 is 1524, from the 1508 birth. The month is not used."}
  early_mathematics: {value: UNKNOWN, how_known: "The article says Trissino's pupils studied mathematics. It does not say he did, as a child."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not dated before about 18."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "Count Gian Giorgio Trissino, who noticed him as a mason at Cricoli between 1530 and 1538 and undertook a Humanist education for him.", certainty: 0.7, cites: [{source: S1, locator: "Trissino"}], how_known: "The article. He was already a mason, so this may be after 18. The article says Palladio later called Vitruvius his master and guide."}
  languages_in_childhood: {value: [Italian], certainty: 0.5, cites: [{source: S1, locator: "Padua"}], how_known: "Inferred from Padua and Vicenza. Not named."}
  notable_events:
    - {value: "The name Palladio was given to him, after a Humanist habit, alluding to Pallas Athena and to a character in Trissino's poem.", certainty: 0.7, cites: [{source: S1, locator: "Pallas Athena"}], how_known: "The article."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1540-1570", certainty: 0.7, cites: [{source: S1, locator: "about 1540"}, {source: S1, locator: "1570"}], how_known: "From the first villa to I quattro libri. He died in 1580. The preface is inside the span."}
  nominal_affiliations:
    - {value: "The preface to the fourth book says the almighty and supreme God, maker and giver of all things, ought to be adored in temples, and he is writing on how churches ought to be built.", certainty: 0.7, cites: [{source: S2, locator: "supreme God"}], how_known: "The English text of the 1570 book's fourth preface. No parish office is named in the article."}
  self_described_science_religion_relation: {value: "He calls the world a beautiful machine whose heavens, by continual revolutions, change the seasons as nature requires, and whose motion preserves itself, and he says that machine was completed by one word of God.", certainty: 0.7, cites: [{source: S2, locator: "beautiful machine"}], how_known: "The same preface. Long s is normalized."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "supreme God"}, {source: S2, locator: "churches"}], how_known: "A supreme God to be adored in churches, distinguished from the gods of the ancient temples he is measuring. Not DEISM: he does not reject revelation or the church (P27). Not CLASS_THEISM as the code: the preface is about churches, not an argument from the works alone. Certainty 0.7 because the text is a translation's OCR and CLASS_THEISM is the live alternative.", alternatives: [{value: CLASS_THEISM, note: "The machine of the world and the one word are an argument from the works. If the churches are only the buildings and not the confession, the code is CLASS_THEISM.", cites: [{source: S2, locator: "beautiful machine"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "The ancient gods are the subject of the temples he measures. He does not adopt them."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The supreme God is to be adored in churches, which he is instructing readers to build."}
    - {code: CLASS_THEISM, reason: "The alternative. Maker of the world-machine, known from its order."}
    - {code: DEISM, reason: "Against: churches and adoration, and no rejection of revelation."}
    - {code: PANT, reason: "Against: God completes the machine by a word. He is not the machine."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "maker and giver"}], how_known: "OCR of a translation, so not 1.0. God is the maker and giver of all things, and the world is the machine he completed.", rationale: "At the interventionist pole: a supreme God, maker of all things, not the world. The world is the great temple he finished with a word."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "beautiful machine"}, {source: S2, locator: "one word"}], how_known: "Scored on his account of nature (P6). OCR of a translation. He is not a scientist (P30). The alternative is on the same side of the mid-basin test.", alternatives: [{value: 4, note: "If the one word is only the origin of the machine, and the motion that preserves itself has no exception, B is 4. The word is stated.", cites: [{source: S2, locator: "one word of his"}]}], rationale: "Leans LIO, on nature: the world is a machine. The heavens, by continual revolutions, change the seasons as nature requires, and their motion preserves itself by a harmony. The stated limit is that this great machine was perfectly completed by one word of his. Not B 4 as the value, because that word is stated. Not B 2: he does not say the motion is interrupted."}
    C_ledger: {value: UNKNOWN, how_known: "Continual benefactions are what he says God is to be thanked for. They are not spelled out as a ledger of reward and punishment."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "Vitruvius"}, {source: S2, locator: "supreme God"}], how_known: "The ruins and Vitruvius decide the form of the ancient temples. The supreme God is the one the churches are for.", alternatives: [{value: 1, note: "If the dignity of the God outranks the measured ruins on the form of a church, D is 1. He uses both.", cites: [{source: S2, locator: "ruins"}]}], rationale: "D 2: what he saw, agreeing with Vitruvius, gives the form of the ancient temples. The churches are for the adoration of the supreme God. Neither is said to cancel the other."}
    E_scope: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S2, locator: "continual revolutions"}], how_known: "Scored on the world's order (P7). One machine, and the heavens' motion. Certainty 0.5 because the sentence is the heavens and the seasons, not every kind of being.", alternatives: [{value: 4, note: "If the one machine, with motion that preserves itself, is the whole of E, the score is 4.", cites: [{source: S2, locator: "preserves itself"}]}], rationale: "Leans LIO on the world's order: one machine, the heavens changing the seasons as nature requires. No in-group exception is stated. The limit is that the sentence is the heavens."}
  mid_basin: {value: true, certainty: 0.7, cites: [{source: S2, locator: "maker and giver"}, {source: S2, locator: "beautiful machine"}], how_known: "A is 0 at 0.7. B is 3 at 0.7, and the named alternative 4 is also at least 3. Both sides of the true branch hold (P4, P30). The certainty is the text's, 0.7, because it is one translation and the page images were not viewed.", note: "The B alternative does not leave the branch."}
  statements:
    - text: "If we consider this beautiful machine of the world, with how many wonderful ornaments it is filled, and how the heavens, by their continual revolutions, change the seasons according as nature requires, and their motion preserves itself by the sweetest harmony of temperature; we cannot doubt, but that the little temples we make, ought to resemble this very great one, which, by his immense goodness, was perfectly completed with one word of his."
      cites: [{source: S2, locator: "beautiful machine"}]
      date: "1570"
      context: "Preface to the fourth book, on why churches should be built with the greatest care. He has just called God the maker and giver of all things, the almighty and supreme God."
      axes: [A_locus, B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-12
      note: "Long s normalized. The text is an English translation. The Italian of 1570 was not opened. Page images were not viewed."
  changes_over_life: []
  coder_notes: "Coder's call: A 0 and B 3, both at 0.7, and the B alternative 4 stays on the true side of the test, so mid_basin is true at 0.7. He would plot dark, on one translation, so the dot would be hollow. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Padua and the Veneto are stated. No further label was read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1540-1570", certainty: 0.7, cites: [{source: S1, locator: "about 1540"}, {source: S1, locator: "1570"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 32, certainty: 0.7, cites: [{source: S1, locator: "1508"}, {source: S1, locator: "about 1540"}], how_known: "1540 minus 1508. The villa year is 'about'. The birth day is not used."}
  first_evidence_of_lio_type_views: {value: "1570: the preface to the fourth book", certainty: 0.7, cites: [{source: S2, locator: "1570"}], how_known: "B is 3 in that preface. No earlier sentence at 3 or 4 was read."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1570 is the end of the span used.", certainty: 0.7, cites: [{source: S1, locator: "1570"}], how_known: "The book date."}
  worldview_during_major_work: {value: "The 1570 preface is the end of the span: maker of the world-machine, motion that preserves itself, one word of completion. No earlier reversal was read.", certainty: 0.7, cites: [{source: S2, locator: "beautiful machine"}], how_known: "The villas were not read for a different view."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The article says the designs in the book are marked with dimensions according to mathematical ratios based on the musical intervals, so that a building would sit in a universal mathematical order.", certainty: 0.7, cites: [{source: S1, locator: "mathematical ratio"}], how_known: "The article. Lane B only. The plates were not opened."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1570"}], how_known: "The ratios are in the 1570 book. The article does not date them to childhood."}
  circle_present: {value: "no", rationale: "God completes the world-machine by a word. He is not the machine.", certainty: 0.7, cites: [{source: S2, locator: "one word"}], how_known: "The preface. Lane B only."}
  reading: "Lane B, as belief, not a finding. A maker outside the world-machine, with the heavens' motion preserving itself and one word of completion, is the shape of the preface. The ratios are the form. The fear hypothesis is not applied."
  notes: "The ancient temples are measured. They are not the confession."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_other
    detail: "The preface says the almighty and supreme God ought to be adored in churches, which he is telling the reader how to build. The pages read do not use the word Catholic."
    cites: [{source: S2, locator: "supreme God"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in Vicenza or Venice in his years."
  practice_gap:
    gap: aligned
    evidence: "The preface is his own instruction to build churches for that God. No text in the pages read rejects it."
    cites: [{source: S2, locator: "churches"}]

institutions:
  - {value: "Guild of bricklayers and stonemasons, Vicenza", role: "enrolled at about 16", kind: other, certainty: 0.7, cites: [{source: S1, locator: "guild"}], how_known: "The article."}
collaborators:
  - {value: "Gian Giorgio Trissino, who gave him the name Palladio and a Humanist education", relation: "mentor or employer", certainty: 0.7, cites: [{source: S1, locator: "Trissino"}], how_known: "The article. Not on the roster."}
  - {value: "Daniele Barbaro, with whom he reconstructed Roman buildings for the 1556 Vitruvius", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Daniele Barbaro"}], how_known: "The article. Not on the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 243"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The preface is an English translation's text layer. Long s is normalized. Page images were not viewed. The Italian of 1570 was not opened."
  open_questions:
    - "The Italian of the fourth preface, if a word differs from this English."
    - "The day of death. The article gives August 1580."
    - "The birth name on the page header was not taken from the article body."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Margaret Ann Richardson"
    citation: "Richardson, Margaret Ann. 'Andrea Palladio.' Encyclopaedia Britannica. https://www.britannica.com/biography/Andrea-Palladio"
    url: "https://www.britannica.com/biography/Andrea-Palladio"
    accessed: 2026-12-12
    reliability_note: "A signed article. The body was used. The Top Questions box was not used."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Andrea Palladio"
    citation: "Palladio, Andrea. The Four Books of Architecture, book 4, preface to the reader. English translation. Text layer: https://archive.org/stream/gri_33125011569684/gri_33125011569684_djvu.txt The Italian I quattro libri is 1570."
    url: "https://archive.org/details/gri_33125011569684"
    accessed: 2026-12-12
    reliability_note: "His preface, in an English translation. The text used is the Internet Archive text layer. Long s is normalized. Page images were not viewed. The Italian was not opened."
    source_quality: "archive scan (OCR only)"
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

# Andrea Palladio

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Andrea Palladio was born in Padua on 30 November 1508 and died at Vicenza in August 1580 [S1]. I quattro libri dell'architettura is 1570 [S1]. In the preface to the fourth book he calls God the maker and giver of all things, and the world a beautiful machine whose motion preserves itself, completed by one word [S2]. primary_system is CHRIST. A is 0 and B is 3, both at 0.7. mid_basin is true at 0.7. He would plot dark. The chart image was not redrawn.

## Life and work

He was apprenticed in Padua, moved to Vicenza at 16, and was noticed by Trissino [S1]. The first villa is about 1540. The Villa Rotonda is 1550-51 [S1].

## Contribution and impact

The span used is about 1540 to 1570. The coarse band is early_modern. The article says the book and the buildings made him one of the most influential figures in Western architecture [S1].

## Childhood and education

The apprenticeship and the name given by Trissino are the article's account [S1]. They do not set the code.

## Adult working worldview

The supreme God is to be adored in churches [S2]. The world is a machine. The heavens, by continual revolutions, change the seasons as nature requires, and their motion preserves itself [S2]. That machine was completed by one word [S2]. A is 0. B is 3, with 4 as the alternative if the word is only the origin. Both are at 0.7, and both meet the true branch, so mid_basin is true at 0.7.

## Heritage (context only)

Padua and the Veneto are the article's account [S1]. They do not set the code.

## Timing

He was about 32 in 1540 [S1]. The preface is 1570, at the end of the span.

## Lane B notes (labeled belief model)

The article says the book's dimensions follow mathematical ratios taken from musical intervals [S1]. God is not the machine [S2]. Belief, not a finding.

## Open questions

The Italian of the preface. The day of death. The birth name on the page header.

## Research log

- 2026-12-12: Read Richardson's Britannica article body, skipping the Top Questions, and the Internet Archive text layer of the English fourth-book preface. Did not open the Italian of 1570. Did not view the page images.
