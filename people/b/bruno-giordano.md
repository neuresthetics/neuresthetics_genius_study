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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Record created. Life from SEP (Knox, rev. 2024) and the Britannica Kids students article. Heroic Enthusiasts read in L. Williams's Gutenberg English. A 2 at 0.5: God is in things, and the absolute light is not the world. PANENT at 0.5. B 3 at 0.5 from SEP's reconstruction of inviolable laws (P49). Would plot faded. Draft, not reviewed."}

identity:
  id: bruno-giordano
  display_name: "Giordano Bruno"
  roster:
    canonical_name: "Giordano Bruno"
    rank: 306
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Giordano Bruno", certainty: 0.7, cites: [{source: S1, locator: "Giordano Bruno"}, {source: S2, locator: "Giordano Bruno"}], how_known: "SEP and Britannica. SEP says the birth name was Filippo Bruno, and that he took the name Giordano on entering the Dominican convent."}
  native_name: {value: "Filippo Bruno", certainty: 0.7, cites: [{source: S1, locator: "Filippo Bruno"}], how_known: "SEP. One source for the birth name."}
  aliases:
    - {name: "Filippo Bruno", kind: "birth name", cites: [{source: S1, locator: "Filippo Bruno"}]}

basics:
  birth:
    date: {value: "1548", certainty: 0.7, cites: [{source: S1, locator: "January or February 1548"}, {source: S2, locator: "born in 1548"}], how_known: "SEP gives January or February 1548. Britannica gives 1548. The year is agreed. The month is SEP only, so it is not in the value."}
    place: {value: "Nola, near Naples", modern_name: "Nola, Italy", polity_then: "Kingdom of Naples", certainty: 1.0, cites: [{source: S1, locator: "Nola"}, {source: S2, locator: "Nola, near Naples"}], how_known: "SEP and Britannica agree."}
  death:
    date: {value: "1600-02-17", certainty: 1.0, cites: [{source: S1, locator: "17 February 1600"}, {source: S2, locator: "February 17, 1600"}], how_known: "SEP and Britannica agree on the day."}
    place: {value: "Campo de' Fiori, Rome", modern_name: "Rome, Italy", polity_then: "Papal States", certainty: 1.0, cites: [{source: S1, locator: "Campo de' Fiori"}, {source: S2, locator: "burned at the stake"}], how_known: "SEP names the Campo de' Fiori. Britannica says he was burned after the Roman trial. The city is Rome in both."}
  first_lasting_contribution_year: {value: 1582, certainty: 0.7, cites: [{source: S1, locator: "On the Shadows of the Ideas, dated 1582"}], how_known: "SEP: the earliest surviving philosophical work is dated 1582. One source. The Italian dialogues of 1584 are later."}
  era_bucket: {value: "1400 to 1599", certainty: 0.7, cites: [{source: S1, locator: "1582"}], how_known: "Derived from first_lasting_contribution_year (1582) under P2."}
  region_of_birth: {value: "Southern Europe", certainty: 1.0, cites: [{source: S1, locator: "Nola"}, {source: S2, locator: "Nola"}], how_known: "Nola is in modern Italy. Italy is Southern Europe in regions.csv."}
  region_of_work: {value: "Southern Europe", certainty: 0.5, cites: [{source: S1, locator: "Italy"}, {source: S2, locator: "England"}], how_known: "He worked in Italy, France, Switzerland, England, and Germany. The birth and the death are in Italy. Held at 0.5 because the working years are spread across regions."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "he"}], how_known: "Britannica uses he."}
  languages_of_work: {value: ["Italian", "Latin"], certainty: 0.7, cites: [{source: S1, locator: "Italian and Latin works"}], how_known: "SEP."}
  occupations: {value: ["philosopher", "Dominican friar", "teacher"], certainty: 0.7, cites: [{source: S1, locator: "Dominican"}, {source: S2, locator: "philosopher"}], how_known: "SEP and Britannica."}

