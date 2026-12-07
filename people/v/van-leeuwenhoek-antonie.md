---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-07)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-07
  last_updated: 2026-12-07
  change_log:
    - {date: 2026-12-07, by: "Grok Bot", summary: "Record created. Life from the Florida State optics timeline. God and the order of living things from Hoole's Select Works, volume 2 (1800), archive OCR, long s restored, not checked against the page images. primary_system CLTHEI at 0.7. A 0 at 0.7. B 3 at 0.7 (alt 4). D 3 at 0.7. E 4 at 0.7. C BELOW_THRESHOLD. mid_basin true at 0.7. Would plot, dark and hollow. The first letter year was not dated. Draft, not reviewed."}

identity:
  id: van-leeuwenhoek-antonie
  display_name: "Antonie van Leeuwenhoek"
  roster:
    canonical_name: "Antonie van Leeuwenhoek"
    rank: 248
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: biology
    field_bucket: "biology / life science"
  full_name: {value: "Antonie van Leeuwenhoek", certainty: 0.7, cites: [{source: S2, locator: "heading"}], how_known: "The Florida State page. Hoole's title page uses Antony."}
  native_name: {value: UNKNOWN, how_known: "The 1688 Gutenberg letter is in Dutch under the name Antoni van Leeuwenhoek. A different script is not involved."}
  aliases:
    - {name: "Antony van Leeuwenhoek", kind: other}
    - {name: "Antoni van Leeuwenhoek", kind: other}

