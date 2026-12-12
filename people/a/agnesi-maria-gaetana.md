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
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from MacTutor. God and the laws from Propositiones philosophicae (Milan, 1738), read as the text layer of a Google scan, not the page images. primary_system CLASS_THEISM at 0.7 (alt CHRIST). A 1 at 0.7 (alt 0). B 3 at 0.7 (alt 2, alt 4). D 2 at 0.7. E 3 at 0.5. C UNKNOWN. mid_basin below the bar because the B alternative 2 would leave no branch. Would plot, dark and hollow. Draft, not reviewed."}

identity:
  id: agnesi-maria-gaetana
  display_name: "Maria Gaetana Agnesi"
  roster:
    canonical_name: "Maria Gaetana Agnesi"
    rank: 354
    F: 2
    models: [Gemini, Grok]
    band: "extended (2)"
    status: core
    field: mathematics
    field_bucket: mathematics
  full_name: {value: "Maria Gaetana Agnesi", certainty: 0.7, cites: [{source: S1, locator: "title page"}, {source: S2, locator: "Quick Info"}], how_known: "The 1738 title page prints Maria Cajetana de Agnesiis, of Milan. MacTutor uses Maria Gaetana Agnesi. The spelling of the middle name differs. Gaetana is the form MacTutor uses and the roster uses."}
  native_name: {value: "Maria Cajetana de Agnesiis", certainty: 0.7, cites: [{source: S1, locator: "title page"}], how_known: "The title page of the 1738 book, in the scan's text layer. Long s is not in the name."}
  aliases:
    - {name: "Maria Cajetana de Agnesiis", kind: latinized}

basics:
  birth:
    date: {value: "1718-05-16", certainty: 0.7, cites: [{source: S2, locator: "Quick Info"}], how_known: "MacTutor. One source. The 1738 book does not give a birth date."}
    place: {value: "Milan", modern_name: "Milan, Italy", polity_then: "Habsburg Empire", certainty: 0.7, cites: [{source: S2, locator: "Milan, Habsburg Empire"}], how_known: "MacTutor gives Milan, Habsburg Empire, now Italy. The title page says Mediolani, Milan, and does not name the empire."}
  death:
    date: {value: "1799-01-09", certainty: 0.7, cites: [{source: S2, locator: "Quick Info"}], how_known: "MacTutor. One source. Frisi's 1799 elogio is named in the references and was not opened."}
    place: {value: "Milan", modern_name: "Milan, Italy", certainty: 0.7, cites: [{source: S2, locator: "Died 9 January 1799 Milan"}], how_known: "MacTutor. He also says she died in poverty in the poorhouse she directed. The poorhouse is not given a street."}
  first_lasting_contribution_year: {value: 1738, certainty: 0.7, cites: [{source: S1, locator: "MDCCXXXVIII"}, {source: S2, locator: "In 1738"}], how_known: "The title page prints Milan, 1738. MacTutor dates Propositiones philosophicae to 1738. The Instituzioni of 1748 is later. The age-9 Latin discourse is not hers: MacTutor says it was a tutor's Italian text that she translated and recited."}
  era_bucket: {value: "1600 to 1749", certainty: 0.7, cites: [{source: S1, locator: "1738"}], how_known: "1738 is in this bucket (P2). 1748 and 1749 are in it too."}
  region_of_birth: {value: "Southern Europe", certainty: 0.7, cites: [{source: S2, locator: "Milan"}], how_known: "Italy is Southern Europe in regions.csv. MacTutor identifies the place as Milan, now Italy."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S2, locator: "Milan"}, {source: S1, locator: "Mediolani"}], how_known: "The 1738 book and the Instituzioni were Milan work. MacTutor says her name stayed on the Bologna rolls and she never went there."}
  sex_as_recorded: {value: "female", certainty: 1.0, cites: [{source: S1, locator: "Maria Cajetana"}, {source: S2, locator: "daughter"}], how_known: "The title page names her Maria. MacTutor calls her the daughter of Pietro and uses she."}
  languages_of_work: {value: [Latin, Italian], certainty: 0.7, cites: [{source: S1, locator: "the Latin text"}, {source: S2, locator: "in Italian"}], how_known: "The 1738 propositions are Latin. MacTutor says the Instituzioni were written in Italian."}
  occupations: {value: ["mathematician"], certainty: 0.7, cites: [{source: S2, locator: "mathematician"}], how_known: "MacTutor. The Bologna chair was offered. He says she neither clearly accepted nor rejected it, and she never went."}

