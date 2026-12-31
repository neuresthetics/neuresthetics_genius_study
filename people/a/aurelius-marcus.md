---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 3
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-07)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-07
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Farquharson's Book 7, chapter 12. The sentence is 'Upright, or held upright.' The longer wording about God extraordinarily lending a hand is the commentator's, not his. Book 6, chapter 44 asks whether the gods care for the individual and leaves the question open. B stays below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-08, by: "Grok Bot", summary: "B falls to BELOW_THRESHOLD. Casaubon's I.17 is Farquharson's II.3. The Greek is 'necessity is present besides' and fortune is 'not without nature,' not Casaubon's 'whatsoever is, is necessary.' P40 does not apply. He would not plot. A, E, and the code are unchanged."}
    - {date: 2026-12-07, by: "Grok Bot", summary: "Record created. Own words from Casaubon's Meditations on Gutenberg (eBook 2680), not checked against the 1634 printing. Life dates from SEP (Kamtekar, rev. 2025). primary_system STOIC at 0.5. A 3 at 0.5 (alt 2). B 4 at 0.5 (alt BELOW_THRESHOLD, P40). E 4 at 0.5 (alt 3). C BELOW_THRESHOLD. D UNKNOWN. mid_basin BELOW_THRESHOLD. Would plot faded. Draft, not reviewed."}

identity:
  id: aurelius-marcus
  display_name: "Marcus Aurelius"
  roster:
    canonical_name: "Marcus Aurelius"
    rank: 351
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Marcus Aurelius Antoninus", certainty: 0.7, cites: [{source: S2, locator: "opening"}, {source: S1, locator: "title"}], how_known: "SEP uses this name. The Gutenberg text is titled Meditations of Marcus Aurelius. The introduction in S1 gives the birth name M. Annius Verus."}
  native_name: {value: "Marcus Aurelius Antoninus", certainty: 0.7, cites: [{source: S2, locator: "opening"}], how_known: "Latin name as SEP gives it. A Greek form was not in the pages read."}
  aliases:
    - {name: "M. Annius Verus", kind: "birth name", cites: [{source: S1, locator: "Introduction"}]}

basics:
  birth:
    date: {value: "121", certainty: 0.7, cites: [{source: S2, locator: "1. Life and Works"}], how_known: "SEP: born in 121 CE. The Gutenberg introduction gives 26 April 121. The day is that introduction alone, so it is not in the value."}
    place: {value: UNKNOWN, how_known: "SEP states the year and the reign, not the city. The Gutenberg introduction does not name a birth city either."}
  death:
    date: {value: "180", certainty: 0.7, cites: [{source: S2, locator: "1. Life and Works"}], how_known: "SEP: reigned until his death in 180. The Gutenberg introduction gives 17 March 180, in camp. The day is that introduction alone, so it is not in the value."}
    place: {value: "Pannonia", certainty: 0.7, cites: [{source: S1, locator: "Introduction"}], how_known: "One source, the Gutenberg introduction: he died in Pannonia. SEP states the year only."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "The lasting work is the Meditations. SEP says at least part was written in the last years of the campaigns, and he died in 180. No start year is given. Not guessed (P12, P39)."}
  era_bucket: {value: "-500 to 499", certainty: 0.7, cites: [{source: S2, locator: "1. Life and Works"}], how_known: "No lasting work is dated. Birth 121 and death 180 put every adult year in this bucket (P39). Certainty is the life dates."}
  region_of_birth: {value: UNKNOWN, how_known: "Birth place was not in the sources read, so the region is not derived."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S2, locator: "1. Life and Works"}], how_known: "SEP: Emperor of Rome from 161. Rome's modern country is Italy, Southern Europe in regions.csv. SEP also says part of the Meditations was written on campaign. That place is not given as a second region."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "opening"}], how_known: "SEP: emperor, and the grammar of the article."}
  languages_of_work: {value: [Greek], certainty: 0.7, cites: [{source: S2, locator: "1.1"}], how_known: "SEP discusses the Greek of the Meditations (hupomnêmata, and Greek titles). The text read here is an English translation."}
  occupations: {value: ["Roman emperor", "Stoic writer"], certainty: 0.7, cites: [{source: S2, locator: "opening"}], how_known: "SEP's opening sentence."}

