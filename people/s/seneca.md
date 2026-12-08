---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 3
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-07)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-07
  last_updated: 2026-12-08
  change_log:
    - {date: 2026-12-08, by: "Grok Bot", summary: "Natural Questions 2.45-46 read in Hine's English and checked in the Latin. He says you are not mistaken to call God the world, because he is all that you see. A moves from 3 to 4, alternative 3. B stays 4: lightning is not thrown by Jupiter now, and what is not done by him still does not happen without reason. Code stays STOIC."}
    - {date: 2026-12-07, by: "Grok Bot", summary: "Record created after P50 was lifted. Own words: Moral Letter 65 (Gummere, Wikisource) and Of Providence (Stewart, 1900, Wikisource). Life from SEP (Vogt). primary_system STOIC at 0.7. A 3 at 0.7 (alt 2). B 4 at 0.7 (alt BELOW_THRESHOLD, P40). E 4 at 0.7 (alt 3). C BELOW_THRESHOLD. D UNKNOWN. mid_basin false at 0.7. Would plot, dark and hollow. Web copies, not the printings. Draft, not reviewed."}

identity:
  id: seneca
  display_name: "Seneca"
  roster:
    canonical_name: "Seneca"
    rank: 390
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Lucius Annaeus Seneca", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP opening. The Younger, not the rhetorician his father."}
  native_name: {value: "Lucius Annaeus Seneca", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "Latin name as SEP gives it."}
  aliases:
    - {name: "Seneca the Younger", kind: other}