contribution:
  primary_domain: mathematics
  era_bucket: 18c
  fields: {value: ["mathematics", "natural philosophy"], certainty: 0.7, cites: [{source: S1, locator: "1738"}, {source: S2, locator: "1748"}], how_known: "The dated window is 1738 through 1749. Those years are in 18c. The propositions are natural philosophy. The Instituzioni are the calculus treatise. The domain used is the treatise."}
  lasting_original_contributions:
    - {value: "Propositiones philosophicae, 191 theses in philosophy and natural science, defended in disputes at her father's house", year: 1738, kind: work, lasting: "MacTutor dates the book and describes the disputes. The theses are the text used for the scores. They are not the calculus treatise.", certainty: 0.7, cites: [{source: S1, locator: "MDCCXXXVIII"}, {source: S2, locator: "191 philosophical theses"}], how_known: "The title page and MacTutor. She is not a scientist under P30: the lasting mathematical work is a treatise, and these theses are philosophy. The motion theses are an account of nature, and they are her sentences, so B is not taken from working science alone."}
    - {value: "Instituzioni analitiche ad uso della gioventù italiana, a teaching treatise on differential and integral calculus", year: 1748, kind: work, lasting: "MacTutor quotes an Académie des Sciences report calling it the most complete and best made treatise of its kind. He also says, following Truesdell, that it contains no original mathematics. The curve she calls la versiera was Grandi's.", certainty: 0.7, cites: [{source: S2, locator: "1748"}], how_known: "MacTutor. The first volume is 1748. The second is the following year, 1749, which is the latest dated work in the pages read. The book was not opened."}
  evidence_of_impact:
    - {value: "A committee of the Académie des Sciences called the Instituzioni the most complete and best made treatise of its kind", kind: "assessment by a later major figure", certainty: 0.7, cites: [{source: S2, locator: "Académie des Sciences"}], how_known: "MacTutor quotes the report. The report itself was not opened."}
    - {value: "Pope Benedict XIV appointed her honorary reader at Bologna, and a papal rescript of October 1750 confirmed a chair she never took up", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "26 September 1750"}], how_known: "MacTutor, including a sentence of the pope's letter. The letter was not opened."}
  major_works:
    - {value: "Propositiones philosophicae", year: 1738, kind: book, certainty: 0.7, cites: [{source: S1, locator: "title page"}], how_known: "The scan's text layer. Page images were not viewed."}
    - {value: "Instituzioni analitiche ad uso della gioventù italiana", year: 1748, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1748"}], how_known: "MacTutor. Not opened."}
  honours:
    - {value: "Appointment as honorary reader, and a chair of mathematics at Bologna that she did not occupy", year: 1750, certainty: 0.7, cites: [{source: S2, locator: "1750"}], how_known: "MacTutor."}
  definition_fit: {value: "arguable", rationale: "The Instituzioni ordered the calculus for teaching, and the Académie report MacTutor quotes praises that order. MacTutor, following Truesdell, says the book contains no original mathematics, and the curve called the witch of Agnesi was Grandi's versiera. The roster status is not changed here.", certainty: 0.7, cites: [{source: S2, locator: "no original mathematics"}], how_known: "MacTutor."}

childhood:
  family_religion: {value: "Roman Catholic", certainty: 0.7, cites: [{source: S2, locator: "become a nun"}], how_known: "MacTutor: the tutors were young men of learning from the Church, and she asked to become a nun. He does not print a parent's profession of faith. The Catholic label is the setting those two facts give."}
  family_religious_practice: {value: UNKNOWN, how_known: "Church tutors and her later wish to go to church are stated. A household practice in her childhood is not."}
  parents_and_household:
    - {value: "Father Pietro Agnesi, from a family made rich by silk. MacTutor says he had twenty-one children by three wives, and that Maria was the eldest. He provided tutors and held academic gatherings in the house.", role: father, certainty: 0.7, cites: [{source: S2, locator: "Pietro Agnesi"}], how_known: "MacTutor. Truesdell is his source for the household rank. The mother is not named."}
  household_circumstances: {value: "MacTutor, quoting Truesdell, places the father between the patricians and the merely rich: a household fit for a lord, and a patron of talent.", certainty: 0.7, cites: [{source: S2, locator: "Truesdell"}], how_known: "MacTutor's quotation of Truesdell. The Archive for History of Exact Sciences article was not opened."}
  schooling:
    - {value: "Tutors at home, young men of learning from the Church. MacTutor says she mastered Latin, Greek, and Hebrew early, and that at 9 she recited a Latin discourse in defence of women's education that a tutor had written in Italian.", stage: tutor, run_by: "religious body", certainty: 0.7, cites: [{source: S2, locator: "tutors"}], how_known: "MacTutor. The discourse is not her composition. It is not scored."}
    - {value: "Ramiro Rampinelli, a mathematician who had taught at Rome and Bologna, guided her reading of Reyneau's Analyse démontrée. She credits him in the preface of the Instituzioni.", stage: tutor, certainty: 0.7, cites: [{source: S2, locator: "Rampinelli"}], how_known: "MacTutor quotes her preface. The preface was not opened. The age is the years before 1748, not a childhood year."}
  early_mathematics: {value: UNKNOWN, how_known: "The age-9 discourse is not mathematics and is not hers. The calculus study with Rampinelli is not dated before 18."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "No definition-to-consequence training before about 18 is dated. The 1738 theses are the year she turned 20."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "Church tutors at home, unnamed in MacTutor, and later Ramiro Rampinelli for mathematics", certainty: 0.7, cites: [{source: S2, locator: "Rampinelli"}], how_known: "MacTutor. Rampinelli's guidance is the dated mathematical one, and it may be after 18."}
  languages_in_childhood: {value: [Latin, Greek, Hebrew, Italian], certainty: 0.7, cites: [{source: S2, locator: "Latin, Greek and Hebrew"}], how_known: "MacTutor says she mastered those three early. Italian is the language of the tutor's discourse she translated, and of the later book. A home language is not named apart from that."}
  notable_events:
    - {value: "At about 20 she asked to become a nun. Her father asked her to stay. She agreed, on condition that she go to church when she wished, dress simply, and give up balls, theatres, and profane amusements.", certainty: 0.7, cites: [{source: S2, locator: "become a nun"}], how_known: "MacTutor, from Truesdell and from de Brosses's 1739 visit. de Brosses was not opened."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1738-1749", certainty: 0.7, cites: [{source: S1, locator: "1738"}, {source: S2, locator: "1749"}], how_known: "From the propositions to the second volume of the Instituzioni. Her father died in 1752, and MacTutor says she then gave herself to charity. That is after the span."}
  nominal_affiliations:
    - {value: "She asked to become a nun, then lived at home on condition she could go to church when she wished. After 1752 she resumed the study of Catholic doctrine and kept charitable houses.", certainty: 0.7, cites: [{source: S2, locator: "Catholic doctrine"}], how_known: "MacTutor. No parish office is named."}
  self_described_science_religion_relation: {value: "In the 1738 propositions, all nature proclaims that God exists and is the supreme maker, and he immediately produces every change in bodies according to certain and invariable laws that he set. The reason of Newton's first law, she says, is the inertia of the parts, not God's immutability.", certainty: 0.7, cites: [{source: S1, locator: "proposition XXXV"}, {source: S1, locator: "proposition LVII"}], how_known: "The scan's text layer. Long s is normalized. Page images were not viewed."}
  primary_system: {value: CLASS_THEISM, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "Universa Natura clamat"}, {source: S1, locator: "independentiae"}], how_known: "The propositions argue from the works of nature to a supreme maker, and they also use the idea of God. Independence is the mark that sets God off from every other thing. That is the a-posteriori route CLASS_THEISM asks for. Not CHRIST as the code: the theses are the metaphysics, and the Catholic life is the practice. Not DEISM: she cites scripture and does not reject revelation. Certainty stays at 0.7 because the text is OCR and CHRIST is the live alternative.", alternatives: [{value: CHRIST, note: "The Catholic life, the nun's request, and the scripture citations could be the working confession, with the theses as school exercises. The theses are the published metaphysics.", cites: [{source: S2, locator: "Catholic doctrine"}, {source: S1, locator: "Sap. c. 13"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "The calculus treatise is not a second metaphysics. The Catholic practice is not a second published system."}
  candidate_codes_considered:
    - {code: CLASS_THEISM, reason: "A maker known from nature and from the idea of God, independent, creator from nothing, not identical with the world."}
    - {code: CHRIST, reason: "The life MacTutor describes is Catholic. The theses are the scored metaphysics, so CHRIST stays the alternative."}
    - {code: CLTHEI, reason: "Against as the code: providence and immediate production are stated with invariable laws, not as popular miracles. The Cartesian miracles of subtle substance are ones she says exceed belief."}
    - {code: DEISM, reason: "Against: Wisdom, Jeremiah, and Job are cited. She does not reject revelation (P27)."}
    - {code: PANT, reason: "Against: God is independent of every other thing, and he creates from nothing. Presence in all things is immensity, not identity."}
  lio_axes:
    A_locus: {value: 1, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "proposition XXXV"}, {source: S1, locator: "proposition XXXVI"}], how_known: "OCR, so not 1.0. He creates all things from nothing, with no matter already there, and independence is what marks him off from every other thing. He is also intimately present, said to fill heaven and earth, everywhere, in all things, and whole, without the imperfections of extension. That presence is why A is 1 and not 0.", alternatives: [{value: 0, note: "If the immensity is only the classical everywhere of a maker who remains outside the world, A is 0. She says he is in all things and whole.", cites: [{source: S1, locator: "ubique esse"}]}], rationale: "Leans interventionist: a maker from nothing, distinct by independence, and present in the world he makes. Not the world itself. The pole is not bare, because the presence is stated."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "proposition XXXV"}, {source: S1, locator: "proposition LVII"}], how_known: "Scored on her account of nature (P6). OCR, and the alternatives are named, so not 1.0. She is not scored from the calculus book. The theses are her sentences.", alternatives: [{value: 2, note: "Watchful providence and the immediate production of every bodily change, if read as God's action in the ordinary course and not as one limited exception, are B 2.", cites: [{source: S1, locator: "vigili providentia"}]}, {value: 4, note: "The laws are called invariable, and the first law's reason is inertia. If divine production is the ground of those laws and not an exception, B is 4.", cites: [{source: S1, locator: "invariabiles"}]}], rationale: "Leans LIO, on nature: every change in bodies follows certain and invariable laws that God set, and she calls Newton's first law a natural law whose reason is the inertia of the parts, not God's immutability. The stated limit is real: he creates from nothing, conserves by continual action, administers by watchful providence, and immediately produces the changes, and she says there is no physical efficient cause besides him. Not B 4, and not B 2 as the value, because the laws are invariable."}
    C_ledger: {value: UNKNOWN, how_known: "Providence is stated as administration of things. A ledger of reward or punishment of persons was not in the propositions read. Angels, good and bad, are in an earlier thesis and were not used as a moral ledger."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "Universa Natura clamat"}, {source: S1, locator: "Sap. c. 13"}], how_known: "OCR. Nature and the idea of God are her arguments. Wisdom 13 is the citation on the maker seen from the creature. Alternative 3 if the scripture line is an illustration and reason decides.", alternatives: [{value: 3, note: "The argument she spells out is from nature and from the idea. If Wisdom 13 has no final say, D is 3.", cites: [{source: S1, locator: "Dei idea"}]}], rationale: "D 2: the works of nature and the idea of God are the arguments she gives, and scripture is cited for the same maker. Neither is said to cancel the other. The first law's reason, she says, is inertia, not Descartes's appeal to God's immutability. That is nature's say on that law. It does not retire scripture."}
    E_scope: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "Corpora omnia"}], how_known: "Scored on the world's order (P7). All bodies persist in their state unless an external cause changes it. That is one law for bodies. She also states angels and, later, animal souls. Those are not an in-group exemption in the motions. Certainty 0.5 because the sentence is bodies, not a stated rule for every kind of being. Alternative 4 if all bodies is enough.", alternatives: [{value: 4, note: "If the first law for all bodies, with no stated exception for a favored kind, is the whole of E, the score is 4.", cites: [{source: S1, locator: "lex prima"}]}], rationale: "Leans LIO on the world's order: one natural law of motion for all bodies, from inertia. The limit is that the sentence is about bodies. Salvation and the moral community are not in this score."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 1 at 0.7, and the alternative 0 is also at most 1. B is 3 at 0.7, but the named alternative 2 is not at least 3. The true branch needs B at least 3 at 0.7 with the condition secure (P4, P30). It is not taken.", note: "The B alternative 2 would leave A at most 1 and B at 2, and that case has no branch."}
  statements:
    - text: "Universa Natura clamat Deum existere, eumque esse supremum, sapientissimumque rerum Opificem, ut nulla profecto iis suppetat excusatio, qui operibus attendentes ignoraverunt, quis esset Artifex; a magnitudine enim speciei, et Creaturae cognoscibiliter poterat Creator eorum videri."
      cites: [{source: S1, locator: "the thesis beginning Universa Natura"}]
      date: "1738"
      context: "Propositiones philosophicae, the thesis on the maker. The citation in the book is Wisdom, chapter 13."
      axes: [A_locus, D_authority]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-12
      note: "Long s normalized. OCR had fused Universa Natura and Artifex was split Arti fex. The thesis number above it prints as XXIV, after a thesis numbered XXXIII. That number may be a misread XXXIV. Page images were not viewed."
    - text: "Ut autem Deus e nihilo, seu nulla praejacente materia omnia creavit, ita omnia jugi actione conservat, et vigili providentia administrat, mutationesque omnes in corporibus secundum certas, et invariabiles, quas constituit, leges immediate producit; unde nulla est praeter ipsum causa efficiens physica, seu quae vere agat in aliud,"
      cites: [{source: S1, locator: "proposition XXXV"}]
      date: "1738"
      context: "The next thesis, on creation, conservation, providence, and the laws of bodily change."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-12
      note: "Long s normalized. The OCR ends the thesis on a comma. The next heading is XXXVI. A word may be missing at the join. Page images were not viewed."
    - text: "Corpora omnia persistant in statu suo quietis, aut motus uniformis in directum, nisi aliqua externa causa intercesserit, qua eorum status mutetur. Hocce principium cum Clar. Newtonio lex prima naturalis motus appellari potest, cujus quidem legis ratio neque ex Dei immutabilitate, uti Cartesius autumat, neque ex corporum pondere est repetenda, sed ex inertia partium."
      cites: [{source: S1, locator: "proposition LVII"}]
      date: "1738"
      context: "The thesis she aligns with Newton's first law. The reason she gives is inertia, not Descartes's immutability of God, and not weight."
      axes: [B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-12
      note: "Long s normalized. The OCR splits persistant and Cartesius's name as Cartefius. The inertia clause continues in the scan past the words quoted here. Page images were not viewed."
  changes_over_life:
    - {value: "After her father's death in 1752 she gave herself to charity and the study of Catholic doctrine. MacTutor does not describe a change in the 1738 theses.", certainty: 0.7, cites: [{source: S2, locator: "1752"}], how_known: "The charity is after the span. It is not a second score."}
  coder_notes: "Coder's call: CLASS_THEISM rather than CHRIST, because the published theses argue from the world. Coder's call: A 1, because immensity is stated and independence keeps him from being the world. Coder's call: B 3, because the laws are invariable and creation, providence, and sole divine causation are the stated limit. The alternative 2 is why mid_basin is not taken as true. Long s is normalized to s. The text is OCR, not the page images. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Milanese. MacTutor says the father's family had grown rich on silk.", certainty: 0.7, cites: [{source: S2, locator: "silk"}], how_known: "MacTutor. Context only."}
  religious_heritage_by_birth: {value: "Roman Catholic", certainty: 0.7, cites: [{source: S2, locator: "the Church"}], how_known: "Inferred from Church tutors and from her request to become a nun. Not a parent's stated creed. Not the adult code by itself."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1738-1749", certainty: 0.7, cites: [{source: S1, locator: "1738"}, {source: S2, locator: "1749"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 20, certainty: 0.7, cites: [{source: S2, locator: "1718"}, {source: S1, locator: "1738"}], how_known: "1738 minus 1718, no month adjustment (P30). The birth day is May, and the rule does not use it."}
  first_evidence_of_lio_type_views: {value: "1738: Propositiones philosophicae (age 20)", certainty: 0.5, cites: [{source: S1, locator: "proposition XXXV"}], how_known: "The theses are the earliest text read that scores an axis at 3. The age-9 discourse was a tutor's text and was not scored. Earlier notes were not read. The year might be earlier."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1738 is the start of the span.", certainty: 0.7, cites: [{source: S1, locator: "1738"}], how_known: "The book date."}
  worldview_during_major_work: {value: "The 1738 theses are the start of the span. The calculus book was not read for a later metaphysics. No change inside the span was found.", certainty: 0.5, cites: [{source: S1, locator: "1738"}, {source: S2, locator: "1748"}], how_known: "The Instituzioni were not opened. Earlier works not read, apart from the report that the age-9 discourse is not hers."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The Instituzioni are a treatise of the calculus, definition toward consequence, and the 1738 theses include the composition of motions.", certainty: 0.7, cites: [{source: S2, locator: "differential calculus"}], how_known: "MacTutor. Lane B only. The book was not opened."}
  form_acquired: {value: "adulthood, before major work", certainty: 0.5, cites: [{source: S2, locator: "Rampinelli"}], how_known: "Rampinelli's guidance leads to the 1748 book. It is not dated before 1738. The age-9 exercise is a recital, not this form."}
  circle_present: {value: "no", rationale: "God creates from nothing and is marked off by independence. Presence in all things is not identity.", certainty: 0.7, cites: [{source: S1, locator: "e nihilo"}], how_known: "The theses. Lane B only."}
  reading: "Lane B, as belief, not a finding. A distinct maker and invariable laws are the shape the mid-basin test asks about. The test is not taken as true, because one reading of providence is B 2. The fear hypothesis is not applied."
  notes: "The charity after 1752 is outside the span."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_catholic
    detail: "MacTutor: she asked to become a nun, kept the condition that she go to church when she wished, and after 1752 resumed the study of Catholic doctrine. The 1738 theses cite scripture and state a creator."
    cites: [{source: S2, locator: "Catholic doctrine"}]
  conformity_pressure:
    level: unknown
    evidence: "The title page says the book is printed with the permission of superiors. That is a license, not a documented penalty for dissent."
  practice_gap:
    gap: aligned
    evidence: "The theses state a creator and cite scripture. The life MacTutor describes keeps the church and, later, Catholic doctrine and charity. No text in the pages read drops a core Catholic claim. The rejection of the Cartesians' subtle-substance miracles is a thesis about that philosophy."
    cites: [{source: S1, locator: "Sap. c. 13"}]

institutions:
  - {value: "University of Bologna", role: "honorary reader, and a chair of mathematics she did not occupy; her name stayed on the rolls", kind: university, years: "1750 onward, in name", certainty: 0.7, cites: [{source: S2, locator: "Bologna"}], how_known: "MacTutor. She never went to Bologna."}
collaborators:
  - {value: "Ramiro Rampinelli", relation: "mentor or employer", certainty: 0.7, cites: [{source: S2, locator: "Rampinelli"}], how_known: "MacTutor, and her preface as he quotes it. Not on the roster, so no roster id."}
  - {value: "Jacopo Riccati", relation: correspondent, years: "1745-1747", certainty: 0.7, cites: [{source: S2, locator: "20 July 1745"}], how_known: "MacTutor: she wrote to him about the book, and he and his sons commented. The letters were not opened. Not on the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 354"}], how_known: "The study roster."}
  controversies:
    - {value: "MacTutor says the Instituzioni contain no original mathematics, and that the name witch of Agnesi is Colson's misreading of versiera. The Académie report he quotes still calls the book the most complete treatise.", certainty: 0.7, cites: [{source: S2, locator: "no original mathematics"}], how_known: "MacTutor. definition_fit is arguable. The roster status is not changed."}
  data_quality_flags:
    - "The 1738 book was read as the text layer of a Google scan. Page images were not viewed. Long s is normalized. Some words were fused or split in the OCR."
    - "The thesis number printed before Universa Natura looks like XXIV after XXXIII. It may be XXXIV. The creation thesis is numbered XXXV in the scan."
    - "Proposition XXXV ends on a comma in the OCR, at the start of XXXVI. A word may be missing."
    - "Birth and death are MacTutor alone. Frisi's 1799 elogio was not opened."
    - "The Instituzioni were not opened."
  open_questions:
    - "The page images of propositions XXXV, XXXVI, and LVII, if the OCR dropped a word. That could move B."
    - "A second source for the birth and death days."
    - "Whether the Instituzioni repeat the law theses. They were not opened."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Maria Gaetana Agnesi"
    citation: "Agnesi, Maria Gaetana (Maria Cajetana de Agnesiis). Propositiones philosophicae. Milan: Joseph Richini Malatesta, 1738. Text layer of a Google scan of the Milan edition, hosted at https://inclusion.womenslegacyproject.eu/uploads/resume/attachment/4797/4797.pdf"
    url: "https://inclusion.womenslegacyproject.eu/uploads/resume/attachment/4797/4797.pdf"
    accessed: 2026-12-12
    reliability_note: "The 1738 edition, Superiorum permissu, Mediolani. Read as the scan's text layer, not the page images. OCR errors are noted on the quotations. Long s normalized in the quotations."
    source_quality: "archive scan (OCR only)"
    used_for: [identity, basics, contribution, worldview, timing, religion_conformity]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "J. J. O'Connor and E. F. Robertson"
    citation: "O'Connor, J. J., and E. F. Robertson. 'Maria Gaëtana Agnesi.' MacTutor History of Mathematics, University of St Andrews. https://mathshistory.st-andrews.ac.uk/Biographies/Agnesi/"
    url: "https://mathshistory.st-andrews.ac.uk/Biographies/Agnesi/"
    accessed: 2026-12-12
    reliability_note: "The MacTutor biography. It quotes Truesdell, de Brosses, the Académie report, and her preface. Those were not opened. Used for the life and for the Instituzioni. Not a substitute for the 1738 sentences."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, institutions, collaborators, timing, religion_conformity]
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