basics:
  birth:
    date: {value: "1632-10-24", certainty: 0.7, cites: [{source: S2, locator: "opening"}], how_known: "Florida State: Delft, 24 October 1632."}
    place: {value: "Delft, Holland", certainty: 0.7, cites: [{source: S2, locator: "opening"}], how_known: "The page's wording."}
  death:
    date: {value: "1723-08-30", certainty: 0.7, cites: [{source: S2, locator: "died"}], how_known: "Florida State: 30 August 1723. The place is not stated."}
    place: {value: UNKNOWN, how_known: "The page gives the day and not the place."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "The page says he wrote to the Royal Society for fifty years and was elected in 1680, and that he learned to grind lenses sometime before 1668. It does not date the first letter or the first published observation. A Dutch letter of 7 September 1688 is on Gutenberg. That is not shown to be the earliest (P39)."}
  era_bucket: {value: "1600 to 1749", certainty: 0.7, cites: [{source: S2, locator: "1632; 1723"}], how_known: "Every adult year of a life from 1632 to 1723 falls in 1600 to 1749 (P39)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S2, locator: "Delft"}], how_known: "The Netherlands are Western Europe in regions.csv. The page says Holland."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S2, locator: "Delft"}], how_known: "He worked in Delft. The letters went to London. The work was done in Holland."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "timeline"}], how_known: "The page's grammar."}
  languages_of_work: {value: [Dutch], certainty: 0.7, cites: [{source: S3, locator: "the letter"}], how_known: "The 7 September 1688 letter on Gutenberg is Dutch, signed Antoni van Leeuwenhoek. Hoole's book is an English translation."}
  occupations: {value: ["fabric merchant", "microscopist", "city official"], certainty: 0.7, cites: [{source: S2, locator: "Delft"}], how_known: "Florida State: fabric merchant, surveyor, wine assayer, and city official, and the microscope work."}

contribution:
  primary_domain: biology
  era_bucket: early_modern
  fields: {value: ["microscopy", "microorganisms"], certainty: 0.7, cites: [{source: S2, locator: "animalcules"}], how_known: "The coarse band is early_modern because the adult years, from the late 1640s to 1723, lie mostly before 1700. The letters continue past 1700. No first-letter year was dated."}
  lasting_original_contributions:
    - {value: "First observations of bacteria, which he called animalcules, and of blood cells and living sperm", kind: discovery, lasting: "Florida State: he was the first to view bacteria, in tooth scrapings, and the first to see blood cells and living sperm. The letters to the Royal Society carried the descriptions.", certainty: 0.7, cites: [{source: S2, locator: "bacteria; blood; sperm"}], how_known: "The page. The letters themselves, apart from Hoole's selection and one 1688 Dutch letter, were not dated here."}
  evidence_of_impact:
    - {value: "Elected a full member of the Royal Society in 1680", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "1680"}], how_known: "Florida State."}
  major_works:
    - {value: "Letters to the Royal Society describing the microscope observations", kind: other, certainty: 0.7, cites: [{source: S2, locator: "fifty years"}], how_known: "Florida State. Hoole's Select Works is a later English selection, not the first printing."}
    - {value: "Letter on the circulation of the blood, 7 September 1688", year: 1688, kind: other, certainty: 0.7, cites: [{source: S3, locator: "title"}], how_known: "Gutenberg Dutch text. Not used for the worldview scores. Not shown to be the earliest letter."}
  honours:
    - {value: "Fellow of the Royal Society", year: 1680, certainty: 0.7, cites: [{source: S2, locator: "1680"}], how_known: "Florida State: a full member, a rank it says was normally reserved for scholars."}
  definition_fit: {value: "clearly meets", rationale: "The first observations of bacteria, blood cells, and living sperm are lasting original discoveries.", certainty: 0.7, cites: [{source: S2, locator: "bacteria"}], how_known: "Florida State."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not stated."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "His father was a basket-maker", role: father, certainty: 0.7, cites: [{source: S2, locator: "father"}], how_known: "Florida State. The name is not given."}
  household_circumstances: {value: UNKNOWN, how_known: "The father's trade is stated. The household is not described."}
  schooling:
    - {value: "Educated as a child in Warmond, then lived with an uncle in Benthuizen", stage: other, certainty: 0.7, cites: [{source: S2, locator: "Warmond"}], how_known: "Florida State. The kind of school is not named."}
    - {value: "Apprenticed in 1648 as a fabric merchant", stage: apprenticeship, years: "1648", certainty: 0.7, cites: [{source: S2, locator: "1648"}], how_known: "Florida State. He was sixteen in 1648."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated. The page says he did not have a university education."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The adult letters are Dutch. The childhood language is not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "The first letter is undated, so the span is unknown (P39). The Hoole passages are from letters of his adult life. No change of view is documented."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "The observations of animalcules show the Creator's order and refute the opinion that living creatures come from corruption.", certainty: 0.7, cites: [{source: S1, locator: "p. 214"}], how_known: "Hoole, volume 2."}
  primary_system: {value: CLTHEI, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "p. 214; p. 344"}], how_known: "Published letters in Hoole's translation, archive OCR, so not 1.0. A personal Creator and Lord who formed the creatures and provides for their propagation. He denies that they arise from corruption. Alternative below the bar if the closes are pious phrases and not a system. Not DEISM: he does not reject revelation. Not CHRIST: he does not name Christ. Not CLASS_THEISM: no argument for a simple necessary being."}
  secondary_system: {value: UNKNOWN, how_known: "No second system in the passages read."}
  candidate_codes_considered:
    - {code: CLTHEI, reason: "For: a personal Creator and Lord, providential care in the formation of the animalcules, and provision for propagation through succeeding ages."}
    - {code: DEISM, reason: "Against: the provision could be read as an original constitution only, but he does not reject revelation, which DEISM requires."}
    - {code: CHRIST, reason: "Against: no church and no Christ in the pages read."}
    - {code: PANT, reason: "Against: the Creator forms the creatures and is Lord of the universe. He is not identified with them."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "p. 214; p. 344"}], how_known: "Hoole's English, archive OCR with long s restored, not checked against the page. Alternative 1 if the providential care is God inside the ongoing order.", alternatives: [{value: 1, note: "Providential care and a provision through succeeding ages can be read as God at work inside the world, not only as its maker at the beginning.", cites: [{source: S1, locator: "p. 214"}]}], rationale: "Transcendent pole: the most wise Creator and Lord of the Universe formed the animalcules, and the infinite wisdom of the Creator is in the formation of all things at the Beginning. He is not the world."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "p. 214; p. 344"}], how_known: "Scored on his account of nature (P6). He is a scientist: the animalcules, the blood, and the sperm are observations of living systems (P30). These sentences are his own, not only the inference. Alternative 4: he states regular propagation and denies generation from corruption, and he does not state an exception, so a reader can take the order as exceptionless.", alternatives: [{value: 4, note: "Regular propagation of all animals and vegetables, and Nature's operations performed in similar ways, with no exception stated. If that is a ban on exceptions, B is 4.", cites: [{source: S1, locator: "p. 344"}]}], rationale: "Leans LIO: Nature's works are regular, species are preserved by that disposition, and living creatures are not produced from corruption. He does not say there is no exception anywhere. Not B 4. Not B 2: providential care is said of the formation and of the provision for propagation, not of repeated breaks in the order."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "He does not state a ledger of reward, punishment, or impersonal moral consequence."}
    D_authority: {value: 3, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "p. 214"}], how_known: "The observations are what he says must convince the reader. Alternative 2 if the Creator is a second authority beside the microscope.", alternatives: [{value: 2, note: "He moves from the observations to the Creator in the same paragraph. If those are two authorities, neither overruling the other, D is 2.", cites: [{source: S1, locator: "p. 214"}]}], rationale: "D 3: what convinces is the repeated observation, against the old opinion that life comes from corruption. He does not cite a text that outranks the microscope, and he does not say the microscope outranks every other domain."}
    E_scope: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "p. 344"}], how_known: "Scored on the world's order (P7). The wish is for the regular propagation of all animals and vegetables, and Nature's operations in similar ways from the fly to the human species.", rationale: "The order covers the living world he has been describing, not one people. No hidden exception is stated."}
  mid_basin: {value: true, certainty: 0.7, cites: [{source: S1, locator: "p. 214; p. 344"}], how_known: "A is 0 and B is 3, both at 0.7 (P4). The alternative on B is 4, which is also at or above 3, so the condition does not depend on picking 3 rather than 4.", rationale: "A creator who is not the world, and a regular propagation of living things. Mid-basin."}
  statements:
    - text: "From all these observations, most plainly we discern the incomprehensible perfection, the exact order, and the inscrutable providential care with which the most wise Creator and Lord of the Universe, has formed the bodies of these Animalcules, which are so minute as to escape our sight, to the end, that the different species of them may be preserved in existence."
      cites: [{source: S1, locator: "p. 214"}]
      context: "Hoole, Select Works, volume 2, after the account of animalcules revived by rain water. The letter's year was not on the pages read around this paragraph."
      axes: [A_locus, B_cause, D_authority]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-07
      note: "Long s and a few OCR confusions restored (exact, most wise, Universe). Not checked against the page image. Hoole's English, not the Dutch."
    - text: "And this most wonderful disposition of Nature with regard to these Animalcules, for the preservation of their species; at the same time that it strikes us with astonishment, must surely convince all of the absurdity of those old opinions, that living creatures can be produced from corruption or putrefaction."
      cites: [{source: S1, locator: "p. 214"}]
      context: "The next sentences of the same passage."
      axes: [B_cause, D_authority]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-07
      note: "Same restoration. Putrefaction is the OCR's putrefaction once the long s is read as s."
    - text: "But I will conclude with this wish, that the eyes of all may be opened to the truth of the regular propagation of all the animals and vegetables on this earth; and to admire the infinite wisdom of the Creator, in the formation of all things at the Beginning, and in the wonderful and infinitely diversified provision made for their propagation through all succeeding ages of the world."
      cites: [{source: S1, locator: "p. 344"}]
      context: "Hoole, volume 2, the close of the volume, after the eyes of the dragon-fly and a minute marine animal."
      axes: [A_locus, B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-07
      note: "Wish, provision, and diversified restore wifh, provilion, and diverlified. Not checked against the page."
  changes_over_life: []
  coder_notes: "Coder's call: CLTHEI rather than DEISM, because revelation is not rejected, and rather than CHRIST, because no church is named. Coder's call: B 3 rather than 4. Coder's call: the first-lasting year stays unknown. Quotes are Hoole's English from archive OCR."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated beyond birth in Delft."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "The first letter is undated (P39)."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The first year is unknown."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "The Hoole passages state a regular order of living things. The letter year was not read. The 1688 Dutch letter was not scored."}
  lio_views_relative_to_major_work: {value: unclear, rationale: "The span is unknown, so the Hoole passages cannot be placed against it.", certainty: 0.5, cites: [{source: S1, locator: "volume 2"}], how_known: "P39."}
  worldview_during_major_work: {value: "The Hoole passages are the account used. Their year inside the working life was not fixed.", certainty: 0.5, cites: [{source: S1, locator: "p. 214; p. 344"}], how_known: "Adult letters. The span is unknown."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The passages are observation and a close, not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S1, locator: "p. 214"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "The Creator forms the creatures and is Lord of the universe. He is not the creatures.", certainty: 0.7, cites: [{source: S1, locator: "p. 214"}], how_known: "His wording in Hoole."}
  reading: "Lane B, as belief, not a finding. A creator and a regular propagation are the mid-basin shape. The fear hypothesis is not applied."
  notes: "The Dutch of these two passages was not opened. Hoole's English is the text scored."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "Hoole's selection and the Florida State page were read. They give a Creator and do not name a church."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in Delft."
  practice_gap:
    gap: unknown
    evidence: "No stated church affiliation to compare."

