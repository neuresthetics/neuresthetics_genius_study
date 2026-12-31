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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Record created. Life from SEP (Graver, rev. 2025) and Britannica Kids. He wrote nothing. The Discourses and the Enchiridion are Arrian's record of the teaching (P42): quoted as reported speech, and they do not score alone. A 3 at 0.5 and B 3 at 0.5 from SEP's reconstruction (P49). primary_system STOIC at 0.5. Would plot faded. Draft, not reviewed."}

identity:
  id: epictetus
  display_name: "Epictetus"
  roster:
    canonical_name: "Epictetus"
    rank: 289
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Epictetus", certainty: 0.7, cites: [{source: S1, locator: "opening"}, {source: S2, locator: "Epictetus"}], how_known: "SEP and Britannica use this name. Britannica says the original name is not known, and that epiktetos means acquired."}
  native_name: {value: UNKNOWN, how_known: "The Greek form was not opened."}
  aliases: []

basics:
  birth:
    date: {value: "55", certainty: 0.5, cites: [{source: S1, locator: "Born sometime in the 50s"}, {source: S2, locator: "born ad 55"}], how_known: "SEP says sometime in the 50s. Britannica says AD 55. The year is approximate, and the sources do not give the same precision. Held at 0.5.", approx: true}
    place: {value: "Hierapolis, Phrygia", modern_name: "Pamukkale, Turkey", polity_then: "Roman Asia Minor", certainty: 0.7, cites: [{source: S1, locator: "Hierapolis"}, {source: S2, locator: "Hierapolis, Phrygia"}], how_known: "SEP and Britannica. Britannica marks the birth place as probable."}
  death:
    date: {value: "135", certainty: 0.5, cites: [{source: S2, locator: "died c. 135"}], how_known: "Britannica says about 135. SEP says the date of death is not known, and that he was still alive when Hadrian visited Greece in 125 or 128. Held at 0.5.", approx: true}
    place: {value: "Nicopolis, Epirus", modern_name: "near Preveza, Greece", polity_then: "Roman Epirus", certainty: 0.7, cites: [{source: S2, locator: "Nicopolis, Epirus"}], how_known: "Britannica. SEP places the school at Nicopolis and does not name the place of death."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "P39: the Discourses are Arrian's later record of teaching at Nicopolis. No source read dates the first public statement of that teaching."}
  era_bucket: {value: "-500 to 499", certainty: 0.5, cites: [{source: S1, locator: "1st and early 2nd centuries"}], how_known: "Every candidate adult year falls in this bucket (P2, P39). Certainty follows the approximate life dates."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Hierapolis"}, {source: S2, locator: "Pamukkale, Turkey"}], how_known: "Hierapolis is in modern Turkey. Turkey is Middle East and North Africa in regions.csv."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Nicopolis"}, {source: S2, locator: "Nicopolis"}], how_known: "The school was at Nicopolis, in modern Greece. Greece is Southern Europe. He also taught at Rome before the expulsion."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "he"}], how_known: "Britannica uses he."}
  languages_of_work: {value: ["Ancient Greek"], certainty: 0.7, cites: [{source: S1, locator: "koine or common Greek"}], how_known: "SEP: the Discourses are in koine Greek."}
  occupations: {value: ["philosopher", "teacher"], certainty: 0.7, cites: [{source: S1, locator: "school at Nicopolis"}, {source: S2, locator: "Greek philosopher"}], how_known: "SEP and Britannica."}