# Maria Gaetana Agnesi

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Maria Gaetana Agnesi was born in Milan on 16 May 1718 and died there on 9 January 1799 [S2]. In 1738 she published Propositiones philosophicae, and in 1748 the first volume of the Instituzioni analitiche [S1, S2]. The 1738 theses say that God creates from nothing and immediately produces every change in bodies according to certain and invariable laws, and that Newton's first law has its reason in inertia [S1]. primary_system CLASS_THEISM at 0.7. A 1 at 0.7 (alternative 0). B 3 at 0.7 (alternatives 2 and 4). mid_basin below the bar. She would plot, dark and hollow. The chart image was not redrawn.

## Life and work

MacTutor gives the silk family, the Church tutors, the 1738 book, Rampinelli, the Instituzioni of 1748 and 1749, the Bologna chair she did not occupy, and the charity after her father's death in 1752 [S2]. The title page of the propositions is Milan, 1738 [S1].

## Contribution and impact

The propositions are 1738 [S1, S2]. The calculus treatise is 1748, and the second volume is 1749 [S2]. The coarse band is 18c. MacTutor says the treatise contains no original mathematics, and he quotes the Académie calling it the most complete of its kind [S2]. definition_fit is arguable. The roster status is not changed.

## Childhood and education

She was the eldest of the children [S2]. At 9 she recited a tutor's discourse. It is not her text, and it is not scored [S2]. The calculus with Rampinelli is the path to the 1748 book [S2].