basics:
  birth:
    date: {value: "-1", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP: c. 1 BCE. The circa is in the source. Year -1 is that approximate year. Not a day."}
    place: {value: "Corduba", modern_name: "Córdoba, Spain", polity_then: "Roman Spain", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP: born in Corduba (Spain)."}
  death:
    date: {value: "65", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP: compelled to commit suicide in 65, charged in the Pisonian conspiracy."}
    place: {value: UNKNOWN, how_known: "SEP states the year and the compulsion. It does not name the city in the sentence read."}
  first_lasting_contribution_year: {value: 43, certainty: 0.5, cites: [{source: S3, locator: "opening, chronology"}], how_known: "SEP: the Consolation to Helvia and to Polybius are considered early, perhaps 43 or 44. The word is perhaps. The Moral Letters and Natural Questions are dated 62-65. Not guessed past that hedge.", alternatives: [{value: 62, note: "If only the securely dated late works set the year.", cites: [{source: S3, locator: "62-65"}]}]}
  era_bucket: {value: "-500 to 499", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "43, 62, and 65 all fall in this bucket, as does the life from about 1 BCE to 65. The disputed start year does not change the bucket."}
  region_of_birth: {value: "Southern Europe", certainty: 0.7, cites: [{source: S3, locator: "Corduba (Spain)"}], how_known: "Spain is Southern Europe in regions.csv."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP: educated in Rome and a career there, including Nero's court. Rome is in Italy, Southern Europe. Exile to Corsica is the same region."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP."}
  languages_of_work: {value: [Latin], certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP discusses the Latin works. The texts read here are English translations."}
  occupations: {value: ["Stoic writer", "imperial advisor"], certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP: political career, Nero's tutor and advisor, and the author of the letters and Natural Questions."}

contribution:
  primary_domain: philosophy
  era_bucket: ancient
  fields: {value: [Stoic philosophy, ethics, natural philosophy], certainty: 0.7, cites: [{source: S3, locator: "Natural Questions; Moral Letters"}], how_known: "SEP."}
  lasting_original_contributions:
    - {value: "Moral Letters to Lucilius", year: "62-65", kind: "work", lasting: "A standard Stoic correspondence. SEP treats them as a principal work of the last years.", certainty: 0.7, cites: [{source: S3, locator: "62-65"}], how_known: "SEP dates them to 62-65."}
    - {value: "Natural Questions", year: "62-65", kind: "work", lasting: "His meteorology and theology of nature. SEP treats the eight books as a principal late work.", certainty: 0.7, cites: [{source: S3, locator: "Natural Questions"}], how_known: "SEP. Same late period as the letters."}
    - {value: "Of Providence (why evils befall good men if providence rules)", kind: "work", lasting: "A Stoic dialogue still read with the moral essays.", certainty: 0.7, cites: [{source: S2, locator: "title and section I"}], how_known: "Read in Stewart's 1900 translation. SEP does not give it a year in the chronology paragraph used here, so it does not set the first year."}
  evidence_of_impact:
    - {value: "SEP treats the letters, the essays, and the Natural Questions as the works by which his Stoicism is known", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP's choice of what to discuss."}
  major_works:
    - {value: "Moral Letters to Lucilius", year: "62-65", kind: book, certainty: 0.7, cites: [{source: S3, locator: "62-65"}], how_known: "SEP."}
    - {value: "Of Providence", kind: book, certainty: 0.7, cites: [{source: S2, locator: "title"}], how_known: "Stewart 1900, from the Bohn edition."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The letters and the natural philosophy are lasting original Stoic work.", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "SEP's life paragraph and the two works read do not describe the household cult."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not in the sources read."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "SEP notes how little is known of the life apart from imperial service. No household description was read."}
  schooling:
    - {value: "Educated in rhetoric and philosophy in Rome", stage: other, certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP. The stage is not named as a school type, so stage is other."}
  early_mathematics: {value: UNKNOWN, how_known: "Not in the sources read."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not in the sources read."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Latin is the adult language. Childhood language was not stated."}
  notable_events:
    - {value: "Exiled to Corsica in 41, accused in connection with Caligula's sister", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP. Adult, not childhood."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "43-65", certainty: 0.5, cites: [{source: S3, locator: "perhaps 43 or 44; death 65"}], how_known: "Same span as timing.major_work_period. The start is SEP's 'perhaps'."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "The study of nature is how one takes the measure of God. Prayer to gods who did not care would be insane.", certainty: 0.5, cites: [{source: S3, locator: "Natural Questions, SEP's account of 1.17 and 4.4.2"}], how_known: "SEP's paraphrase of the Natural Questions, which were not read in a translation here. Capped as a scholar's report (P49). Not a quotation."}
  primary_system: {value: STOIC, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "65.2"}, {source: S3, locator: "opening"}], how_known: "Letter 65: 'Our Stoic philosophers, as you know, declare that there are two things in the universe which are the source of everything, namely, cause and matter,' and he argues that cause. SEP treats him as a Stoic author. Web copy of Gummere, so not 1.0. S6: an avowed Stoic is STOIC."}
  secondary_system: {value: UNKNOWN, how_known: "He reports Plato and Aristotle in Letter 65 in order to judge them. He does not adopt a second system."}
  candidate_codes_considered:
    - {code: STOIC, reason: "For: 'Our Stoic philosophers' in Letter 65, and Of Providence is a defence of providential Stoic physics. SEP presents him as a Stoic. S6: ancient and avowed Stoics are STOIC."}
    - {code: PANT, reason: "Against: matter encompasses God (65.24) and God is amongst us (Of Providence I), but he pleads the cause of the gods and God controls matter as guide and leader. S6: the Stoic God is personal and providential. Not the PANT circle."}
    - {code: CLASS_THEISM, reason: "Against: God is in the world and encompassed by matter, not a simple God outside it known only as first cause. Letter 65's 'Creative Reason' is the Stoic cause, which he identifies with God inside the cosmos."}
    - {code: ATHE, reason: "Against: Of Providence I argues that the world is not without a guardian, and Letter 65 identifies the creative cause with God."}
  lio_axes:
    A_locus: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S5, locator: "2.45.3"}, {source: S1, locator: "65.24"}], how_known: "Natural Questions 2.45 in Hine, checked against the Latin at 2.45.3. Web texts, so not 1.0. Alternative 3 if master and craftsman keep him from being only the world.", alternatives: [{value: 3, note: "2.45.1 also calls him ruler, guardian, mind, breath, master, and craftsman. If those names limit the identity, A is 3.", cites: [{source: S5, locator: "2.45.1"}]}], rationale: "LIO pole: 2.45.3 says you are not mistaken to call him the world, for he himself is all this that you see, contained in his own parts. Letter 65 still has him inside the matter he leads. The identity is now stated."}
    B_cause: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "I"}, {source: S5, locator: "2.46"}], how_known: "Scored on his account of nature (P6). Of Providence I and Natural Questions 2.46. Web texts, so not 1.0. P40 still requires BELOW_THRESHOLD as the named alternative.", alternatives: [{value: BELOW_THRESHOLD, note: "P40 does not apply to every claim of law. If 'without reason' and 'eternal law' still leave an unstated exception, the score is not 4.", cites: [{source: S5, locator: "2.46"}]}], rationale: "Of Providence I rules chance out for stars, sea, land, rain, lightning, earthquakes, and tides. Natural Questions 2.46: lightning-bolts are not thrown by Jupiter, but everything is so arranged that even what he does not do does not happen without reason, and he does not handle individual things. He gave everything its cause."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "Of Providence opens by asking why evils befall good men if providence rules. The opening was read. A scored answer, reward or no ledger, was not taken from it. Not guessed."}
    D_authority: {value: UNKNOWN, how_known: "The passages read do not set revelation against observation. He is not scored from silence (P19)."}
    E_scope: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "I"}], how_known: "Scored on the world's order (P7). Same web-copy cap. Alternative 3 if the special training of good men is read as an in-group exemption. That reading is not what the sentence says.", alternatives: [{value: 3, note: "The dialogue is about evils befalling good men. If that is favour or a special rule for them, E is not 4. The sentence quoted is about stars, sea, and land.", cites: [{source: S2, locator: "opening question"}]}], rationale: "The eternal law in section I covers the stars and 'so many things both on sea and land.' Same regularity, not an exception for a favoured group. Moral desert is the dialogue's question and is not scored on E."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S5, locator: "2.45.3"}], how_known: "A is 4 at 0.7. The false branch through A at least 3 uses A only (P10). The alternative A 3 is also at least 3. B is not the cap.", rationale: "Not a mid-basin theist. He says God is the world you see."}
  statements:
    - text: "All things are made up of matter and of God; God controls matter, which encompasses him and follows him as its guide and leader."
      cites: [{source: S1, locator: "Letter 65, sections 23-24"}]
      context: "Moral letter to Lucilius, on the first cause. He has been judging Plato and Aristotle and then states his own conclusion."
      axes: [A_locus]
      kind: "published letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Gummere's translation on Wikisource. Not checked against the Loeb printing. The letters are a literary correspondence."
    - text: "Our Stoic philosophers, as you know, declare that there are two things in the universe which are the source of everything,—namely, cause and matter."
      cites: [{source: S1, locator: "Letter 65, section 2"}]
      context: "Same letter, opening the argument he will referee for Lucilius."
      axes: [A_locus]
      kind: "published letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Gummere."
    - text: "this swift and safe movement goes on, governed by eternal law, bearing with it so many things both on sea and land [...] Even those phenomena which appear to be confused and irregular, I mean showers of rain and clouds, the rush of lightning from the heavens, fire that pours from the riven peaks of mountains, quakings of the trembling earth [...] do not come to pass without reason, though they do so suddenly: but they also have their causes"
      cites: [{source: S2, locator: "I"}]
      context: "Of Providence, section I, to Lucilius. He says a full proof that providence governs the universe can wait, and then gives this as what is already superfluous to point out."
      axes: [B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Stewart. Cuts marked. Wikisource, and the same sentences in Gutenberg eBook 64576. Not the Bohn printing. The heavens-only reading stops before this second sentence."
    - text: "providence governs the universe, and that God is amongst us"
      cites: [{source: S2, locator: "I"}]
      context: "Same opening. He says the answer about evils would be easier after this has been proved."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Stewart."
    - text: "Do you want to call him the world? You are not mistaken: for he himself is all this that you see, contained in his own parts, sustaining both himself and his creation."
      cites: [{source: S5, locator: "2.45.3"}]
      context: "Natural Questions 2.45. He has said they do not believe Jupiter throws lightning with his hand. The Latin checked here is vis illum vocare mundum, non falleris; ipse enim est hoc quod vides totum."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Hine's English. The Latin is on The Latin Library, book 2, section 45. Not the Chicago printing."
    - text: "lightning-bolts are not thrown by Jupiter, but everything has been so arranged that even things that are not done by him do not happen without reason"
      cites: [{source: S5, locator: "2.46"}]
      context: "Natural Questions 2.46. He says Jupiter does not handle individual things, but gave everything its power and its cause."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Hine. Latin 2.46: fulmina non mitti a Iove, sed sic omnia esse disposita ut etiam quae ab illo non fiunt tamen sine ratione non fiant."
  changes_over_life: []
  coder_notes: "Coder's call: the Moral Letters count as written for circulation, so the kind is published letter, and the certainty is still 0.7 because the text is a web copy. Coder's call, 2026-12-08: A is 4 because Natural Questions 2.45.3 says you are not mistaken to call him the world. The code stays STOIC. He still says our Stoic philosophers. S6 keeps an avowed Stoic at STOIC even when the God is the world. P40 still names the B alternative."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born in Corduba, in Roman Spain, and educated in Rome", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated in the sources read."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "43-65", certainty: 0.5, cites: [{source: S3, locator: "perhaps 43 or 44; suicide in 65"}], how_known: "SEP's earliest hedged date through the death year. The letters and Natural Questions are 62-65. The period does not run past 65."}
  age_at_first_lasting_contribution: {value: 44, certainty: 0.5, cites: [{source: S3, locator: "c. 1 BCE; perhaps 43"}], how_known: "43 minus -1, no month adjustment (P30). If the first year is 62, the age is 63. Both inputs are soft."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "The scored sentences are in Of Providence and Letter 65. Of Providence is undated in the sources read. The letters are 62-65, but Letter 65 was not checked as the earliest letter. Earlier works were not read."}
  lio_views_relative_to_major_work: {value: "unclear", rationale: "The scored sentences sit in works inside a span whose start is only a 'perhaps'.", certainty: 0.5, cites: [{source: S3, locator: "chronology"}], how_known: "Earlier works not read."}
  worldview_during_major_work: {value: "Stoic: God amongst us and, in Natural Questions 2.45, the world you see, with events not left to chance.", certainty: 0.7, cites: [{source: S1, locator: "65.24"}, {source: S5, locator: "2.45.3"}], how_known: "Letter 65 and Natural Questions 2.45."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The letter and the dialogue argue in prose. They are not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S1, locator: "Letter 65"}, {source: S2, locator: "I"}], how_known: "Coder's reading of the form."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "partly", rationale: "Matter encompasses God and God is amongst us, but God also leads matter and is the maker. Not Deus sive Natura.", certainty: 0.7, cites: [{source: S1, locator: "65.24"}, {source: S2, locator: "I"}], how_known: "His sentences. Lane B only."}
  reading: "Lane B, as belief, not a finding. A god inside the world plus a law that is not chance fits H1 only partly, because a guide and the gods remain. The fear hypothesis is not applied."
  notes: "Natural Questions were not read in his words."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "He writes as one of 'our Stoic philosophers' and defends providence and the gods. No civic priesthood is in the sources read."
    cites: [{source: S1, locator: "65.2"}]
  conformity_pressure:
    level: unknown
    evidence: "SEP records his exile and his forced suicide on a conspiracy charge. Neither is documented there as a sanction for religious dissent."
  practice_gap:
    gap: aligned
    evidence: "Letter 65 and Of Providence both argue the Stoic providence he states. No contrary creed is in the texts read."
    cites: [{source: S2, locator: "I"}]