contribution:
  primary_domain: philosophy
  era_bucket: ancient
  fields: {value: ["Stoic ethics", "teaching"], certainty: 0.7, cites: [{source: S1, locator: "Stoic ethics"}, {source: S2, locator: "Stoics"}], how_known: "SEP and Britannica. The coarse band is ancient. No dated window was available for the teaching."}
  lasting_original_contributions:
    - {value: "Stoic teaching on volition and the use of impressions, preserved in Arrian's Discourses and Enchiridion", year: UNKNOWN, kind: "body of work", lasting: "SEP treats the Discourses as the record of his ethical teaching. Britannica says the Discourses and the Enchiridion transmitted the teaching.", certainty: 1.0, cites: [{source: S1, locator: "Discourses"}, {source: S2, locator: "Discourses"}], how_known: "SEP and Britannica. He wrote nothing. The books are Arrian's record. No composition year was used."}
  evidence_of_impact:
    - {value: "SEP calls him an important philosopher whose ethical teaching had lasting influence on the popular moral tradition.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "SEP."}
  major_works:
    - {value: "Discourses, as recorded by Arrian", year: UNKNOWN, kind: book, certainty: 1.0, cites: [{source: S1, locator: "Discourses"}, {source: S2, locator: "four books"}], how_known: "SEP and Britannica. Four books survive of a longer work."}
    - {value: "Enchiridion, an abridgment of the Discourses", year: UNKNOWN, kind: book, certainty: 0.7, cites: [{source: S1, locator: "Encheiridion"}, {source: S2, locator: "Encheiridion"}], how_known: "SEP and Britannica. SEP says the abridgment is of little independent value for his thought."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The teaching preserved by Arrian is lasting original work in Stoic ethics.", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "SEP."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "His original name is not known. As a boy he was a slave of Epaphroditus.", role: other, certainty: 0.7, cites: [{source: S1, locator: "slave of Epaphroditus"}, {source: S2, locator: "slave"}], how_known: "SEP and Britannica. The parents are not named."}
  household_circumstances: {value: "A slave household in the circle of Nero's court, then freedom.", certainty: 0.7, cites: [{source: S1, locator: "slave"}, {source: S2, locator: "freedman"}], how_known: "SEP and Britannica."}
  schooling:
    - {value: "Attended lectures by the Stoic Musonius Rufus while still a slave.", stage: other, certainty: 0.7, cites: [{source: S1, locator: "Musonius Rufus"}, {source: S2, locator: "Musonius Rufus"}], how_known: "SEP and Britannica."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated. Later Stoic logic in the Discourses is adult teaching, not childhood proof."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "Musonius Rufus.", certainty: 0.7, cites: [{source: S1, locator: "Musonius Rufus"}, {source: S2, locator: "Musonius Rufus"}], how_known: "SEP and Britannica."}
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated. The adult record is in Greek."}
  notable_events:
    - {value: "Lame, and later in ill health.", certainty: 0.7, cites: [{source: S2, locator: "lame"}], how_known: "Britannica. The cause and the age are not given."}

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "P39: the lasting teaching is undated, so the span stays UNKNOWN."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence that sets philosophy against religion. The Discourses are Arrian's record (P42)."}
  primary_system: {value: STOIC, basis: scholarly_reconstruction, certainty: 0.5, cites: [{source: S1, locator: "Stoic ethics"}, {source: S2, locator: "associated with the Stoics"}], how_known: "P49: a scholar's reconstruction scores at most 0.5. He wrote nothing. SEP treats the Discourses as his Stoic teaching, and Britannica associates him with the Stoics. S6: ancient Stoics are STOIC. The Discourses themselves are reported speech (P42) and do not score the code alone."}
  secondary_system: {value: UNKNOWN, how_known: "No second system. SEP notes Cynic and Socratic models inside a Stoic teaching."}
  candidate_codes_considered:
    - {code: STOIC, reason: "For: SEP and Britannica place the teaching in Stoicism. S6: ancient Stoics are STOIC even though the God is providential. Held at 0.5 because the surviving words are Arrian's record."}
    - {code: PANT, reason: "Against: SEP says Zeus inheres in the natural order and may be identified with it, and also that Zeus is a person one can understand and hymn. S6: the Stoic God is personal and providential. That is not the PANT circle."}
    - {code: CHRIST, reason: "Against: no Christian confession. Britannica notes that later Christians used the religious tone of the teaching. That is reception, not his creed."}
    - {code: ATHE, reason: "Against: SEP and Britannica both report a God who administers the universe."}
  lio_axes:
    A_locus: {value: 3, basis: scholarly_reconstruction, certainty: 0.5, support: corroborated, cites: [{source: S1, locator: "4.2 Kinship with god"}, {source: S2, locator: "God whose thought directs the universe"}], how_known: "P49: scholars' reconstructions score at most 0.5. The Discourses are Arrian's record of the teaching (P42) and do not score alone. SEP: immanent rather than transcendent, Zeus inheres in and may be identified with the natural order, and Zeus can also be understood as a person. Britannica: a God whose thought directs the universe, and men kindred with the divinity. Alternative 2 if the personal Zeus is a second, non-immanent side. Alternative 4 if the identification with the natural order is the whole locus.", alternatives: [{value: 2, note: "If Zeus as a person who administers the universe is a transcendent side held beside the immanent order, A is 2.", cites: [{source: S1, locator: "Zeus or the god"}]}, {value: 4, note: "If 'may indeed be identified with the natural order' is the locus, A is 4. SEP also keeps Zeus as a person.", cites: [{source: S1, locator: "identified with the natural order"}]}], rationale: "Leans to an immanent God. SEP places Zeus in the natural order. A person is still addressed, so not 4. Not A 0: the reconstruction does not place God outside the world."}
    B_cause: {value: 3, basis: scholarly_reconstruction, certainty: 0.5, support: corroborated, cites: [{source: S1, locator: "fundamental orderliness of all things"}, {source: S2, locator: "will of nature"}], how_known: "Scored on the account of nature (P6). He is not a scientist under P30. P49: the Discourses are reported speech (P42) and do not score alone. SEP: confidence in the fundamental orderliness of all things, under Zeus as designer and administrator. Britannica: the will of God is the will of nature. No no-exception sentence was scored, so not 4. Alternative 4 if that orderliness is read as exceptionless. Alternative BELOW_THRESHOLD if the orderliness is only an ethical maxim.", alternatives: [{value: 4, note: "If the orderliness of all things rules out every exception, B is 4. SEP does not say that.", cites: [{source: S1, locator: "orderliness"}]}, {value: BELOW_THRESHOLD, note: "If the orderliness is only a counsel to accept events, B stays below the bar.", cites: [{source: S2, locator: "accept them with intelligence"}]}], rationale: "Leans LIO. A lawful order of nature is reconstructed, with no stated ban on every exception. P40 does not apply: no sentence read explicitly rules out exceptions or chance."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "SEP says grief and fear follow false judgments of value. That is an ethical claim. No scored ledger of reward and punishment was taken from the pages read."}
    D_authority: {value: UNKNOWN, how_known: "The pages read do not set revelation against observation. He is not a scientist (P30), so D is not filled from silence (P19)."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "SEP says Zeus cannot be opposed, and that humans are kindred with God. That bears on the world's order. It does not by itself score whether one rule covers every kind of being, and the Discourses are reported speech (P42). Not scored.", note: "The kinship sentences were the passages checked."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 3, so the true branch (A at most 1) does not apply. The false branch through A at least 3 needs A at certainty at least 0.7 (P4, P10). A is 0.5.", note: "He would plot faded."}
  statements:
    - text: "If a man should be able to assent to this doctrine as he ought, that we are all sprung from God in an especial manner, and that God is the father both of men and of gods, I suppose that he would never have any ignoble or mean thoughts about himself."
      cites: [{source: S3, locator: "Book I, chapter 3"}]
      context: "Discourses I.3, as recorded by Arrian. George Long's English. The chapter title is 'How a man should proceed from the principle of God being the father of all men to the rest.'"
      axes: [A_locus]
      kind: "reported speech"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Arrian's record (P42). Gutenberg eBook 10661. Not checked against a printed Long or against the Greek. Does not score alone. One TODO: map the locator to a printed edition."
    - text: "And how do things happen? As the disposer has disposed them? And he has appointed summer and winter, and abundance and scarcity, and virtue and vice, and all such opposites for the harmony of the whole"
      cites: [{source: S3, locator: "Book I, chapter 12"}]
      context: "Discourses I.12, on being content with the divine administration. Long's English."
      axes: [B_cause]
      kind: "reported speech"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Arrian's record (P42). Illustrates the order SEP reconstructs. Does not score alone. One TODO: map the locator to a printed edition."
    - text: "From everything, which is or happens in the world, it is easy to praise Providence, if a man possesses these two qualities: the faculty of seeing what belongs and happens to all persons and things, and a grateful disposition."
      cites: [{source: S3, locator: "Book I, chapter 16"}]
      context: "Discourses I.16, Of Providence. Long's English."
      axes: [B_cause, A_locus]
      kind: "reported speech"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Arrian's record (P42). Does not score alone."
  changes_over_life: []
  coder_notes: "Coder's call: the Discourses and the Enchiridion are Arrian's record of Epictetus, not a text Epictetus wrote. P42: a record compiled by a pupil is reported speech and does not score alone. SEP says there is reason to trust the record as his thought rather than Arrian's, and that trust is noted; it does not override P42. Scores rest on SEP and Britannica under P49. The Arrian file already refused to score these books as Arrian. He would plot faded. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Greek, of Hierapolis in Phrygia.", certainty: 0.7, cites: [{source: S1, locator: "Greek city of Asia Minor"}, {source: S2, locator: "Greek philosopher"}], how_known: "SEP and Britannica. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "P39: undated lasting teaching."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The first lasting year is unknown."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "The scored statements are undated reconstructions of the Nicopolis teaching. Earlier works were not available, because he wrote nothing."}
  lio_views_relative_to_major_work: {value: "unclear", rationale: "The teaching is undated.", certainty: 0.5, cites: [{source: S1, locator: "Nicopolis"}], how_known: "SEP. The school is placed after the expulsion from Rome. The year of the first scored view is not given."}
  worldview_during_major_work: {value: "Stoic teaching, as reconstructed from Arrian's record.", certainty: 0.5, cites: [{source: S1, locator: "Stoic ethics"}], how_known: "SEP. P49 cap."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "SEP reconstructs a confidence in the orderliness of all things. That is an order, not a geometric method of definition to consequence.", certainty: 0.5, cites: [{source: S1, locator: "orderliness"}], how_known: "SEP. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Musonius Rufus"}], how_known: "Study with Musonius is known. When a geometric form was acquired is not."}
  circle_present: {value: "partly", rationale: "SEP says Zeus may be identified with the natural order, and also keeps Zeus as a person. S6: that is not the PANT circle.", certainty: 0.5, cites: [{source: S1, locator: "4.2"}], how_known: "SEP. Lane B only."}
  reading: "Lane B, as belief, not a finding. A Stoic order with a personal providential God is not the labeled circle. The fear hypothesis is not applied."
  notes: "The teaching is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "Britannica says man must believe there is a God whose thought directs the universe. No church is named. The sentence is the reference entry's report of the teaching."
    cites: [{source: S2, locator: "believe there is a God"}]
  conformity_pressure:
    level: unknown
    evidence: "Britannica says Domitian expelled philosophers from Rome in AD 90. The page ties that to opponents of his tyranny, not to a documented sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is a reconstructed theism. The file has no documented adult act that matches or contradicts a church affiliation."

institutions:
  - {value: "School at Nicopolis", role: "teacher", years: "after the expulsion from Rome", kind: other, certainty: 0.7, cites: [{source: S1, locator: "Nicopolis"}, {source: S2, locator: "Nicopolis"}], how_known: "SEP and Britannica."}
collaborators:
  - {value: "Arrian", roster_id: arrian, relation: "student or assistant", certainty: 0.7, cites: [{source: S1, locator: "Arrian of Nicomedia"}, {source: S2, locator: "Arrian"}], how_known: "SEP and Britannica. The Arrian file is already in the repo."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 289"}], how_known: "The study roster."}
  controversies:
    - {value: "SEP notes that a few scholars doubt how far the Discourses are Epictetus rather than Arrian. SEP itself gives reasons to treat them as his thought.", certainty: 0.7, cites: [{source: S1, locator: "ghostwritten by"}], how_known: "SEP."}
  data_quality_flags:
    - "Birth and death years are approximate, and SEP does not give a death year."
    - "The Discourses were read in George Long's Gutenberg English, not in Greek and not in a printed edition."
    - "P42: the Discourses and the Enchiridion are reported speech and do not score alone."
  open_questions:
    - "A Greek or scholarly-edition check of Discourses I.3, I.12, and I.16."
    - "Whether a dated public statement of the Nicopolis teaching can set the first lasting year."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Margaret Graver, Stanford Encyclopedia of Philosophy"
    year: 2025
    citation: "Graver, Margaret. Epictetus. Stanford Encyclopedia of Philosophy. First published 23 December 2008. Substantive revision 16 July 2025. Born sometime in the 50s CE in Hierapolis. Discourses ghostwritten by Arrian. Zeus immanent rather than transcendent. https://plato.stanford.edu/entries/epictetus/"
    url: "https://plato.stanford.edu/entries/epictetus/"
    accessed: 2026-12-31
    reliability_note: "A signed scholarly encyclopedia entry. Used for the life, the status of Arrian's record, and the reconstruction of God and order."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions, collaborators, heritage]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica, Britannica Kids scholars"
    citation: "Epictetus. Britannica Kids scholars article. Born AD 55, probably at Hierapolis, Phrygia. Died c. 135, Nicopolis. Wrote nothing. Discourses and Encheiridion transmitted by Arrian. https://kids.britannica.com/scholars/article/Epictetus/32783"
    url: "https://kids.britannica.com/scholars/article/Epictetus/32783"
    accessed: 2026-12-31
    reliability_note: "A Britannica reference article. Used for the dates, the places, and the statement that he wrote nothing. The body was read. No Top Questions box was used."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, institutions, collaborators, religion_conformity]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Epictetus, as recorded by Arrian, translated by George Long"
    citation: "A Selection from the Discourses of Epictetus with the Encheiridion. Translated by George Long. Project Gutenberg eBook 10661. Book I, chapters 3, 12, and 16. https://www.gutenberg.org/files/10661/10661-h/10661-h.htm"
    url: "https://www.gutenberg.org/files/10661/10661-h/10661-h.htm"
    accessed: 2026-12-31
    reliability_note: "An unofficial web copy of Long's translation of Arrian's record. Quoted as reported speech (P42). Not used to score an axis alone. One TODO: map the Gutenberg locators to a printed edition."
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

