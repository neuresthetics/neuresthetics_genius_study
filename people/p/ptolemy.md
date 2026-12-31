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
    - {date: 2026-12-31, by: "Grok Bot", summary: "B moves from 3 at 0.5 to 2 at 0.7. Tetrabiblos I.3, in Robbins's English, says the heavenly motions follow divine unchangeable destiny, and that earthly change is governed by chance and natural sequence, with some events averted when an opposing cause interferes. Alternative 3 if chance and aversion are only limited exceptions. A stays 1 at 0.5. mid_basin stays below the bar because A is 0.5. He would plot faded. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from MacTutor and Britannica Kids. The Almagest preface, in Toomer's translation, says the first cause of the first motion can be thought of as an invisible and motionless deity, completely separated from perceptible reality. A 1 at 0.5. B 3 at 0.5 from the astronomy. Would plot faded and hollow. Draft, not reviewed."}

identity:
  id: ptolemy
  display_name: "Ptolemy"
  roster:
    canonical_name: "Ptolemy"
    rank: 375
    F: 2
    models: [Gemini, Grok]
    band: "extended (2)"
    status: core
    field: astronomy
    field_bucket: astronomy
  full_name: {value: "Claudius Ptolemaeus", certainty: 0.7, cites: [{source: S2, locator: "Claudius Ptolemaeus"}, {source: S1, locator: "Claudius Ptolemy"}], how_known: "Britannica Kids gives the Latin full name. MacTutor gives Claudius Ptolemy."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the Latin and English names. The Greek printing was not opened."}
  aliases:
    - {name: "Ptolemy of Alexandria", kind: other}

basics:
  birth:
    date: {value: "100", certainty: 0.5, cites: [{source: S2, locator: "c. 100 ce"}, {source: S1, locator: "about AD 85"}], how_known: "Britannica Kids says about 100. MacTutor says about 85. Held at 0.5.", approx: true, alternatives: [{value: "85", cites: [{source: S1, locator: "about AD 85"}], note: "MacTutor."}]}
    place: {value: "Egypt", modern_name: "Egypt", polity_then: "Roman Egypt", certainty: 0.5, cites: [{source: S1, locator: "Born about AD 85 Egypt"}, {source: S2, locator: "Egyptian astronomer"}], how_known: "MacTutor gives Egypt as the birth place. Britannica Kids calls him Egyptian and says almost nothing else is known of the life. The city is not settled. Held at 0.5."}
  death:
    date: {value: "170", certainty: 0.5, cites: [{source: S2, locator: "c. 170 ce"}, {source: S1, locator: "about AD 165"}], how_known: "Britannica Kids says about 170. MacTutor says about 165. Held at 0.5.", approx: true, alternatives: [{value: "165", cites: [{source: S1, locator: "about AD 165"}], note: "MacTutor."}]}
    place: {value: "Alexandria, Egypt", modern_name: "Alexandria, Egypt", polity_then: "Roman Egypt", certainty: 0.5, cites: [{source: S1, locator: "Alexandria, Egypt"}], how_known: "MacTutor gives Alexandria. Britannica Kids does not name the death place. One source, and the year is approximate."}
  first_lasting_contribution_year: {value: 150, certainty: 0.5, cites: [{source: S2, locator: "completed about 150 ce"}], how_known: "Britannica Kids dates the Almagest to about 150. MacTutor calls it the earliest of the surviving major works and does not give 150. One source, and the year is approximate.", alternatives: [{value: UNKNOWN, cites: [{source: S1, locator: "earliest of Ptolemy's works"}], note: "If about 150 is not used, the first lasting year stays undated on MacTutor."}]}
  era_bucket: {value: "-500 to 499", certainty: 0.5, cites: [{source: S2, locator: "about 150 ce"}], how_known: "150 is in this bucket (P2). The year is approximate, so the bucket is 0.5."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 0.5, cites: [{source: S1, locator: "Egypt"}], how_known: "Egypt is Middle East and North Africa. The birth place is 0.5, so the region is 0.5."}
  region_of_work: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Alexandria"}, {source: S2, locator: "Alexandria"}], how_known: "Both pages place the work at Alexandria. Egypt is Middle East and North Africa."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "his"}], how_known: "MacTutor uses his."}
  languages_of_work: {value: ["Ancient Greek"], certainty: 0.5, cites: [{source: S1, locator: "original Greek title"}], how_known: "MacTutor gives the original Greek title of the Almagest. Held at 0.5."}
  occupations: {value: ["astronomer", "mathematician", "geographer"], certainty: 1.0, cites: [{source: S1, locator: "astronomers and geographers"}, {source: S2, locator: "astronomer, mathematician, and geographer"}], how_known: "MacTutor and Britannica Kids."}

contribution:
  primary_domain: astronomy
  era_bucket: ancient
  fields: {value: ["astronomy", "mathematical geography"], certainty: 0.7, cites: [{source: S2, locator: "Almagest"}, {source: S1, locator: "Almagest"}], how_known: "The dated window used is 127 to 150. Every year is before 500, so the coarse band is ancient."}
  lasting_original_contributions:
    - {value: "The Almagest, a mathematical theory of the motions of the sun, moon, and planets", year: 150, kind: work, lasting: "MacTutor says the geocentric theory prevailed for 1400 years. Britannica Kids says the Almagest was completed about 150 and that the apparently irregular motions are treated as combinations of regular uniform circular motions.", certainty: 0.7, cites: [{source: S1, locator: "1400 years"}, {source: S2, locator: "about 150 ce"}], how_known: "MacTutor states the lasting use. Britannica Kids dates the book. He is a scientist: this is a theory of the heavenly motions (P30)."}
  evidence_of_impact:
    - {value: "MacTutor: the Almagest determined astronomy as a science from the second century to the late Renaissance.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "late Renaissance"}], how_known: "MacTutor, quoting Grasshoff."}
  major_works:
    - {value: "Almagest", year: 150, kind: book, certainty: 0.5, cites: [{source: S2, locator: "about 150 ce"}], how_known: "Britannica Kids."}
    - {value: "Geography", year: UNKNOWN, kind: book, certainty: 0.7, cites: [{source: S2, locator: "Guide to Geography"}, {source: S1, locator: "Geography"}], how_known: "Both pages name the Geography. Neither dates it in the sentences used."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The planetary theory and the Geography are lasting original work. MacTutor and Britannica Kids treat the Almagest as the culminating astronomical book of its period.", certainty: 0.7, cites: [{source: S2, locator: "culminating achievement"}], how_known: "Britannica Kids."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages read say virtually nothing is known of the life."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Not stated."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "MacTutor says Theon the mathematician was almost certainly Theon of Smyrna, and almost certainly his teacher. The page hedges both steps.", certainty: 0.5, cites: [{source: S1, locator: "Theon of Smyrna"}], how_known: "MacTutor, hedged."}
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "127-150", certainty: 0.5, cites: [{source: S1, locator: "AD 127- 41"}, {source: S2, locator: "about 150 ce"}], how_known: "MacTutor dates the observations from 127 to 141. Britannica Kids dates the Almagest to about 150. The span uses those years. Both ends are approximate."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "He says theology and physics are guesswork, and that mathematics alone gives sure knowledge. Mathematics, he says, can help theology by guessing at the unmoved and separated activity from the motions of the heavens.", certainty: 0.7, cites: [{source: S3, locator: "guesswork than knowledge"}], how_known: "Toomer's translation of Almagest I.1, read in a web PDF. The Greek was not compared."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The preface says the first cause can be thought of as an invisible and motionless deity, and it follows Aristotle's division of theoretical philosophy. It does not say that he confesses that deity, and it calls theology guesswork. CLASS_THEISM was considered and not coded.", note: "The deity sentence is quoted. The hypothetical wording keeps the code below the bar."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CLASS_THEISM, reason: "An unmoved first cause, reached by thought. Against: the sentence is 'can be thought of as', and theology is called guesswork."}
    - {code: ATHE, reason: "Against: the preface treats the unmoved deity as the object of theology."}
  lio_axes:
    A_locus: {value: 1, basis: written_profession, certainty: 0.5, support: single, cites: [{source: S3, locator: "invisible and motionless deity"}], how_known: "Almagest I.1, Toomer. The deity is invisible, motionless, and completely separated from perceptible reality, somewhere up in the highest reaches. The sentence is 'can be thought of as', so not 0.7. Alternative 0 if that separation is the full transcendent pole. Alternative BELOW_THRESHOLD if the sentence only reports Aristotle's scheme.", alternatives: [{value: 0, note: "If completely separated from perceptible reality is a person outside the world, A is 0. The preface says deity, not a person, and the verb is 'can be thought of'.", cites: [{source: S3, locator: "completely separated"}]}, {value: BELOW_THRESHOLD, note: "If the preface only restates Aristotle and does not adopt the deity, A stays below the bar.", cites: [{source: S3, locator: "Aristotle divides"}]}], rationale: "Leans to a transcendent cause. Invisible, motionless, separated from perceptible reality, placed in the highest reaches. Not A 0 as the value: the wording is hypothetical, and the preface does not call the deity a person. Not A 3 or 4: the deity is separated from perceptible reality, not identified with the world."}
    B_cause: {value: 2, basis: written_profession, certainty: 0.7, support: single, cites: [{source: S5, locator: "chance and natural sequence"}], how_known: "Scored on the account of nature (P6). Tetrabiblos I.3 says the heavenly motions follow divine unchangeable destiny, and that earthly change is subject to a mutable fate and governed by chance and natural sequence. Events that are not irresistible can be averted. The web copy of Robbins is not 1.0, and a named alternative keeps the cap at 0.7. The Tetrabiblos refers to the Almagest as already written, so it is not earlier than the span. No change of view is documented (P31). Alternative 3 if chance and aversion are limited exceptions inside one lawful order.", alternatives: [{value: 3, note: "If the heavenly destiny is the account, and chance plus aversion are only limited exceptions, B is 3. He says earthly change is governed by chance, and that some events are easily averted.", cites: [{source: S5, locator: "easily averted"}]}], rationale: "Mixed, and lawfulness that covers only part of nature: the heavens move by unchangeable destiny, and earthly events admit chance, a mutable fate, and causes that can interfere. Not B 4: he denies that separate events are fixed by necessity with no other cause able to interfere. Not B 3: chance and aversion are not stated as one limited exception."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was scored. Tetrabiblos I.1-3 was read for the account of events, and it does not state a ledger of persons."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.5, cites: [{source: S3, locator: "guesswork than knowledge"}], how_known: "The preface. Mathematics gives sure knowledge. Theology remains a division, and mathematics can help it. Alternative 3 if calling theology guesswork leaves it no say.", alternatives: [{value: 3, note: "If theology as guesswork has no remaining authority, D is 3. He still treats theology as a division that mathematics can help.", cites: [{source: S3, locator: "help theology"}]}], rationale: "D 2: mathematics decides the heavenly theory, and theology keeps the unmoved cause as its object. Neither is said to cancel the other. Certainty 0.5 because the preface ranks kinds of knowledge, and a reading that theology has no say is live."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The preface says mathematics is an attribute of all existing things, mortal and immortal. That is the subject of mathematics, not a statement that one causal order covers every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 1 at 0.5. B is 2 at 0.7. The true branch needs A at 0.7 and B at least 3 (P4). A is under that bar.", note: "He would plot faded. If A later reaches 0.7, the test would have no branch, because B is 2. That was not decided."}
  statements:
    - text: "Now the first cause of the first motion of the universe, if one considers it simply, can be thought of as an invisible and motionless deity; the division [of theoretical philosophy] concerned with investigating this [can be called] 'theology', since this kind of activity, somewhere up in the highest reaches of the universe, can only be imagined, and is completely separated from perceptible reality."
      cites: [{source: S3, locator: "invisible and motionless deity"}]
      date: "150"
      context: "Almagest, Book I, chapter 1, the preface to Syrus. Toomer's English. The date is the approximate completion year in Britannica Kids."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-26
      note: "Read in a web PDF of Toomer's translation. The printed pages and the Greek were not compared. The brackets are Toomer's."
    - text: "the first two divisions of theoretical philosophy should rather be called guesswork than knowledge, theology because of its completely invisible and ungraspable nature, physics because of the unstable and unclear nature of matter"
      cites: [{source: S3, locator: "guesswork than knowledge"}]
      date: "150"
      context: "The same preface, after the three divisions."
      axes: [D_authority]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-26
      note: "Same PDF. The sentence ranks theology and physics below mathematics as knowledge."
    - text: "Rather is it true that the movement of the heavenly bodies, to be sure, is eternally performed in accordance with divine, unchangeable destiny, while the change of earthly things is subject to a natural and mutable fate, and in drawing its first causes from above it is governed by chance and natural sequence."
      cites: [{source: S5, locator: "Book I, chapter 3"}]
      context: "Tetrabiblos, Book I, chapter 3, on why foreknowledge can still be useful. The book refers to the Almagest as already given to Syrus. A year is not fixed in the pages read. Robbins's English. He has said that separate events are not fixed by an irrevocable divine command with no other cause able to interfere."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-31
      note: "Read in the LacusCurtius copy of Robbins's Loeb translation. The Greek was not compared. A second web copy of the same translation prints 'rate' where this copy prints 'fate'. The two copies are one translation, so B stays single-source."
  changes_over_life: []
  coder_notes: "Coder's call: A is 1 at 0.5. The deity is separated from perceptible reality, and the sentence is hypothetical. B is 2 at 0.7 from Tetrabiblos I.3. The code stays below the bar. He would plot faded. The chart image was not redrawn."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Britannica Kids says Greek descent. MacTutor says the name indicates descent from a Greek family living in Egypt, and Roman citizenship.", certainty: 0.7, cites: [{source: S2, locator: "Greek descent"}, {source: S1, locator: "Greek family"}], how_known: "Both pages. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "127-150", certainty: 0.5, cites: [{source: S1, locator: "AD 127"}, {source: S2, locator: "about 150 ce"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 50, certainty: 0.5, cites: [{source: S2, locator: "c. 100 ce"}, {source: S2, locator: "about 150 ce"}], how_known: "150 minus 100, no month adjustment (P30). Both years are approximate. If the birth year is 85, the age is 65."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is 2, not 3 or 4. A is 1, not 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No statement was scored at 3 or 4. B is 2.", certainty: 0.7, cites: [{source: S5, locator: "chance and natural sequence"}], how_known: "The Tetrabiblos."}
  worldview_during_major_work: {value: "The preface is part of the Almagest, inside the span. The deity sentence is hypothetical.", certainty: 0.5, cites: [{source: S3, locator: "Book I"}], how_known: "The preface."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The Almagest is a geometric astronomy of circles and spheres.", certainty: 0.7, cites: [{source: S1, locator: "epicycles"}], how_known: "MacTutor. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "Alexandria"}], how_known: "The schooling is not described. Lane B only."}
  circle_present: {value: "no", rationale: "The deity is separated from perceptible reality. He does not identify it with the world.", certainty: 0.5, cites: [{source: S3, locator: "completely separated"}], how_known: "The preface. Lane B only."}
  reading: "Lane B, as belief, not a finding. A separated deity and a regular astronomy would be the mid-basin shape only if both axes cleared 0.7. They do not. The fear hypothesis is not applied."
  notes: "The astronomy is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: none_stated
    detail: "The Almagest preface was read. It discusses a deity as the object of theology and states no cult, priesthood, or civic confession."
    cites: [{source: S3, locator: "theology"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in second-century Alexandria."
  practice_gap:
    gap: unknown
    evidence: "No adult affiliation was stated, so there is nothing to compare."

institutions:
  - {value: "Alexandria", role: "astronomer", years: "127-141", kind: other, certainty: 0.7, cites: [{source: S1, locator: "Alexandria"}, {source: S2, locator: "Alexandria"}], how_known: "MacTutor dates the observations at Alexandria. Britannica Kids says he flourished there. MacTutor says there is no evidence he was anywhere else."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 375"}], how_known: "The study roster."}
  controversies:
    - {value: "MacTutor records charges, from Brahe through R. R. Newton, that some observations in the Almagest were not independently made. The planetary theory is still the lasting work named by both reference pages.", certainty: 0.7, cites: [{source: S1, locator: "Tycho Brahe"}, {source: S2, locator: "Tycho Brahe"}], how_known: "Both pages. Not used to score an axis."}
  data_quality_flags:
    - "Birth and death years differ between MacTutor and Britannica Kids."
    - "The preface was read in a web PDF of Toomer's translation. The Greek was not compared."
    - "Tetrabiblos I.1-3 was read in Robbins's English. The Greek was not compared. A second web copy of the same translation differs on one word."
  open_questions:
    - "A sentence in the Tetrabiblos, or elsewhere, that confesses the deity in the first person. That could raise A or the code."
    - "If A later reaches 0.7 while B stays 2, mid_basin would have no branch. That was not decided."
    - "Whether the hypothetical wording should leave A below the bar. The alternative is named."

sources:
  - id: S1
    type: secondary
    kind: other
    author: "J. J. O'Connor and E. F. Robertson, MacTutor"
    citation: "O'Connor, J. J., and Robertson, E. F. Claudius Ptolemy. MacTutor History of Mathematics. Born about AD 85, Egypt. Died about AD 165, Alexandria. Observations AD 127-141. Almagest. https://mathshistory.st-andrews.ac.uk/Biographies/Ptolemy/"
    url: "https://mathshistory.st-andrews.ac.uk/Biographies/Ptolemy/"
    accessed: 2026-12-26
    reliability_note: "A signed MacTutor biography. Used for the life, the observations, and the lasting use of the Almagest."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions, review]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Alexander Raymond Jones, Britannica Kids"
    citation: "Jones, Alexander Raymond. Ptolemy. Britannica Kids, Scholars. Born c. 100 ce. Died c. 170 ce. Almagest completed about 150 ce. https://kids.britannica.com/scholars/article/Ptolemy/61778"
    url: "https://kids.britannica.com/scholars/article/Ptolemy/61778"
    accessed: 2026-12-26
    reliability_note: "The signed Britannica scholars article, on the Kids site. Used for the dates, the Almagest year, and the regular-motions summary."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing, institutions, review]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Ptolemy, translated by G. J. Toomer"
    year: 1984
    citation: "Ptolemy. Almagest. Translated by G. J. Toomer. Book I, chapter 1. 'the first cause of the first motion of the universe, if one considers it simply, can be thought of as an invisible and motionless deity.' Web PDF of the translation. https://classicalliberalarts.com/resources/PTOLEMY_ALMAGEST_ENGLISH.pdf"
    url: "https://classicalliberalarts.com/resources/PTOLEMY_ALMAGEST_ENGLISH.pdf"
    accessed: 2026-12-26
    reliability_note: "Toomer's translation is the scholarly English Almagest. The copy read is a web PDF. The Greek and the printed pages were not compared."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing, religion_conformity, lane_b]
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
    kind: "published work by the subject"
    author: "Ptolemy, translated by F. E. Robbins"
    year: 1940
    citation: "Ptolemy. Tetrabiblos. Translated by F. E. Robbins. Loeb Classical Library. Harvard University Press, 1940. Book I, chapters 1-3. LacusCurtius copy: https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Ptolemy/Tetrabiblos/1A%2A.html"
    url: "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Ptolemy/Tetrabiblos/1A%2A.html"
    accessed: 2026-12-31
    reliability_note: "Robbins's Loeb translation, read in a web copy. Britannica's scholars article, by Alexander Raymond Jones, attributes the Tetrabiblos to Ptolemy. The Greek was not compared. One translation, so not a second source."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Ptolemy

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Ptolemy was born in Egypt. MacTutor says about AD 85, and Britannica Kids says about 100 [S1] [S2]. He died at Alexandria. MacTutor says about 165, and Britannica Kids says about 170 [S1] [S2]. The Almagest is the lasting work [S1] [S2]. In the preface he says the first cause of the first motion can be thought of as an invisible and motionless deity, completely separated from perceptible reality [S3]. A is 1 at 0.5. B is 2 at 0.7 from the Tetrabiblos. He would plot faded. The chart image was not redrawn.

## Life and work

Alexandria, and observations dated by MacTutor from 127 to 141 [S1] [S2].

## Contribution and impact

The Almagest, about 150 [S2]. The coarse band is ancient.

## Childhood and education

The pages say almost nothing of the childhood [S2].

## Adult working worldview

The deity is invisible, motionless, and separated from perceptible reality [S3]. The Tetrabiblos says the heavens follow unchangeable destiny, and that earthly change is governed by chance and natural sequence [S5]. A is 1 at 0.5. B is 2 at 0.7. He would plot faded.

## Heritage (context only)

Greek descent, in Egypt [S1] [S2]. Context only.

## Timing

The first lasting year is about 150 [S2]. The age is about 50 if the birth year is 100.

## Lane B notes (labeled belief model)

The Almagest is a geometric astronomy [S1]. The deity is not identified with the world [S3]. Belief, not a finding.

## Open questions

A first-person confession of the deity. Whether the hypothetical wording should leave A below the bar.

## Research log

- 2026-12-26: Read MacTutor, Britannica Kids, and Toomer's Almagest I.1 in a web PDF. The deity sentence scored A at 1 and 0.5. B is from the astronomy. The Tetrabiblos was not opened. The chart image was not redrawn.
- 2026-12-31: Read Tetrabiblos I.1-3 in Robbins's English, and Britannica's attribution of the book to Ptolemy. B moves from 3 at 0.5 to 2 at 0.7. A stays 1 at 0.5. He would plot faded. The chart image was not redrawn.