institutions:
  - {value: "City of Delft", role: "city official; also surveyor and wine assayer", kind: "government or state body", certainty: 0.7, cites: [{source: S2, locator: "Delft"}], how_known: "Florida State. Years not stated."}
  - {value: "Royal Society", role: "fellow, from 1680; correspondent before that", kind: "academy or learned society", years: "from 1680", certainty: 0.7, cites: [{source: S2, locator: "1680"}], how_known: "Florida State."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 248"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The scored sentences are Hoole's 1800 English from archive OCR. Long s was restored. The page images were not checked. The Dutch was not opened."
    - "The letter year for pages 214 and 344 was not found beside the paragraphs."
    - "Death place is not on the Florida State page."
  open_questions:
    - "Date the letter Hoole prints at volume 2, page 214, from a Dutch printing."
    - "The first letter to the Royal Society, for the span and the age."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Antonie van Leeuwenhoek"
    citation: "Leeuwenhoek, Antonie van. The Select Works of Antony van Leeuwenhoek, containing his microscopical discoveries in many of the works of nature. Translated by Samuel Hoole. Vol. 2. London, 1800. Internet Archive OCR: https://archive.org/download/selectworksofant02leeu/selectworksofant02leeu_djvu.txt Pages 214 and 344."
    url: "https://archive.org/details/selectworksofant02leeu"
    accessed: 2026-12-07
    reliability_note: "Hoole's English translation, public domain. Read as archive OCR. Long s restored in the quotations. Not checked against the page images or the Dutch."
    source_quality: "primary / own words"
    used_for: [worldview, lane_b]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "Florida State University, Molecular Expressions"
    citation: "Florida State University, Optical Microscopy Primer. 'Antonie van Leeuwenhoek (1632-1723).' https://micro.magnet.fsu.edu/optics/timeline/people/leeuwenhoek.html"
    url: "https://micro.magnet.fsu.edu/optics/timeline/people/leeuwenhoek.html"
    accessed: 2026-12-07
    reliability_note: "A university teaching page. Used for life dates, posts, and the list of discoveries. It does not quote him on God."
    source_quality: other
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Antoni van Leeuwenhoek"
    citation: "Leeuwenhoek, Antoni van. Den waaragtigen omloop des bloeds. Letter of 7 September 1688. Project Gutenberg eBook 18929. https://www.gutenberg.org/files/18929/18929-h/18929-h.htm"
    url: "https://www.gutenberg.org/files/18929/18929-h/18929-h.htm"
    accessed: 2026-12-07
    reliability_note: "A Gutenberg text of a Dutch letter. Used for the language and for the date 1688. Not used to score the axes."
    source_quality: "primary / own words"
    used_for: [basics, contribution]
  - id: S4
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-07
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Antonie van Leeuwenhoek

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Antonie van Leeuwenhoek ground single lenses and, in letters to the Royal Society, described bacteria, blood cells, and living sperm [S2]. In Hoole's English of those letters he credits a Creator and Lord with the order of the animalcules, and he denies that living creatures come from corruption [S1]. primary_system CLTHEI at 0.7. A 0 at 0.7. B 3 at 0.7 (alternative 4). mid_basin true at 0.7. He would plot, dark and hollow. The chart image was not redrawn.

## Life and work

He was born in Delft on 24 October 1632 and died on 30 August 1723 [S2]. The page does not give the place of death. He was a fabric merchant and a city official, learned to grind lenses sometime before 1668, and was a fellow of the Royal Society from 1680 [S2].

## Contribution and impact

The lasting discoveries are the animalcules, the blood cells, and living sperm, sent to the Royal Society in letters [S2]. The first letter is not dated in the pages read, so the year and the age stay unknown. A Dutch letter of 7 September 1688 is one dated piece and is not treated as the earliest [S3]. The coarse band for the adult life is early_modern.

## Childhood and education

His father was a basket-maker. He was taught at Warmond, lived with an uncle at Benthuizen, and was apprenticed as a fabric merchant in 1648 [S2]. No childhood religion is stated.

## Adult working worldview

From the observations, he writes, one discerns the exact order and the providential care with which the Creator and Lord of the Universe formed the animalcules, so that the species would continue [S1]. That disposition shows the absurdity of producing living creatures from corruption [S1]. He closes the volume by wishing that people see the regular propagation of all animals and vegetables, and the Creator's formation of all things at the Beginning, with provision for the ages after [S1]. The Dutch of these paragraphs was not opened. The archive OCR was not checked against the page.

## Heritage (context only)

Not stated.

## Timing

The span is unknown because the first letter is undated [S2]. The scored passages are adult letters whose year was not beside the paragraph [S1].

## Lane B notes (labeled belief model)

A creator, and a regular propagation. Not the circle. Belief, not a finding.

## Open questions

The Dutch date of the page 214 letter. The first Royal Society letter.

## Research log

- 2026-12-07: Read the Florida State timeline, Hoole volume 2 in archive OCR (pages 214 and 344), and the Gutenberg Dutch letter of 7 September 1688 for the language and the date only. Did not open the Dutch of the scored passages or the page images.