institutions:
  - {value: "Court of Nero", role: "tutor, then advisor", years: "from the accession in 54", kind: "government or state body", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "SEP: Nero's tutor in adolescence and among his advisors after the accession in 54."}
collaborators:
  - {value: "Lucilius", relation: correspondent, certainty: 0.7, cites: [{source: S1, locator: "Letter 65"}, {source: S2, locator: "I"}], how_known: "Addressee of the letter and of Of Providence."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 390"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Gummere and Stewart were read on Wikisource, not in the Loeb or the 1900 Bohn printing."
    - "Birth is SEP's 'c. 1 BCE'. The year -1 is that approximation."
    - "The Consolation date is SEP's 'perhaps 43 or 44'."
    - "Natural Questions were not opened. SEP's sentences about them are paraphrase."
  open_questions:
    - "Checked 2026-12-08. Natural Questions 2.45-46 were read. A is 4. The Chicago printing of Hine was not opened."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Lucius Annaeus Seneca (tr. Richard Mott Gummere)"
    citation: "Seneca. Moral Letters to Lucilius, Letter 65, On the first cause. Tr. Richard Mott Gummere. Wikisource. https://en.wikisource.org/wiki/Moral_letters_to_Lucilius/Letter_65"
    url: "https://en.wikisource.org/wiki/Moral_letters_to_Lucilius/Letter_65"
    accessed: 2026-12-07
    reliability_note: "Unofficial web copy of Gummere's translation. Not checked against the Loeb printing."
    source_quality: "unofficial web copy"
    used_for: [worldview, lane_b, religion_conformity, collaborators]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Lucius Annaeus Seneca (tr. Aubrey Stewart)"
    citation: "Seneca. Of Providence. Tr. Aubrey Stewart (1900), in Minor Dialogs, Bohn's Classical Library. Wikisource. https://en.wikisource.org/wiki/Of_Providence"
    url: "https://en.wikisource.org/wiki/Of_Providence"
    accessed: 2026-12-07
    reliability_note: "Unofficial web copy of the 1900 Stewart translation. Not checked against the Bohn printing."
    source_quality: "unofficial web copy"
    used_for: [contribution, worldview, lane_b]
  - id: S3
    type: secondary
    kind: encyclopedia
    author: "Stanford Encyclopedia of Philosophy"
    citation: "Stanford Encyclopedia of Philosophy. 'Seneca.' First published 17 October 2007; substantive revision 13 February 2024. https://plato.stanford.edu/entries/seneca/"
    url: "https://plato.stanford.edu/entries/seneca/"
    accessed: 2026-12-07
    reliability_note: "Signed SEP entry. Used for the life and for a paraphrase of the Natural Questions, which is marked as paraphrase."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions]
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
  - id: S5
    type: primary
    kind: "published work by the subject"
    author: "Lucius Annaeus Seneca"
    citation: "Seneca. Natural Questions 2.45-46. English: Harry M. Hine, Seneca, Natural Questions (University of Chicago Press). Read as a web PDF of that translation. Latin: The Latin Library, Quaestiones Naturales II, sections 45-46. https://thelatinlibrary.com/sen/sen.qn2.shtml"
    url: "https://thelatinlibrary.com/sen/sen.qn2.shtml"
    accessed: 2026-12-08
    reliability_note: "Hine's English was read in a web PDF, not the Chicago printing. The Latin sentences used were checked on The Latin Library. Not the Loeb."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Seneca

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Lucius Annaeus Seneca (about 1 BCE – 65) was a Stoic writer and an advisor of Nero [S3]. Letter 65 and Of Providence were read in English on Wikisource [S1, S2]. primary_system STOIC at 0.7. A 4 at 0.7 (alternative 3). B 4 at 0.7 (alternative BELOW_THRESHOLD). E 4 at 0.7 (alternative 3). C is below the bar. D is unknown. mid_basin is false. He would plot, dark. The chart image was not redrawn.

