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
    - {date: 2026-12-31, by: "Grok Bot", summary: "A stays 0. Certainty moves from 0.5 to 0.7. Notes on the State of Virginia, Query VI, says the Creator separated the natures of the mammoth and the elephant, and that every race of animals received from their Maker certain laws of extension. That agrees with the 1823 letter's Creator. B stays 3 at 0.7. mid_basin stays below the bar, because B alternative 2 is not at least 3. He would plot dark. Draft, not reviewed."}
    - {date: 2026-12-31, by: "Grok Bot", summary: "B stays 3. Certainty moves from 0.5 to 0.7. The 4 August 1820 letter to William Short says reports of things against the course of nature are rejected as fables. That agrees with the 1823 letter's lawful course. The comet renovation stays the named exception. A stays 0 at 0.5: the 1787 letter to Peter Carr says 'He who made us' and also tells him to question whether a god exists. He would plot faded. Draft, not reviewed."}
    - {date: 2026-12-07, by: "Grok Bot", summary: "Record created. Life from SEP (rev. 28 Mar 2025). Creed and nature from the 11 April 1823 letter to Adams in the Jefferson Papers (Founders Online), a file copy in his hand that may never have been sent. primary_system BELOW_THRESHOLD. A 0 at 0.5 (alt 1). B 3 at 0.5 (alt 2). D 2 at 0.5 (alt 3). C BELOW_THRESHOLD. E 4 at 0.5 (alt 3). mid_basin BELOW_THRESHOLD. Would plot, faded and hollow. One private letter. Draft, not reviewed."}

identity:
  id: jefferson-thomas
  display_name: "Thomas Jefferson"
  roster:
    canonical_name: "Thomas Jefferson"
    rank: 397
    F: 2
    models: [GPT, Grok]
    band: "extended (2)"
    status: core
    field: "political thought"
    field_bucket: "politics / law / military"
  full_name: {value: "Thomas Jefferson", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "SEP."}
  native_name: {value: UNKNOWN, how_known: "The pages read give the English name only."}
  aliases: []