contribution:
  primary_domain: philosophy
  era_bucket: ancient
  fields: {value: [Stoic philosophy, ethics], certainty: 0.7, cites: [{source: S2, locator: "opening"}], how_known: "SEP."}
  lasting_original_contributions:
    - {value: "The Meditations, a private Stoic notebook still read as a work of philosophy", kind: "work", lasting: "A standard text of Stoic practice. SEP treats it as the work for which he is famous.", certainty: 0.7, cites: [{source: S2, locator: "opening; 1.1"}], how_known: "SEP. No composition year in the sources read, so this item does not set the first-lasting year (P12)."}
  evidence_of_impact:
    - {value: "The Meditations remain a primary text for how a Stoic tried to live", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S2, locator: "opening"}], how_known: "SEP's framing of the book."}
  major_works:
    - {value: "Meditations (title from the modern editor Casaubon, as SEP notes)", kind: notebook, certainty: 0.7, cites: [{source: S2, locator: "1.1"}], how_known: "SEP: the title is Casaubon's. Written to himself."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Meditations are a lasting original work of Stoic practice, not a collective and not fame alone.", certainty: 0.7, cites: [{source: S2, locator: "opening"}], how_known: "SEP."}

childhood:
  family_religion: {value: "Roman religious practice. He thanks his mother for teaching him to be religious.", certainty: 0.5, cites: [{source: S1, locator: "I.1"}], how_known: "His own notebook, one document. No cult is named."}
  family_religious_practice: {value: UNKNOWN, how_known: "I.1 says he learned to be religious. It does not describe household rites."}
  parents_and_household:
    - {value: "Father Annius Verus, who held high office in Rome and died young", name: "Annius Verus", role: father, certainty: 0.7, cites: [{source: S1, locator: "Introduction"}], how_known: "Gutenberg introduction. One source."}
    - {value: "He thanks his mother for religion, bounty, and a spare diet", role: mother, certainty: 0.5, cites: [{source: S1, locator: "I.1"}], how_known: "His notebook. Her name was not in the passages read."}
  household_circumstances: {value: "A noble family. The introduction says both parents died young and his grandfather, a consul, brought him up.", certainty: 0.7, cites: [{source: S1, locator: "Introduction"}], how_known: "One source, the Gutenberg introduction."}
  schooling:
    - {value: "Educated in rhetoric and philosophy, with private teachers including the Stoic Apollonius", stage: tutor, certainty: 0.7, cites: [{source: S2, locator: "1. Life and Works"}, {source: S1, locator: "I.5"}], how_known: "SEP states the education. He names Apollonius in I.5."}
  early_mathematics: {value: UNKNOWN, how_known: "Not in SEP or the notebook passages read."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not in the sources read. Stoic 'theorems' in I.5 are not dated as childhood Euclid or formal proof."}
  early_science_exposure: []
  key_early_reading:
    - {value: "Epictetus, Hypomnemata, given to him by Rusticus", certainty: 0.5, cites: [{source: S1, locator: "I.4"}], how_known: "His notebook. Age not stated, so this is not scored as before 18."}
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated. Greek is the language of the adult notebook (S2)."}
  notable_events:
    - {value: "Adopted by Antoninus Pius and betrothed to Faustina", certainty: 0.7, cites: [{source: S1, locator: "Introduction"}], how_known: "Gutenberg introduction. Age not used, because the introduction's ages were not checked against a second source."}

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "Same span as timing.major_work_period. The Meditations are undated (P29, P39)."}
  nominal_affiliations:
    - {value: "Salian priesthood at age eight, from the Gutenberg introduction. Childhood, not the adult code.", years: "childhood", certainty: 0.7, cites: [{source: S1, locator: "Introduction"}], how_known: "One source. Not used as the worldview."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The passages read are about providence and the nature of the universe. They do not state a relation of science to religion."}
  primary_system: {value: STOIC, basis: consistent_private_letters, certainty: 0.5, cites: [{source: S1, locator: "I.5"}, {source: S2, locator: "1. Life and Works"}], how_known: "I.5 thanks Apollonius for the maxims of the Stoic philosophy. SEP says his chief influence was Stoic and that Book I thanks Stoic teachers. One private notebook, so 0.5, not 0.7. SEP backs the reading."}
  secondary_system: {value: UNKNOWN, how_known: "No second system published. He quotes other writers inside a Stoic notebook (S2)."}
  candidate_codes_considered:
    - {code: STOIC, reason: "For: he names the Stoic philosophy as what Apollonius taught (I.5), and the notebook practices providence, fate, and virtue. SEP calls him a Stoic. S6: ancient Stoics are STOIC even though the God is providential."}
    - {code: PANT, reason: "Against: he is a part of the world (II.1), but he also trusts 'Him, who is the Governor of all' (VI.8) and speaks of the gods. S6: the Stoic God is personal and one to whom one may pray. That is not the PANT circle."}
    - {code: CHRIST, reason: "Against: no Christian confession in the passages read. The Gutenberg introduction contrasts him with Christian writers. That contrast is the editor's, not his."}
    - {code: ATHE, reason: "Against: I.17 and VI.8 affirm gods and providence. II.8 in the same notebook says that if there were no gods the world would be void of providence, and then says there are gods."}
  lio_axes:
    A_locus: {value: 3, basis: consistent_private_letters, certainty: 0.5, cites: [{source: S1, locator: "II.1"}, {source: S1, locator: "VI.8"}], how_known: "One private notebook, read in a Gutenberg copy of Casaubon, not the 1634 printing. II.1: he is part of the world, and a channel from its Lord and Governor. VI.8: if the universe is order administered by Providence, he trusts the Governor of all. Immanent whole, with a person still addressed. Alternative 2, if that Governor is read as outside the world.", alternatives: [{value: 2, note: "A Governor addressed as a person can be read as a second, non-immanent side.", cites: [{source: S1, locator: "VI.8"}]}], rationale: "LIO pole: the world is the whole he is part of, and events follow its nature. Limited exception: he still speaks to a Governor and to the gods. Not A 4, because the Governor is not said to be identical with the world in so many words."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on his account of nature (P6). Casaubon's I.17 says whatever is, is necessary, and that fortune depends on nature. That sentence is Farquharson's II.3. The Greek printed with the Loeb, corrected against Farquharson, is πρόσεστι δὲ τὸ ἀναγκαῖον ('necessity is present besides') and τὰ τῆς τύχης οὐκ ἄνευ φύσεως ('the things of fortune are not without nature'). Farquharson: 'there is, besides, necessity,' and his commentary says the chapter lists names for destiny. P40 does not apply to every use of necessity, and this one does not explicitly rule out exceptions. V.10 is an assurance about his own lot, not a ban on exceptions in events. Not scored."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "II.2 says the gods will require no more than gravity, natural affection, freedom, and justice. That is not a scored ledger of reward and punishment. No afterlife ledger was scored from the passages read."}
    D_authority: {value: UNKNOWN, how_known: "The passages read do not set revelation against observation. He is not a scientist (P30), so D is not filled from the notebook's silence (P19)."}
    E_scope: {value: 4, basis: consistent_private_letters, certainty: 0.5, cites: [{source: S1, locator: "V.10"}], how_known: "Scored on the world's order (P7). One notebook, so 0.5. Alternative 3 if trust in the Governor is read as particular protection.", alternatives: [{value: 3, note: "VI.8, trust in the Governor of all, can be read as care for him in particular. That reading is not what V.10 says.", cites: [{source: S1, locator: "VI.8"}]}], rationale: "V.10: nothing shall happen to him except according to the nature of the universe. Same order for his lot as for events generally. No hidden in-group exemption is stated in that sentence. Moral community is not scored here."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 3, so the true branch (A at most 1) does not apply. The false branch through A at least 3 needs A at certainty at least 0.7 (P4, P10). A is 0.5. B is also below the bar, so it is not a scored axis for the test."}
  statements:
    - text: "It is high time for thee to understand the true nature both of the world, whereof thou art a part; and of that Lord and Governor of the world, from whom, as a channel from the spring, thou thyself didst flow"
      cites: [{source: S1, locator: "II.1"}]
      context: "Opening of Book II, addressed to himself."
      axes: [A_locus]
      kind: "notebook or diary"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Casaubon's English. Gutenberg eBook 2680. Not checked against the 1634 printing."
    - text: "Whatsoever proceeds from the gods immediately, that any man will grant totally depends from their divine providence. As for those things that are commonly said to happen by fortune, even those must be conceived to have dependence from nature, or from that first and general connection, and concatenation of all those things, which more apparently by the divine providence are administered and brought to pass. All things flow from thence: and whatsoever it is that is, is both necessary, and conducing to the whole (part of which thou art)"
      cites: [{source: S1, locator: "I.17"}]
      context: "Closing section of Book I, stated as a general rule for himself."
      axes: [B_cause, A_locus]
      kind: "notebook or diary"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Casaubon I.17. Farquharson's II.3 is the same paragraph. Casaubon's 'whatsoever it is that is, is both necessary' is stronger than the Greek 'necessity is present besides' (S4, S5). Not used for a B score."
    - text: "either a providence, or Democritus his atoms; and with it, whatsoever we brought to prove that the whole world is as it were one city"
      cites: [{source: S1, locator: "IV.3"}]
      context: "Book IV, on retiring into himself. He calls this his ordinary dilemma."
      axes: [B_cause]
      kind: "notebook or diary"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Casaubon. The dilemma is posed, not left as his conclusion. VI.8 takes the providence side."
    - text: "Either this universe is a mere confused mass, and an intricate context of things, which shall in time be scattered and dispersed again: or it is an union consisting of order, and administered by Providence. [...] But if the latter be, then am not I religious in vain; then will I be quiet and patient, and put my trust in Him, who is the Governor of all."
      cites: [{source: S1, locator: "VI.8"}]
      context: "Book VI. He states the two options and then takes the second."
      axes: [A_locus, B_cause]
      kind: "notebook or diary"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Casaubon. The cut is marked."
    - text: "nothing shall happen unto thee, which is not according to the nature of the universe"
      cites: [{source: S1, locator: "V.10"}]
      context: "Book V, two things he tells himself to rest in. The second is his inward spirit."
      axes: [E_scope, B_cause]
      kind: "notebook or diary"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Casaubon."
  changes_over_life: []
  coder_notes: "Coder's call: one private notebook is not 0.7. Gutenberg is an unofficial copy of Casaubon, so nothing here is 1.0. Coder's call, 2026-12-08: B is below the bar. P40 needs a stated necessity that explicitly rules out exceptions or chance. Casaubon I.17 says that. Farquharson II.3 and the Greek do not. The score follows the Greek, not the stronger English. Earlier works were not read."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Roman noble family, claiming descent from Numa, according to the Gutenberg introduction", certainty: 0.7, cites: [{source: S1, locator: "Introduction"}], how_known: "One source. Context only."}
  religious_heritage_by_birth: {value: "Roman. Salian priesthood at age eight, in the same introduction.", certainty: 0.7, cites: [{source: S1, locator: "Introduction"}], how_known: "Childhood office. Not the adult code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "No initiation rite in the sources read. The Salian note is an office, not described as an initiation."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not in the sources read."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "Meditations undated. SEP: part written in the last years of the campaigns; death 180. No start year (P39)."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "First-lasting year unknown."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "The scored sentences are in the Meditations. SEP does not date them to a year. Earlier works were not read."}
  lio_views_relative_to_major_work: {value: "unclear", rationale: "The LIO-type sentences are in the Meditations, which are the lasting work, but the work has no dated span, so 'during' cannot be placed.", certainty: 0.5, cites: [{source: S2, locator: "1. Life and Works"}], how_known: "Earlier works not read."}
  worldview_during_major_work: {value: "The Meditations are the work and the worldview: Stoic providence, himself a part of the world, necessity under the nature of the universe, and trust in its Governor.", certainty: 0.5, cites: [{source: S1, locator: "I.17; II.1; VI.8"}], how_known: "The notebook is the only adult text read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "SEP 1.1: the Meditations are reminders and short sayings, not a definition-to-consequence system.", certainty: 0.7, cites: [{source: S2, locator: "1.1"}], how_known: "SEP's account of the form."}
  form_acquired: {value: UNKNOWN, how_known: "He thanks teachers for Stoic maxims (I.5). That is not geometric form."}
  circle_present: {value: "partly", rationale: "II.1: he is part of the world and flows from its Governor. VI.8 still trusts a Governor who is addressed as a person. That is not Deus sive Natura.", certainty: 0.5, cites: [{source: S1, locator: "II.1; VI.8"}], how_known: "Coder's reading of his sentences. Lane B only."}
  reading: "Lane B, as belief, not a finding. The notebook has a part-whole picture and a necessary order, which fits the circle only partly, because a Governor remains someone he trusts. H1 is not tested. The falsifier for the religion-conformity fear hypothesis is in CODING_GUIDE §2. This file does not say he conformed from fear."
  notes: "Absence of a practice gap is not evidence of courage."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "The Meditations address the gods and the Governor of all, and Book I thanks a teacher for Stoic maxims. No church confession is stated."
    cites: [{source: S1, locator: "I.5; VI.8"}]
  conformity_pressure:
    level: unknown
    evidence: "SEP describes his reign's wars and plague. It does not document a sanction for religious dissent around him."
  practice_gap:
    gap: aligned
    evidence: "The notebook is the piety it describes: providence, the gods, and Stoic practice. No contrary public creed is in the sources read."
    cites: [{source: S1, locator: "I.17"}]

institutions:
  - {value: "Roman Empire", role: "Emperor, successor of Antoninus Pius", years: "161-180", kind: "government or state body", certainty: 0.7, cites: [{source: S2, locator: "1. Life and Works"}], how_known: "SEP."}
collaborators:
  - {value: "Junius Rusticus", relation: "teacher", note: "Gave him Epictetus and turned him from rhetoric, in I.4.", certainty: 0.5, cites: [{source: S1, locator: "I.4"}], how_known: "His notebook."}
  - {value: "Apollonius", relation: teacher, note: "I.5: the maxims of the Stoic philosophy.", certainty: 0.5, cites: [{source: S1, locator: "I.5"}], how_known: "His notebook. SEP names him among the Stoic teachers."}
  - {value: "Marcus Cornelius Fronto", relation: teacher, certainty: 0.7, cites: [{source: S2, locator: "1. Life and Works"}], how_known: "SEP: rhetoric teacher and correspondent. The letters were not read."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 351"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Casaubon was read on Gutenberg, not in the 1634 printing. Quotes are capped with the web-copy rule."
    - "The Gutenberg introduction gives 26 April 121 and 17 March 180. SEP gives the years only. Days are not in the date values."
    - "Birth city was not found in the sources read."
  open_questions:
    - "A dated composition year for the Meditations would set the span and the age."
    - "Checked 2026-12-08. Casaubon I.17 is Farquharson II.3. The Greek does not explicitly rule out exceptions. B is below the bar. He does not plot."
    - "Fronto's letters were not read."

sources:
  - id: S1
    type: primary
    kind: "scholarly edition"
    author: "Marcus Aurelius (tr. Meric Casaubon)"
    citation: "Marcus Aurelius. Meditations. Tr. Meric Casaubon (1634), Project Gutenberg eBook 2680, with an unsigned introduction. https://www.gutenberg.org/cache/epub/2680/pg2680.txt"
    url: "https://www.gutenberg.org/cache/epub/2680/pg2680.txt"
    accessed: 2026-12-07
    reliability_note: "Unofficial web copy of Casaubon's translation. Not checked against the 1634 printing. The introduction is used only for biography and is not his words."
    source_quality: "unofficial web copy"
    used_for: [identity, basics, childhood, worldview, heritage, collaborators]
  - id: S2
    type: secondary
    kind: "encyclopedia"
    author: "Rachana Kamtekar"
    citation: "Kamtekar, Rachana. 'Marcus Aurelius.' Stanford Encyclopedia of Philosophy (rev. 31 Mar 2025). https://plato.stanford.edu/entries/marcus-aurelius/"
    url: "https://plato.stanford.edu/entries/marcus-aurelius/"
    accessed: 2026-12-07
    reliability_note: "Signed SEP entry, revised 2025."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, timing, lane_b, institutions, collaborators]
  - id: S3
    type: secondary
    kind: "database"
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-07
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S4
    type: secondary
    kind: "scholarly edition"
    author: "A. S. L. Farquharson"
    citation: "Farquharson, A. S. L., translator. The Meditations of the Emperor Marcus Antoninus, Book II, chapter 3, and the commentary on that chapter. Oxford University Press, 1944. Read on Wikisource. https://en.wikisource.org/wiki/The_Meditations_of_the_Emperor_Marcus_Antoninus/Book_2 and https://en.wikisource.org/wiki/The_Meditations_of_the_Emperor_Marcus_Antoninus/Commentary_on_Book_2"
    url: "https://en.wikisource.org/wiki/The_Meditations_of_the_Emperor_Marcus_Antoninus/Book_2"
    accessed: 2026-12-08
    reliability_note: "The 1944 Oxford translation and commentary, read on Wikisource, not in the printed volume. Used to locate Casaubon's I.17 and to check the English of 'necessary.'"
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
  - id: S5
    type: primary
    kind: "scholarly edition"
    author: "Marcus Aurelius"
    citation: "Marcus Aurelius. Meditations 2.3, Greek. Printed by E. J. Hutchinson, 'The Meditations of Marcus Aurelius: Meditations 2.3,' Ad Fontes, from the Loeb text corrected against Farquharson 1944. https://adfontesjournal.com/ej-hutchinson/the-meditations-of-marcus-aurelius-meditations-2-3/"
    url: "https://adfontesjournal.com/ej-hutchinson/the-meditations-of-marcus-aurelius-meditations-2-3/"
    accessed: 2026-12-08
    reliability_note: "A journal page that prints the Greek of 2.3 and a literal English. Not a critical edition. Used for the two phrases that Casaubon renders more strongly."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
---

# Marcus Aurelius

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Marcus Aurelius (121–180) was emperor of Rome from 161 and a Stoic [S2]. The Meditations, read here in Casaubon's English on Gutenberg, are a private notebook [S1, S2]. primary_system STOIC at 0.5. A 3 at 0.5 (alternative 2). B is below the bar: Casaubon's "whatsoever is, is necessary" is stronger than the Greek of the same paragraph [S1, S4, S5]. E 4 at 0.5 (alternative 3). C is below the bar. D is unknown. mid_basin is below the bar. He would not plot. The chart image was not redrawn.

## Life and work

SEP gives birth in 121 and death in 180, and the reign from 161 [S2]. The Gutenberg introduction adds the days and says he died in Pannonia. Those details stay out of the date values [S1]. The birth city was not in either source. The Meditations were written to himself. SEP says at least part belongs to the last years of the campaigns, and that the title is Casaubon's [S2].

## Contribution and impact

The lasting work is the Meditations [S2]. No start year was stated, so the first-lasting year and the span stay unknown [S2]. Every adult year of 121–180 falls in the bucket from 500 BCE to 499 CE. The coarse band for that life is ancient.

## Childhood and education

He thanks his mother for teaching him to be religious [S1, I.1]. SEP says he was educated in rhetoric and philosophy [S2]. In I.5 he thanks Apollonius for the maxims of the Stoic philosophy, and in I.4 he thanks Rusticus for Epictetus [S1].

## Adult working worldview

He calls himself part of the world and a channel from its Governor [S1, II.1]. Casaubon's I.17 says whatever is, is necessary, and that fortune depends on nature [S1]. Farquharson's II.3, the same paragraph, says there is, besides, necessity, and that fortune is not divorced from nature [S4]. The Greek is "necessity is present besides" and "not without nature" [S5]. That is not an explicit ban on exceptions, so B is not scored [S4, S5]. Nothing shall happen to him except according to the nature of the universe [S1, V.10]. If the universe is order under Providence, he trusts the Governor of all [S1, VI.8]. That is STOIC, not PANT: a Governor remains [S1, S2]. A and E stay at 0.5 because the notebook is one private document.

## Heritage (context only)

The Gutenberg introduction calls his a noble Roman family and says he was a Salian priest at eight [S1]. That is context, not the adult code.

## Timing

The Meditations are undated, so the span, the age, and the first dated LIO-type view stay unknown [S2]. The scored sentences are inside that undated work.

## Lane B notes (labeled belief model)

The book is a set of reminders, not a geometric system [S2]. He is part of the world and still trusts a Governor, so the circle is only partly there [S1]. This does not test H1. It is not a finding.

## Open questions

A composition year would set the span. If I.17 is not the P40 necessity claim, B falls below the bar and he does not plot. Fronto's letters were not read.

## Research log

- 2026-12-07: Read SEP (Kamtekar, rev. 31 Mar 2025) and Gutenberg eBook 2680 (Casaubon). Quoted II.1, I.17, IV.3, VI.8, and V.10 from that file. Did not open the 1634 printing or the Fronto letters.
- 2026-12-31: Read Farquharson VII.12 and the commentary on VI.44. The short sentence does not state an exception in nature. B stays below the bar.
- 2026-12-08: Compared Casaubon I.17 with Farquharson II.3 and the Greek of 2.3. Casaubon strengthened "necessity is present besides." B dropped below the bar. The 1634 printing was still not opened.
---