## Life and work

SEP says he was born in Corduba about 1 BCE, educated in Rome, exiled in 41, a tutor and then an advisor of Nero, and compelled to kill himself in 65 [S3]. The city of the death was not in that sentence. The letters and the Natural Questions belong to 62–65. An early consolation is only "perhaps" 43 or 44 [S3].

## Contribution and impact

The lasting works used here are the Moral Letters, the Natural Questions, and Of Providence [S3, S2]. The first year is the hedged 43. Every candidate year sits in the same fine era bucket. The coarse band is ancient.

## Childhood and education

SEP gives the Roman education in rhetoric and philosophy and little else about the household [S3]. The rest of the childhood fields were not in the pages read.

## Adult working worldview

He says "our Stoic philosophers" teach cause and matter, and that all things are matter and God, with God controlling the matter that encompasses him [S1]. Of Providence says God is amongst us, and that the movement governed by eternal law bears sea and land and does not depend on accidental impulses [S2]. The same section says rain, lightning, earthquakes, and the tides have causes or a hidden law [S2]. That is not a claim about the heavens only. Natural Questions 2.45 says you are not mistaken to call him the world, because he is all that you see, and 2.46 says lightning is not thrown by Jupiter now and still does not happen without reason [S5]. It is STOIC, not PANT: he still says our Stoic philosophers, and he still names a ruler and a craftsman [S1, S5].

## Heritage (context only)

Corduba and Rome are the places SEP gives [S3]. They do not set the code.

## Timing

The span used here is 43–65, age 44 if the birth year is 1 BCE and the first work is 43 [S3]. Both numbers are soft. The scored sentences were not dated more finely than the works that hold them.

## Lane B notes (labeled belief model)

God inside the world, and a law that is not chance, is only part of the circle, because a guide and the gods remain [S1, S2]. This is belief, not a finding.

## Open questions

The Chicago printing of Hine. The heavens-only reading of Of Providence I was checked and does not hold. Natural Questions 2.45 was read: he is the world you see, and lightning is not thrown now by Jupiter.

## Research log

- 2026-12-07: Read SEP (Vogt), Wikisource Letter 65 (Gummere), and Wikisource Of Providence (Stewart, 1900). Did not open the Loeb, the Bohn volume, or a translation of the Natural Questions.
- 2026-12-08: Re-read Of Providence I on Wikisource and in Gutenberg eBook 64576 (Stewart, Bell, 1889). The paragraph after the stars covers rain, lightning, earthquakes, and tides. B stays 4.
---