basics:
  birth:
    date: {value: "1743-04-13", certainty: 0.7, cites: [{source: S1, locator: "1. Life"}], how_known: "SEP: born at Shadwell, Virginia, on 13 April 1743. One scholarly source."}
    place: {value: "Shadwell, Virginia", modern_name: "Shadwell, Virginia, United States of America", polity_then: "Colony of Virginia", certainty: 0.7, cites: [{source: S1, locator: "1. Life"}], how_known: "SEP."}
  death:
    date: {value: "1826-07-04", certainty: 0.7, cites: [{source: S1, locator: "1. Life"}], how_known: "SEP: he died, as did John Adams, on 4 July 1826."}
    place: {value: UNKNOWN, how_known: "SEP gives the date and the burial inscription he requested. It does not say in the sentences read where he died."}
  first_lasting_contribution_year: {value: 1776, certainty: 0.7, cites: [{source: S1, locator: "Declaration approved 4 July 1776"}], how_known: "SEP: he drafted the Declaration. It was approved on 4 July 1776. Summary View (1774) is listed by SEP as a key declaration. It is not counted here as the lasting item still built on. The Declaration is."}
  era_bucket: {value: "1750 to 1849", certainty: 0.7, cites: [{source: S1, locator: "1776"}], how_known: "1776 falls in this bucket."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Shadwell, Virginia"}], how_known: "Virginia is in the United States, North America in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Virginia; presidency; Monticello"}], how_known: "The Declaration, the Virginia revision, the presidency, and the retirement at Monticello. He was also minister in France, 1784-1789. The lasting political work SEP describes is American."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "1. Life"}], how_known: "SEP."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "Declaration; Notes; letters"}, {source: S2, locator: "the letter"}], how_known: "The Declaration, Notes, and the letter read are English. He also quotes Latin and Greek inside the letter."}
  occupations: {value: ["lawyer", "legislator", "president", "writer"], certainty: 0.7, cites: [{source: S1, locator: "1. Life"}], how_known: "SEP: law practice to 1774, Congress, governor, minister, secretary of state, vice president, president, and author of Notes."}

contribution:
  primary_domain: politics_statecraft
  era_bucket: 19c
  fields: {value: ["political thought", "law", "religious liberty"], certainty: 0.7, cites: [{source: S1, locator: "Declaration; Bill for Religious Freedom"}], how_known: "SEP. Philosophy is a real alternative. The lasting public work is the Declaration and the Virginia statute."}
  lasting_original_contributions:
    - {value: "The Declaration of Independence", year: 1776, kind: work, lasting: "SEP: approved 4 July 1776, and later arguably the most significant political writing of its kind. The argument of rights, duties, and revolution was kept when Congress cut the draft.", certainty: 0.7, cites: [{source: S1, locator: "Declaration"}], how_known: "SEP."}
    - {value: "Virginia Statute for Religious Freedom", year: "1779 draft; passed while he was in France", kind: law or principle, lasting: "Named on the burial inscription he requested, with the Declaration and the University of Virginia.", certainty: 0.7, cites: [{source: S1, locator: "Bill for Religious Freedom; obelisk"}], how_known: "SEP: drafted in the 1776-1779 revision and passed while he was minister in France, 1784-1789. The passage year is not a single year in the paragraph read."}
    - {value: "University of Virginia", year: 1825, kind: institution, lasting: "SEP: it opened one year before his death. The inscription calls him its father.", certainty: 0.7, cites: [{source: S1, locator: "University of Virginia; obelisk"}], how_known: "Opened 1825 if death is 1826 and SEP's 'one year before' is exact."}
  evidence_of_impact:
    - {value: "The three works he asked to have cut on his obelisk are the Declaration, the Virginia statute for religious freedom, and the University of Virginia", kind: "other", certainty: 0.7, cites: [{source: S1, locator: "obelisk"}], how_known: "SEP quotes the inscription."}
  major_works:
    - {value: "Notes on the State of Virginia", year: 1787, kind: book, certainty: 0.7, cites: [{source: S1, locator: "English version 1787"}], how_known: "SEP: his only book, English version 1787. Not read for the scores."}
    - {value: "Letter to John Adams, 11 April 1823, file copy in his hand", year: 1823, kind: other, certainty: 0.7, cites: [{source: S2, locator: "dateline"}], how_known: "Founders notes it may never have been sent."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Declaration is a lasting original political text. SEP treats it as such.", certainty: 0.7, cites: [{source: S1, locator: "Declaration"}], how_known: "SEP."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "SEP names the tutors Douglas and Maury, both clergymen, and does not state the household religion in the paragraphs read."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated in the pages read."}
  parents_and_household:
    - {value: "Father Peter Jefferson, farmer and surveyor, died 1757", name: "Peter Jefferson", role: father, certainty: 0.7, cites: [{source: S1, locator: "1. Life"}], how_known: "SEP."}
    - {value: "Mother Jane Randolph, of a Virginia family, died 1776", name: "Jane Randolph", role: mother, certainty: 0.7, cites: [{source: S1, locator: "1. Life"}], how_known: "SEP."}
  household_circumstances: {value: "At his father's death in 1757 he inherited land and money to be divided with his brother Randolph.", certainty: 0.7, cites: [{source: S1, locator: "1. Life"}], how_known: "SEP, citing the autobiography page it uses."}
  schooling:
    - {value: "1752-1757, Rev. William Douglas, French and the rudiments of Latin and Greek", stage: tutor, years: "1752-1757", ages: "9 to 14", certainty: 0.7, cites: [{source: S1, locator: "1. Life"}], how_known: "SEP. Ages are 1752 minus 1743 and 1757 minus 1743."}
    - {value: "After 1757, Rev. James Maury, a classical scholar", stage: tutor, certainty: 0.7, cites: [{source: S1, locator: "1. Life"}], how_known: "SEP."}
    - {value: "William and Mary, left in 1762", stage: university, years: "to 1762", certainty: 0.7, cites: [{source: S1, locator: "1. Life"}], how_known: "SEP."}
  early_mathematics: {value: UNKNOWN, how_known: "Not in the paragraphs read."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not in the paragraphs read."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English, French, Latin, Greek], certainty: 0.7, cites: [{source: S1, locator: "Douglas"}], how_known: "SEP: Douglas taught French and the rudiments of Latin and Greek. English is the language of the Virginia household as SEP writes it."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1776-1825", certainty: 0.7, cites: [{source: S1, locator: "1776; university opened one year before death"}], how_known: "Same span as timing.major_work_period."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "He holds, without appeal to revelation, that a view of the universe produces a conviction of design, up to a fabricator.", certainty: 0.5, cites: [{source: S2, locator: "11 April 1823"}], how_known: "His sentence. One letter."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The 1823 letter: he adores the Creator and benevolent governor, argues design without appeal to revelation, and says the virgin birth will be classed with a fable. Not DEISM: he does not reject revelation as a source. He sets it aside for this proof and still uses John 1 as Jesus's cosmogony (P27). Not CHRIST: no confession, and the virgin birth is to be classed as fable. Not CLTHEI: renovation under other laws is a conjecture about comets, not a stated miracle. Not CLASS_THEISM: the God is a fabricator and governor, not argued as simple and immutable. No code reaches 0.5."}
  secondary_system: {value: UNKNOWN, how_known: "No second published system. The letter is one file copy."}
  candidate_codes_considered:
    - {code: CLASS_THEISM, reason: "Lead: an a posteriori design argument, without revelation, up to an ultimate cause (P22). Not coded: the God is a benevolent governor and a superintending power, not the simple immutable God."}
    - {code: DEISM, reason: "Lead only from 'without appeal to revelation.' Not coded: he does not reject revelation. He still cites John 1 as Jesus's account of creation (P27)."}
    - {code: CHRIST, reason: "Against: he will not be a Calvinist, calls Calvin's god a demon, and says the virgin birth will be classed with the fable of Minerva. He admires Jesus as a reformer."}
    - {code: CLTHEI, reason: "Against for now: 'renovation under other laws' is what comets might require, not a claim that God breaks the ordinary course by miracle."}
    - {code: ATHE, reason: "Against: 'he was indeed an Atheist, which I can never be,' said of Calvin. He adores a Creator."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S5, locator: "the Creator"}, {source: S5, locator: "their Maker"}, {source: S2, locator: "11 April 1823"}], how_known: "Notes on the State of Virginia, Query VI, is his published book. He says the Creator separated the natures of the mammoth and the elephant, and that every race of animals received from their Maker certain laws of extension at the time of their formation. The 1823 letter agrees: the Creator and benevolent governor of the world. Certainty 0.7 because a named alternative keeps it off 1.0, and because the Monticello transcription was not compared with the 1787 printing. Alternative 1 if a Maker who assigns natures is more involved in the world than a maker outside it.", alternatives: [{value: 1, note: "A governor who preserves and regenerates forms, or a Maker who assigns the laws of animal growth, can be read as more involved in the world than a maker outside it. He still calls God a fabricator, and the Notes call him the Creator and the Maker.", cites: [{source: S2, locator: "fabricator"}, {source: S5, locator: "their Maker"}]}], rationale: "Interventionist pole: the Creator separated the natures of the animals, and the Maker gave each race its laws of extension. The 1823 letter names the same Creator and benevolent governor. Not the self-existent universe he rejects."}
    B_cause: {value: 3, basis: consistent_private_letters, certainty: 0.7, cites: [{source: S2, locator: "11 April 1823"}, {source: S4, locator: "course of nature"}], how_known: "Scored on his account of nature (P6). Two private letters. The 1823 letter describes the heavenly bodies held by forces, and a fabricator who preserves and regulates them. The 1820 letter says reports of calves speaking, statues sweating blood, and other things against the course of nature are rejected as fables. He is not a scientist under P30. Not 1.0: private letters, and a named alternative. Alternative 2 if renovation under other laws is recurring intervention. Alternative 4 if rejecting reports against the course of nature is read as a claim that nature has no exceptions. The 1787 Carr letter was read and not used for B: it tells Carr to weigh a change of the laws of nature against the evidence, and it does not state his own account.", alternatives: [{value: 2, note: "A superintending power and renovation under other laws can be read as recurring intervention, not one limited exception.", cites: [{source: S2, locator: "superintending power; other laws"}]}, {value: 4, note: "If the 1820 rejection of things against the course of nature is a claim that events have no exceptions, B is 4. The letter is a rule for reading historians.", cites: [{source: S4, locator: "against the course of nature"}]}], rationale: "He describes the heavenly bodies held by centrifugal and centripetal forces, and a fabricator who is preserver and regulator while things keep their present forms. The stated limited exception is that comets may run foul of suns and planets and require renovation under other laws. The 1820 letter treats the course of nature as the order against which a report is judged. Lawful course, with that catastrophe named. Not B 4."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "The close hopes for the seal 'Well done, good and faithful servants.' That is a biblical courtesy in the last lines, not a scored ledger. Not used."}
    D_authority: {value: 2, basis: consistent_private_letters, certainty: 0.5, cites: [{source: S2, locator: "without appeal to revelation; John 1"}], how_known: "One letter. Two domains: the design proof is without revelation; he still treats John 1 as Jesus's cosmogony.", alternatives: [{value: 3, note: "If John 1 is only an illustration and revelation has no domain of its own, D is 3.", cites: [{source: S2, locator: "John"}]}], rationale: "D 2: observation and reason decide the existence of God and the order of the universe, without appeal to revelation. He still uses a gospel text for how the world was created. Neither side overrules the other in the letter."}
    E_scope: {value: 4, basis: consistent_private_letters, certainty: 0.5, cites: [{source: S2, locator: "every atom; insects"}], how_known: "Scored on the world's order (P7). One letter. The moral equality in the Declaration was not read as his words here and is not on E.", alternatives: [{value: 3, note: "Renovation under other laws after a collision could be read as a hidden exception. The sentence is about a new order after a catastrophe, not favour for an in-group.", cites: [{source: S2, locator: "other laws"}]}], rationale: "Design and cause and effect in every atom: heavenly bodies, earth, insects, minerals. Same composition. No in-group exemption in events is stated."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 0 at 0.7, and the alternative 1 is also at most 1. B is 3 at 0.7, but the named alternative 2 is not at least 3. The true branch needs B at least 3 with that condition secure (P4, P30). It is not taken.", note: "The B alternative 2 would leave A at most 1 and B at 2, and that case has no branch."}
  statements:
    - text: "the God whom you and I acknolege and adore, the Creator and benevolent governor of the world"
      cites: [{source: S2, locator: "11 April 1823"}]
      date: "1823-04-11"
      context: "File copy to John Adams. He refuses Calvin's god. Founders notes the copy may never have been sent. Spelling is his."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "scholarly edition"
      verified_on: 2026-12-07
    - text: "I hold (without appeal to revelation) that when we take a view of the Universe, in it's parts general or particular, it is impossible for the human mind not to percieve and feel a conviction of design, consummate skill, and indefinite power in every atom of it's composition."
      cites: [{source: S2, locator: "11 April 1823"}]
      date: "1823-04-11"
      context: "Same letter, against the claim that a self-existent world is the simpler hypothesis."
      axes: [A_locus, D_authority, E_scope, B_cause]
      kind: "private letter"
      verified_against: "scholarly edition"
      verified_on: 2026-12-07
    - text: "there is, in all this, design, cause and effect, up to an ultimate cause, a fabricator of all things from matter and motion, their preserver and regulator while permitted to exist in their present forms, and their regenerator into new and other forms."
      cites: [{source: S2, locator: "11 April 1823"}]
      date: "1823-04-11"
      context: "Same letter. He has just listed heavenly bodies, the earth, insects, and minerals."
      axes: [A_locus, B_cause]
      kind: "private letter"
      verified_against: "scholarly edition"
      verified_on: 2026-12-07
    - text: "comets, in their incalculable courses, may run foul of suns and planets and require renovation under other laws"
      cites: [{source: S2, locator: "11 April 1823"}]
      date: "1823-04-11"
      context: "Same letter, on why a superintending power is needed to keep the universe in its course."
      axes: [B_cause]
      kind: "private letter"
      verified_against: "scholarly edition"
      verified_on: 2026-12-07
    - text: "the day will come when the mystical generation of Jesus, by the supreme being as his father in the womb of a virgin will be classed with the fable of the generation of Minerva in the brain of Jupiter."
      cites: [{source: S2, locator: "11 April 1823"}]
      date: "1823-04-11"
      context: "Same letter, after his rendering of John 1."
      axes: [D_authority]
      kind: "private letter"
      verified_against: "scholarly edition"
      verified_on: 2026-12-07
    - text: "when they tell us of calves speaking, of statues sweating blood, and other things against the course of nature, we reject these as fables, not belonging to history."
      cites: [{source: S4, locator: "4 August 1820"}]
      date: "1820-08-04"
      context: "Letter to William Short, Monticello. He is saying how he reads historians, including the biographers of Jesus."
      axes: [B_cause]
      kind: "private letter"
      verified_against: "scholarly edition"
      verified_on: 2026-12-31
      note: "Founders Online text of the Retirement Series. The sentence is a rule for historical reports. It is used with the 1823 letter, not alone."
    - text: "When the Creator has therefore separated their nature as far as the extent of the scale of animal life allowed to this planet would permit, it seems perverse to declare it the same, from a partial resemblance of their tusks and bones."
      cites: [{source: S5, locator: "the Creator"}]
      date: "1787"
      context: "Notes on the State of Virginia, Query VI, after he argues that the mammoth and the elephant are different animals."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Read on the Monticello transcription of the Notes. The 1787 printing was not compared."
    - text: "Every race of animals seems to have received from their Maker certain laws of extension at the time of their formation."
      cites: [{source: S5, locator: "their Maker"}]
      date: "1787"
      context: "The same Query, after he says a mouse and a mammoth derive their dimensions from the same nutritive juices."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Same transcription. 'Seems' hedges the sentence. Used with the Creator sentence for A. Not used to rescore B."
  changes_over_life: []
  coder_notes: "Coder's call: A rises to 0.7 because Query VI of the Notes names the Creator and the Maker, and the 1823 letter agrees. The Carr letter still does not raise A by itself. B stays 3 at 0.7. mid_basin stays below the bar because B alternative 2 is not at least 3. He would plot dark. The Monticello transcription was not compared with the 1787 printing."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Virginia. Mother Jane Randolph of a distinguished Virginia family. Father a farmer and surveyor.", certainty: 0.7, cites: [{source: S1, locator: "1. Life"}], how_known: "SEP. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated in the pages read."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Clerical tutors are named. No catechism text is named."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1776-1825", certainty: 0.7, cites: [{source: S1, locator: "4 July 1776; university one year before death"}], how_known: "Declaration through the opening of the university. Death is 1826, so the opening is 1825 if SEP's 'one year' is exact."}
  age_at_first_lasting_contribution: {value: 33, certainty: 0.7, cites: [{source: S1, locator: "1743; 1776"}], how_known: "1776 minus 1743 (P30)."}
  first_evidence_of_lio_type_views: {value: "1823: the letter's account of design and of forces holding the heavenly bodies (age 80)", certainty: 0.5, cites: [{source: S2, locator: "11 April 1823"}], how_known: "The letter is the earliest text read that is scored at 3 or 4 (B 3, E 4). Earlier works, including the Declaration and Notes, were not read for this. Earlier works not read."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "11 April 1823 is inside 1776-1825.", certainty: 0.7, cites: [{source: S2, locator: "dateline"}, {source: S1, locator: "span"}], how_known: "The dates. Earlier works not read, so this is not claimed as the first such view of his life."}
  worldview_during_major_work: {value: "In 1823, inside the span, he adores a creator and governor, argues design without revelation, and allows renovation under other laws after a celestial collision.", certainty: 0.5, cites: [{source: S2, locator: "11 April 1823"}], how_known: "One letter. The Declaration was not read for the worldview."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The letter is an argument from design, not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S2, locator: "11 April 1823"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "He rejects a self-existent universe in favor of a fabricator.", certainty: 0.5, cites: [{source: S2, locator: "fabricator; self-existent Universe"}], how_known: "His contrast."}
  reading: "Lane B, as belief, not a finding. A maker outside the world cuts against the circle. The fear hypothesis is not applied."
  notes: "The letter may never have been sent."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "11 April 1823: he adores the Creator and benevolent governor, refuses Calvin's god, and says the virgin birth will be classed as a fable."
    cites: [{source: S2, locator: "11 April 1823"}]
  conformity_pressure:
    level: unknown
    evidence: "The letter and the SEP life do not document a sanction for religious dissent in his Virginia years."
  practice_gap:
    gap: mixed
    evidence: "He adores a Creator and also writes that the virgin birth will be classed with a fable. Both are in the same letter."
    cites: [{source: S2, locator: "Creator; virgin"}]

institutions:
  - {value: "Continental Congress", role: "delegate and drafter of the Declaration", years: "1775-1776", kind: "government or state body", certainty: 0.7, cites: [{source: S1, locator: "Congress; Declaration"}], how_known: "SEP."}
  - {value: "Presidency of the United States", role: "president for two terms beginning in 1801", years: "from 1801", kind: "government or state body", certainty: 0.7, cites: [{source: S1, locator: "President"}], how_known: "SEP states two terms beginning in 1801. It does not print the end year in the sentence read."}
collaborators:
  - {value: "John Adams", relation: correspondent, certainty: 0.7, cites: [{source: S2, locator: "addressee"}], how_known: "The letter."}
  - {value: "Benjamin Franklin", relation: collaborator, roster_id: franklin-benjamin, certainty: 0.7, cites: [{source: S1, locator: "drafting committee"}], how_known: "SEP: Franklin was on the Declaration committee."}
  - {value: "George Wythe", relation: teacher, certainty: 0.7, cites: [{source: S1, locator: "1. Life"}], how_known: "SEP: legal tutor after William and Mary, so after 1762."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 397"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Founders Online: the 11 April 1823 file copy may never have been sent. It is in his hand."
    - "The presidency end year 1809 is two terms counted from SEP's 1801, not a sentence that says 1809."
    - "Wythe's teaching is after 1762, so it is under collaborators, not childhood."
  open_questions:
    - "The 1787 printing of the Notes, compared with the Monticello transcription."
    - "Whether Query XIX adds a sentence on revelation that would move D. That query was not scored."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Stanford Encyclopedia of Philosophy"
    citation: "Stanford Encyclopedia of Philosophy. 'Thomas Jefferson.' First published 17 November 2015; substantive revision 28 March 2025. https://plato.stanford.edu/entries/jefferson/"
    url: "https://plato.stanford.edu/entries/jefferson/"
    accessed: 2026-12-07
    reliability_note: "Signed scholarly reference. The byline was not in the text extract used. The revision date was."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: primary
    kind: letter
    author: "Thomas Jefferson"
    citation: "Jefferson, Thomas. To John Adams, Monticello, 11 April 1823. File copy in his hand. Founders Online, The Papers of Thomas Jefferson, Retirement Series. https://founders.archives.gov/documents/Jefferson/03-19-02-0400"
    url: "https://founders.archives.gov/documents/Jefferson/03-19-02-0400"
    accessed: 2026-12-07
    reliability_note: "Scholarly edition. Editors note the copy may never have been sent. Spelling kept."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview, lane_b, religion_conformity]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-07
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S4
    type: primary
    kind: letter
    author: "Thomas Jefferson"
    citation: "Jefferson, Thomas. To William Short, Monticello, 4 August 1820. Founders Online, The Papers of Thomas Jefferson, Retirement Series, vol. 16. https://founders.archives.gov/documents/Jefferson/03-16-02-0132"
    url: "https://founders.archives.gov/documents/Jefferson/03-16-02-0132"
    accessed: 2026-12-31
    reliability_note: "Scholarly edition of a letter he sent. Used for the course-of-nature sentence. The 10 August 1787 letter to Peter Carr was read at https://founders.archives.gov/documents/Jefferson/01-12-02-0021 and was not used to raise A."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
  - id: S5
    type: primary
    kind: "published work by the subject"
    author: "Thomas Jefferson"
    year: 1787
    citation: "Jefferson, Thomas. Notes on the State of Virginia. Query VI. 'When the Creator has therefore separated their nature'; 'Every race of animals seems to have received from their Maker certain laws of extension.' Monticello transcription. https://www.monticello.org/notes-on-the-state-of-virginia/query-vi"
    url: "https://www.monticello.org/notes-on-the-state-of-virginia/query-vi"
    accessed: 2026-12-31
    reliability_note: "His published book, read in the Monticello transcription. The 1787 printing was not compared. Used for A."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Thomas Jefferson

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Thomas Jefferson (1743–1826) drafted the Declaration of Independence, approved on 4 July 1776 [S1]. On 11 April 1823 he wrote John Adams that he adores the Creator and benevolent governor of the world, and that design in the universe is evident without appeal to revelation [S2]. On 4 August 1820 he wrote William Short that reports of things against the course of nature are rejected as fables [S4]. In Query VI of the Notes he says the Creator separated the natures of the mammoth and the elephant, and that every race received from their Maker certain laws of extension [S5]. primary_system is below the bar. A 0 at 0.7 (alternative 1). B 3 at 0.7 (alternatives 2 and 4). mid_basin stays below the bar. He would plot, dark. The chart image was not redrawn.

## Life and work

SEP says he was born at Shadwell on 13 April 1743 and died on 4 July 1826 [S1]. He practiced law, sat in Congress, governed Virginia, served in France and in Washington's cabinet, and was president from 1801 [S1]. The English Notes on the State of Virginia is 1787 [S1]. Query VI was read for A [S5].

## Contribution and impact

The lasting texts SEP ties to his own inscription are the Declaration, the Virginia statute for religious freedom, and the University of Virginia [S1]. The first year used here is 1776. The coarse band for 1776–1825 is the nineteenth century, which holds 26 of the 50 years.

## Childhood and education

Peter Jefferson and Jane Randolph are the parents SEP names [S1]. Douglas and Maury taught him. He left William and Mary in 1762 [S1]. Household religion was not in those paragraphs.

## Adult working worldview

The 1823 letter refuses Calvin's god and names the Creator he and Adams adore [S2]. He holds, without appeal to revelation, that the universe shows design, cause and effect, and a fabricator [S2]. Comets may require renovation under other laws [S2]. In 1820 he says reports against the course of nature are fables [S4]. He does not reject revelation. He uses John 1 and says the virgin birth will one day be classed as a fable [S2]. No system code reaches 0.5. The copy may never have been sent. It is in his hand [S2].

## Heritage (context only)

Virginia birth and family, as SEP gives them [S1]. Not the code.

## Timing

The span is 1776–1825. He was 33 in 1776 [S1]. The scored sentences are from 1820 and 1823, inside that span [S4, S2]. The 1787 Carr letter is inside the span and was not used to raise A.

## Lane B notes (labeled belief model)

He argues for a fabricator against a self-existent universe [S2]. That is not the circle. It is belief, not a finding.

## Open questions

Notes on the State of Virginia. A second letter that states the same creator would raise A.

## Research log

- 2026-12-07: Read SEP 'Thomas Jefferson' (rev. 28 March 2025) and the Founders Online text of the 11 April 1823 letter to Adams. Did not read Notes on the State of Virginia or the 10 August 1787 letter to Peter Carr for the scores.
- 2026-12-31: Read the Founders Online texts of the 10 August 1787 letter to Peter Carr and the 4 August 1820 letter to William Short. B certainty moves from 0.5 to 0.7. A stays 0.5. He would plot faded. The chart image was not redrawn.
---