# Epictetus

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Epictetus was born about AD 55, probably at Hierapolis, and died about 135 at Nicopolis [S1][S2]. He wrote nothing. Arrian recorded the teaching in the Discourses and the Enchiridion [S1][S2]. Those books are treated here as Arrian's record of his words, and they do not score alone [S3]. SEP reconstructs a Stoic God who inheres in the natural order and can still be addressed as a person [S1]. A is 3 at 0.5. B is 3 at 0.5. He would plot faded. The chart image was not redrawn.

## Life and work

Slave of Epaphroditus, pupil of Musonius Rufus, then a school at Nicopolis after the expulsion from Rome [S1][S2].

## Contribution and impact

The lasting work is the Stoic teaching preserved by Arrian. The first lasting year is unknown.

## Childhood and education

A slave boy who heard Musonius [S1][S2]. The family religion is not stated.

## Adult working worldview

He wrote nothing. The Discourses are Arrian's record [S1][S2][S3]. SEP: Zeus inheres in the natural order, and the universe is orderly [S1]. A 3 at 0.5. B 3 at 0.5. The code is STOIC at 0.5. He would plot faded.

## Heritage (context only)

Greek, of Hierapolis [S1][S2]. Context only.

## Timing

The first lasting year and the age are unknown.

## Lane B notes (labeled belief model)

A reconstructed order of nature is not the labeled circle [S1]. Belief, not a finding.

## Open questions

A Greek or printed check of the Discourses passages. A dated start for the Nicopolis teaching.

## Research log

- 2026-12-31: Read SEP Epictetus (Graver), the Britannica Kids scholars article, and Long's Gutenberg Discourses, Book I chapters 3, 12, and 16. Scored from the scholarly reconstruction. The Discourses were quoted as Arrian's record and were not used to score alone.