## Adult working worldview

All nature, she writes, proclaims that God exists and is the supreme maker [S1]. He creates from nothing, conserves by continual action, administers by watchful providence, and immediately produces every change in bodies according to laws he set that are certain and invariable. She says there is no physical efficient cause besides him [S1]. The first law of motion, with Newton, is that all bodies persist in their state unless an external cause changes it, and the reason is the inertia of the parts, not God's immutability [S1]. He is also present in all things, without the imperfections of extension [S1]. The laws are the score on nature. Providence and the sole divine cause are why B is 3 and not 4. The text is a scan's text layer.

## Heritage (context only)

The Milanese silk family and the Church tutors are MacTutor's account [S2]. They do not set the code. The theses do.

## Timing

The span used is 1738 to 1749. She was 20 in 1738 [S1, S2]. The theses are the start of the span. The Instituzioni were not read for a later metaphysics.

## Lane B notes (labeled belief model)

The calculus treatise is the form [S2]. The God of the theses creates from nothing and is not the world [S1]. The mid-basin test is not taken as true, because one reading of the providence is B 2. Belief, not a finding.

## Open questions

The page images, if the OCR dropped a word at the end of the creation thesis. A second source for the birth and death days. The Instituzioni, if they repeat the law theses.

## Research log

- 2026-12-12: Read MacTutor and the text layer of a Google scan of Propositiones philosophicae (Milan, 1738), including the theses on the maker, creation and the laws, divine immensity, and Newton's first law. Did not view the page images. Did not open the Instituzioni, Frisi, Truesdell's article, or de Brosses.