contribution:
  primary_domain: philosophy
  era_bucket: early_modern
  fields: {value: ["philosophy", "cosmology"], certainty: 0.7, cites: [{source: S1, locator: "new philosophy"}, {source: S2, locator: "infinite universe"}], how_known: "SEP and Britannica. The dated window runs from 1582 to the death in 1600. Most of those years fall in early_modern."}
  lasting_original_contributions:
    - {value: "On the Shadows of the Ideas", year: 1582, kind: work, lasting: "SEP calls it the earliest surviving philosophical work and says it hints at heliocentrism and divine immanence.", certainty: 0.7, cites: [{source: S1, locator: "1582"}], how_known: "SEP. One source. The book was not opened."}
    - {value: "The Ash Wednesday Supper, and On the Infinite Universe and Worlds", year: 1584, kind: work, lasting: "SEP: the first detailed statement of the infinite universe. Britannica names On the Infinite Universe and Worlds among the important works.", certainty: 1.0, cites: [{source: S1, locator: "1584"}, {source: S2, locator: "On the Infinite Universe and Worlds"}], how_known: "SEP and Britannica. The books were not opened in this run."}
    - {value: "The Heroic Enthusiasts", year: 1585, kind: work, lasting: "SEP lists it among the Italian dialogues. The Diana passage was read in an English translation.", certainty: 0.7, cites: [{source: S1, locator: "De gli eroici furori"}, {source: S3, locator: "shadow, its Diana"}], how_known: "SEP for the work. The English translation for the passage used."}
  evidence_of_impact:
    - {value: "SEP treats the infinite, animate universe and the account of God in things as a lasting philosophical position, later taken up in the pantheism controversy.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "opening; Afterlife"}], how_known: "SEP."}
  major_works:
    - {value: "On the Infinite Universe and Worlds", year: 1584, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1584"}, {source: S2, locator: "On the Infinite Universe and Worlds"}], how_known: "SEP and Britannica."}
    - {value: "The Expulsion of the Triumphant Beast", year: 1584, kind: book, certainty: 0.7, cites: [{source: S2, locator: "Expulsion of the Triumphant Beast"}], how_known: "Britannica. SEP cites the Italian text. The dialogue was not opened in this run."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The infinite-universe cosmology and the metaphysics of God in things are lasting original work.", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "SEP."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "SEP names the parents and does not describe the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father Giovanni Bruno, a soldier of modest circumstances.", name: "Giovanni Bruno", role: father, certainty: 0.7, cites: [{source: S1, locator: "Giovanni Bruno"}], how_known: "SEP. One source."}
    - {value: "Mother Fraulissa Savolina.", name: "Fraulissa Savolina", role: mother, certainty: 0.7, cites: [{source: S1, locator: "Fraulissa Savolina"}], how_known: "SEP. One source."}
  household_circumstances: {value: "A soldier's household of modest circumstances at Nola.", certainty: 0.7, cites: [{source: S1, locator: "modest circumstances"}], how_known: "SEP."}
  schooling:
    - {value: "Humanities, logic, and dialectics at Naples, then the Dominican convent of San Domenico Maggiore from about age seventeen.", stage: other, run_by: "religious body", certainty: 0.7, cites: [{source: S1, locator: "San Domenico Maggiore"}, {source: S2, locator: "Dominican monastery in 1565"}], how_known: "SEP and Britannica."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Logic and dialectics are named. Euclid or formal proof before 17 is not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated. The adult works are in Italian and Latin."}
  notable_events:
    - {value: "Entered the Dominican convent in 1565.", certainty: 0.7, cites: [{source: S1, locator: "seventeen"}, {source: S2, locator: "1565"}], how_known: "SEP and Britannica."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1582-1600", certainty: 0.7, cites: [{source: S1, locator: "1582; 17 February 1600"}], how_known: "Same span as timing.major_work_period. From the Shadows of the Ideas to the death. The period does not run past death (P30)."}
  nominal_affiliations:
    - {value: "Dominican friar and priest from 1572. He fled the convent in 1576 and was excommunicate.", years: "1572-1576", certainty: 0.7, cites: [{source: S1, locator: "priest"}, {source: S2, locator: "ordained a priest in 1572"}], how_known: "SEP and Britannica. Membership is not the working code."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that sets natural philosophy against religion in those words. SEP reports a denial of miracles. That denial was not read in his own text in this run."}
  primary_system: {value: PANENT, basis: scholarly_reconstruction, certainty: 0.5, cites: [{source: S1, locator: "God is immediately in all things but all things are not immediately in God"}, {source: S3, locator: "shadow, its Diana"}], how_known: "P49 cap for the SEP reconstruction, and the English Heroic Enthusiasts is an unofficial web copy of a translation. PANENT: a divine reality that includes the world and exceeds it (S6). SEP: God is immediately in all things, and all things are not immediately in God. The universe is an image of an inaccessible divine face. PANT is not used: SEP says Deus sive natura does not fit in any simple sense."}
  secondary_system: {value: UNKNOWN, how_known: "No second system. The Hermetic and Neoplatonic sources are materials inside one philosophy."}
  candidate_codes_considered:
    - {code: PANENT, reason: "For: God is in all things, and the hidden God exceeds the universe. S6: PANENT when the writing keeps a divine reality that includes the world but exceeds it."}
    - {code: PANT, reason: "Against: SEP refuses a simple identity of God and Nature. The universe is a second god, an image, a mirror. The two-part PANT test is not met on the pages read."}
    - {code: CHRIST, reason: "Against: he was a Dominican, then fled. SEP reports mockery of the Eucharist and a denial of miracles. The working metaphysics is not the religion as confessed."}
    - {code: CLASS_THEISM, reason: "Against: God is immediately in all things, not a first cause known only as distinct from the world."}
    - {code: ATHE, reason: "Against: the pages keep a God. An immanent divine order is not labeled as no higher power."}
  lio_axes:
    A_locus: {value: 2, basis: written_profession, certainty: 0.5, support: corroborated, cites: [{source: S3, locator: "shadow, its Diana"}, {source: S1, locator: "Nature is God in things"}], how_known: "The Heroic Enthusiasts say the absolute light cannot be seen, only its shadow, the world, the universe, nature which is in things. That keeps a divine light beyond the world and a nature that is divine in things. SEP: Nature is God in things, and God is immediately in all things but all things are not immediately in God. Certainty 0.5 because the English is an unofficial web copy, the Italian was not opened, and a named alternative keeps the score off 0.7. Alternative 3 if the shadow is the whole locus and the hidden God is only a way of speaking. Alternative 1 if the inaccessible light is the locus and immanence is only presence.", alternatives: [{value: 3, note: "If 'nature, which is in things' is the locus, A is 3. The same sentence still withholds the absolute light.", cites: [{source: S3, locator: "absolute light"}]}, {value: 1, note: "If the inaccessible divine face is the locus, A is 1. The sentence also places divinity in things.", cites: [{source: S1, locator: "inaccessible divine face"}]}], rationale: "Mixed. A hidden God, and God in things. Not A 4: the absolute light is not identified with the world. Not A 0: God is in things. An immanent divine presence is not scored as no higher power."}
    B_cause: {value: 3, basis: scholarly_reconstruction, certainty: 0.5, cites: [{source: S1, locator: "laws of nature were, essentially, God in things, they were inviolable"}], how_known: "Scored on the account of nature (P6). He is not a scientist under P30: the lasting work is philosophy and cosmology, not a listed theory of a physical system scored as working science. P49: SEP reconstructs a denial of miracles, and says the laws of nature, as God in things, were inviolable. The Latin was not opened. No no-exception sentence of his was verified in this run, so not 4. Alternative 4 if inviolable laws are a ban on every exception. Alternative 2 if divine providence sustaining the principal bodies is a live exception.", alternatives: [{value: 4, note: "If inviolable laws of nature rule out every exception, B is 4. The sentence was read in SEP, not in his Latin.", cites: [{source: S1, locator: "inviolable"}]}, {value: 2, note: "SEP says he tended to think the principal bodies were sustained by divine providence, and that he was uncertain. If that is a live exception in events, B is 2.", cites: [{source: S1, locator: "divine providence"}]}], rationale: "Leans LIO. A reconstructed lawful nature, with miracles denied. Not B 4, because the no-exception wording was not verified in his own text. Not scored as no higher power: the laws are God in things."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "SEP says philosophers did not need Scripture's threats of retribution and promises of future rewards. That is a report of his ethics. A scored ledger was not taken from his own text in this run."}
    D_authority: {value: BELOW_THRESHOLD, how_known: "SEP says he taught philosophy without the trammels of revealed truths, and that he denied miracles as testimony to the faith. That bears on authority. The sentences were not read in his own text here, so D stays below the bar.", note: "The SEP report was the passage checked."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "SEP says divinity is communicated to every species according to its capacity, and that the same laws are God in things. That bears on one order for every kind. The Expulsion dialogue was not opened, so E stays below the bar.", note: "The SEP report of the Egyptian passage was the item checked."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 2 at 0.5 and B is 3 at 0.5. The true branch needs A at most 1. The false branch needs A at least 3, or A at most 1 with B at most 1. A is 2, so the test has no branch. Both axes are also only at 0.5 (P4, P6).", note: "He would plot faded. The test has no branch for A 2. That was not decided."}
  statements:
    - text: "But yet, to no one does it seem possible to see the sun, the universal Apollo, the absolute light through supreme and most excellent species; but only its shadow, its Diana, the world, the universe, nature, which is in things, light which is in the opacity of matter, that is to say, so far as it shines in darkness."
      cites: [{source: S3, locator: "Part the Second, the hunt"}]
      date: "1585"
      context: "The Heroic Enthusiasts, Part the Second. L. Williams's English. The speaker is the dialogue's account of the search for divine truth."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Gutenberg eBook 19833. Not checked against the 1585 Italian. One TODO: map the locator to a printed edition. P42: if this sentence is a character's speech rather than the author's adopting voice, the score would rest on SEP alone."
  changes_over_life:
    - {value: "Dominican profession, then flight from the convent in 1576. The philosophical works of the 1580s are the working years scored here.", year: 1576, certainty: 0.7, cites: [{source: S1, locator: "fled the convent in early 1576"}], how_known: "SEP."}
  coder_notes: "Coder's call: PANENT rather than PANT, because SEP keeps a hidden God beyond the universe. A is 2. The mid_basin test has no branch for A 2; with both axes at 0.5 the field is BELOW_THRESHOLD. He would plot faded. The Expulsion and the Infinite Universe were not opened. An immanent divine order is not labeled as no higher power."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Italian, of Nola.", certainty: 0.7, cites: [{source: S1, locator: "Nola"}, {source: S2, locator: "Italian"}], how_known: "SEP and Britannica. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The household religion is not stated. The later Dominican profession is adult."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1582-1600", certainty: 0.7, cites: [{source: S1, locator: "1582; 1600"}], how_known: "From the Shadows of the Ideas to the death."}
  age_at_first_lasting_contribution: {value: 34, certainty: 0.7, cites: [{source: S1, locator: "1548; 1582"}], how_known: "1582 minus 1548. No month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "The Heroic Enthusiasts passage is 1585. Earlier works, including the Shadows of the Ideas, were not read for an earlier LIO-type sentence. Cap would apply if a year were set."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "The 1585 dialogue falls inside 1582-1600.", certainty: 0.5, cites: [{source: S3, locator: "1585"}], how_known: "The English title page dates the work. Earlier works not read."}
  worldview_during_major_work: {value: "God in things, and a hidden God whose shadow is the universe.", certainty: 0.5, cites: [{source: S1, locator: "Section 7"}, {source: S3, locator: "Diana"}], how_known: "SEP and the English dialogue."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The cosmology is infinite and animate. A definition-to-consequence geometric method was not scored from the pages read.", certainty: 0.5, cites: [{source: S1, locator: "infinite"}], how_known: "SEP. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Naples"}], how_known: "The pages read. Lane B only."}
  circle_present: {value: "partly", rationale: "God is in things, and the universe is an image of God. SEP refuses a simple identity of God and Nature.", certainty: 0.5, cites: [{source: S1, locator: "Not in any simple sense"}], how_known: "SEP. Lane B only."}
  reading: "Lane B, as belief, not a finding. An immanent divine order with a hidden God is not scored as the full circle. The fear hypothesis is not applied. The execution is Lane A public record."
  notes: "The philosophy is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_catholic
    detail: "Ordained a Dominican priest in 1572. He later fled the order. The working philosophy is scored separately."
    cites: [{source: S1, locator: "priest"}, {source: S2, locator: "ordained a priest in 1572"}]
  conformity_pressure:
    level: severe
    evidence: "The Roman Inquisition consigned him to the secular arm, and he was burned at Rome on 17 February 1600 as an impenitent heretic."
    cites: [{source: S1, locator: "burned alive"}, {source: S2, locator: "burned at the stake"}]
  practice_gap:
    gap: mixed
    evidence: "The priestly ordination matches the Catholic affiliation. SEP reports mockery of the Eucharist and a denial of miracles. Those reports are the scholar's, and the mixed gap records both the office and the contrary public teaching as SEP describes it."
    cites: [{source: S1, locator: "Eucharist; denial of miracles"}]

institutions:
  - {value: "San Domenico Maggiore, Naples", role: "Dominican friar", years: "1565-1576", kind: "religious body", certainty: 0.7, cites: [{source: S1, locator: "San Domenico Maggiore"}], how_known: "SEP."}
  - {value: "University of Toulouse", role: "teacher of philosophy", years: "1579-1581", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Toulouse"}], how_known: "SEP."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 306"}], how_known: "The study roster."}
  controversies:
    - {value: "Whether Bruno's God is identical with Nature is disputed. SEP says the identity does not hold in any simple sense.", certainty: 0.7, cites: [{source: S1, locator: "Not in any simple sense"}], how_known: "SEP."}
  data_quality_flags:
    - "The Heroic Enthusiasts were read in an unofficial English web copy. The Italian was not opened."
    - "The Expulsion and On the Infinite Universe were not opened. The Nature-is-God-in-things formula is cited from SEP."
    - "Region of work is held at 0.5 because the career crosses several study regions."
  open_questions:
    - "An Italian or scholarly English check of the Diana passage, and of the inviolable-laws sentence."
    - "Whether the Expulsion dialogue adopts the Egyptian formula in the author's own voice."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Dilwyn Knox, Stanford Encyclopedia of Philosophy"
    year: 2024
    citation: "Knox, Dilwyn. Giordano Bruno. Stanford Encyclopedia of Philosophy. First published 30 May 2018. Substantive revision 12 March 2024. Born January or February 1548 at Nola. Burned 17 February 1600. Nature is God in things. God is immediately in all things but all things are not immediately in God. https://plato.stanford.edu/entries/bruno/"
    url: "https://plato.stanford.edu/entries/bruno/"
    accessed: 2026-12-31
    reliability_note: "A signed scholarly encyclopedia entry. Used for the life, the trial, and the reconstruction of God, Nature, and the laws."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions, heritage, religion_conformity]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica, Britannica Kids students"
    citation: "Giordano Bruno. Britannica Kids students article. Born 1548 at Nola. Dominican priest in 1572. On the Infinite Universe and Worlds, 1584. Burned 17 February 1600. https://kids.britannica.com/students/article/Giordano-Bruno/310427"
    url: "https://kids.britannica.com/students/article/Giordano-Bruno/310427"
    accessed: 2026-12-31
    reliability_note: "A Britannica reference article. Used for the life dates, the ordination, and the named books. The body was read."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, religion_conformity]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Giordano Bruno, translated by L. Williams"
    year: 1585
    citation: "Bruno, Giordano. The Heroic Enthusiasts, Part the Second. Translated by L. Williams. Project Gutenberg eBook 19833. The absolute light, and its shadow, the world, the universe, nature which is in things. https://www.gutenberg.org/cache/epub/19833/pg19833-images.html"
    url: "https://www.gutenberg.org/cache/epub/19833/pg19833-images.html"
    accessed: 2026-12-31
    reliability_note: "An unofficial web copy of an English translation. Not checked against the Italian. One TODO: map the locator to a printed edition."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing]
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

# Giordano Bruno

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Giordano Bruno was born in 1548 at Nola and burned at Rome on 17 February 1600 [S1][S2]. The lasting work is the infinite-universe philosophy of the 1580s [S1][S2]. In the Heroic Enthusiasts the absolute light is not seen; its shadow is the world, nature which is in things [S3]. SEP says Nature is God in things, and that God exceeds the universe [S1]. A is 2 at 0.5. B is 3 at 0.5. He would plot faded. The chart image was not redrawn.

## Life and work

Dominican priest, flight in 1576, then teaching and writing in Italy, France, England, and Germany [S1][S2]. Arrested at Venice, tried at Rome, burned in 1600 [S1][S2].

## Contribution and impact

The span used is 1582 to 1600. The coarse band is early_modern.

## Childhood and education

Nola, then Naples and the Dominican convent [S1][S2].

## Adult working worldview

God is in things, and the hidden God is not exhausted by the world [S1][S3]. A is 2 at 0.5. SEP reconstructs inviolable laws and a denial of miracles [S1]. B is 3 at 0.5. The code is PANENT at 0.5. He would plot faded. An immanent divine order is not labeled as no higher power.

## Heritage (context only)

Italian, of Nola [S1][S2]. Context only.

## Timing

He was 34 in 1582 [S1].

## Lane B notes (labeled belief model)

God in things is not scored as the full circle, because SEP keeps a God beyond the universe [S1]. Belief, not a finding.

## Open questions

An Italian check of the Diana passage and of the laws sentence. The Expulsion dialogue.

## Research log

- 2026-12-31: Read SEP Bruno (Knox), the Britannica Kids students article, and the Heroic Enthusiasts Part the Second in Williams's Gutenberg English. The Expulsion and the Infinite Universe were not opened.
